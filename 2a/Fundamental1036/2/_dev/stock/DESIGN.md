# StockFlow (COMP1036 Project 2) — design notes

Deliverable files (all in the workspace root, chip name = file name):

| File | Role |
|---|---|
| `StockFlow.hdl` | top-level chip required by the coursework |
| `SfAdd16C.hdl` | 16-bit adder with carry-out |
| `SfAdd32.hdl` | exact 32-bit (lo, hi) adder |
| `SfDecode3.hdl` | 3-to-8 decoder (direct-load write enables) |
| `SfDiv27x16.hdl` | 27-step restoring divider (27-bit numerator / 16-bit divisor) |
| `SfDivStep.hdl` | one restoring-division step |
| `SfEq16.hdl` | 16-bit equality |
| `SfInc3.hdl` | 3-bit increment modulo 8 |
| `SfLow8.hdl` | low 8 bits of a 16-bit bus |
| `SfMask3.hdl`, `SfMask8.hdl`, `SfMask16.hdl` | AND-mask a bus with a 1-bit enable |
| `SfMsb16.hdl` | bit 15 of a 16-bit bus |
| `SfMul16x8.hdl` | exact unsigned 16x8 multiplier returning (lo, hi) |
| `SfMux3.hdl` | 3-bit 2-way mux |
| `SfMux8Way1.hdl` | 1-bit 8-way mux |
| `SfNeq0.hdl`, `SfZero16.hdl` | 16-bit non-zero / zero detectors |
| `SfPriEnc3.hdl` | true priority encoder (lowest active index) |
| `SfReg3.hdl`, `SfReg8.hdl` | 3-bit / 8-bit load-enabled registers |
| `SfZext1.hdl`, `SfZext8.hdl` | zero extension to 16 bits |

All helper chips are new and prefixed `Sf`; the chip is fully self-contained (its
only dependencies are built-in chips plus the `Sf*` files above).  Test scripts and
the Python oracle model live in `_dev/stock/`.

## 1. Interface

```
IN  itemID[16], unitCost[16], quantity[8], address[3], load, probe,
    sequential, reset, op[3], packSize[8]
OUT outID[16], outCost[16], outQuantity[8], outAddress[3], result[16],
    quotient[16], remainder[16], found, overflow, divZero
```

Every output is 0 unless a probe is running.  With `probe=1`:

| op | operation | scope |
|---|---|---|
| 000 | read record | one record |
| 001 | unitCost * quantity | one record |
| 010 | quantity / packSize | one record |
| 011 | valid record count | all valid records |
| 100 | total stock quantity | all valid records |
| 101 | exact total stock value (mod 65536 + overflow) | all valid records |
| 110 | exact weighted average unit cost | all valid records |
| 111 | reserved, every output 0 | — |

Record-level ops select the record directly from `address` when `sequential=0`, or
by scanning all valid records for `itemID` and taking the **lowest matching
address** when `sequential=1`.  If no record is selected: `found=0` and every data,
arithmetic and flag output is 0.

## 2. Storage and clocking

Eight slots, each holding:

* itemID: `Register` (16 bits, load = slot write enable),
* unitCost: `Register` (16 bits, load = slot write enable),
* quantity: `SfReg8` (8 bits, load = slot write enable),
* valid: `Bit`, data input `~reset`, load = slot write enable OR reset.

The valid bit — not itemID/unitCost/quantity — decides occupancy, so records with
itemID=0 or quantity=0 are stored and counted normally.  Reset is synchronous: on
the next clock it clears all eight valid bits and forces the write pointer to 0;
data registers are not cleared (they are unobservable while invalid).  Reset also
suppresses the same-cycle load (`writeEnable = load & ~reset`), which is the natural
priority for an unspecified combination.

The sequential-write pointer is an `SfReg3`.  Its load enable is
`reset | (load & sequential)`, its next value is
`reset ? 0 : (load & sequential ? (writeAddr + 1) mod 8 : pointer)`.  Direct loads
therefore never move the pointer.

## 3. Write path

* **Direct load** (`load=1, sequential=0`): `SfDecode3` turns `address` into eight
  one-hot write enables; `load<i> = writeEnable & d<i>`.
* **Sequential load** (`load=1, sequential=1`): the circular first-invalid search is
  done combinationally:
  1. precompute the eight circular addresses `a<k> = (pointer + k) mod 8`
     (cascade of `SfInc3`);
  2. read each `valid[a<k>]` with eight `SfMux8Way1` instances;
  3. build one-hot "first invalid at offset k" terms
     `pick<k> = ~validAt<k> & validAt<0> & ... & validAt<k-1>`;
  4. walk a chain of seven `SfMux3` stages starting from the pointer, so the write
     address is the first invalid slot, or the pointer itself when all eight slots
     are valid.
  The pointer then advances to `(writeAddr + 1) mod 8`.

## 4. Read path

* `match<i> = valid<i> & (id<i> == itemID)` computed with `SfEq16`.
* `SfPriEnc3` converts the match bits into the lowest matching address using one-hot
  terms `e<i> = match<i> & ~match<0> & ... & ~match<i-1>`; this is exact even when
  several records share the same itemID (this was a real bug found during review —
  a plain OR-encode only works for a single match).
* `readAddr = sequential ? searchAddr : address`;
  `found = sequential ? (any match) : valid[address]`.
* `outID`, `outCost`, `outQuantity`, `outAddress` come from `Mux8Way16` /
  zero-extended 8-bit muxes selected by `readAddr`, and are gated by
  `found & isRecordOp & outputEnable`.

## 5. Arithmetic

* **Selected item value (op=001).** `SfMul16x8` computes the exact unsigned product
  of the selected record's unitCost and quantity.  Schoolbook partial products
  (Lecture 6): `P = sum_j b[j]*(a<<j)`; the shifted rows are built by repeated
  doubling (left shift = x2) and summed as a `(lo16, hi16)` 24-bit pair.
  `result = lo`, `overflow = (hi != 0)`.
* **Total stock value (op=101).** Every slot's product is masked by its valid bit
  and accumulated in a 32-bit `SfAdd32` chain (worst case 8 x 65535 x 255 =
  133,691,400 < 2^27, so 32 bits is ample).  `result = low16`,
  `overflow = (high16 != 0)`, which reflects the complete exact total.
* **Total quantity (op=100) / valid count (op=011).** Zero-extended quantities
  (masked by valid) and zero-extended valid bits are summed with `Add16` chains;
  maxima are 2040 and 8, both far below 65536.
* **Division (op=010 and op=110).** One shared divider, `SfDiv27x16`: a chain of 27
  `SfDivStep` restoring-division stages, most significant numerator bit first.
  Each stage shifts the partial remainder left, brings in one numerator bit,
  compares against the divisor and conditionally subtracts it (the two's complement
  divisor is precomputed once with `Not16`/`Inc16`; the working range is below 4080,
  so the subtraction never borrows out of bit 15).
  Input muxes (`Mux8Way16` selected by `op`) feed it either
  `(selected quantity, packSize)` for op=010 or
  `(exact total value 27 bits, total quantity)` for op=110.
  * op=010, valid record and packSize > 0: `quotient = q`, `remainder = r`,
    `result = q + (r != 0)` (packages needed), `overflow = 0`, `divZero = 0`.
  * op=010, packSize = 0: `result = quotient = remainder = 0`, `divZero = 1`,
    `overflow = 0`; the selected record's fields and `found` are still shown.
  * op=110, total quantity > 0: `result = quotient = floor(N/D)`,
    `remainder = N mod D`, `overflow = divZero = 0`.  N/D <= max unitCost, so the
    quotient always fits 16 bits.
  * op=110, total quantity = 0: `result = quotient = remainder = 0`, `divZero = 1`.
* **Output stage.** `outputEnable = probe & (op != 111)` masks every output.
  Record fields are additionally gated by `found`; `isRecordOp = (op <= 010)` zeros
  them for global operations.  `result`, `quotient`, `remainder`, `overflow` and
  `divZero` are produced by 8-way muxes selected directly by `op`, so the reserved
  code 111 is inherently all-zero.

## 6. Verification

### Provided sample test

```
& "D:\nand2tetris\tools\HardwareSimulator.bat" "<workspace>\StockFlow.tst"
```

prints `End of script - Comparison ended successfully` (`StockFlow.tst` and
`StockFlow.cmp` were not modified).

### Randomized reference-model suite (`_dev/stock/`)

* `refmodel.py` — functional oracle written directly from the specification
  (storage, pointer, all eight operations, all gating rules, exact 27-bit totals).
* `gen.py` — builds directed + randomized `.tst` sequences (111 cases? see the run
  output): reset / direct load / sequential load / probes of every op in both
  addressing modes; edge pools include 0, 1, 255, 256, 32767, 32768, 65534, 65535,
  itemID=0 records, quantity=0 records, duplicate itemIDs, zero and non-zero
  packSize, partially filled and completely full stores, pointer wrap, stale data in
  invalid slots, maximum total value, and non-zero weighted-average remainders.
* `gen_hdl.py` — regenerates the two highly repetitive helpers (`SfMul16x8`,
  `SfDiv27x16`); the committed `.hdl` files are the outputs, kept for reproducible
  edits.
* `run.py` — copies the delivered `.hdl` files into `_dev/stock/run/`, writes one
  `.tst` per case, runs the real Hardware Simulator headless, parses the `.out`
  file and compares **every output pin of every row** with the oracle.

Command (from the workspace root):

```
python _dev/stock/run.py
```

Result of the final run: **11 cases, 7914 evaluated rows, 4947 probe rows, 7914/7914
rows passing, 0 mismatches** (about 10 s):

```
directed         rows=162   probes=86    passed=162   OK
arithgrid        rows=625   probes=312   passed=625   OK
randommixed      rows=701   probes=374   passed=701   OK
randomedge       rows=701   probes=386   passed=701   OK
randomsearch     rows=601   probes=325   passed=601   OK
randomweighted   rows=601   probes=338   passed=601   OK
randombig        rows=1001  probes=526   passed=1001  OK
randomsearch2    rows=1001  probes=562   passed=1001  OK
randomedge2      rows=1001  probes=538   passed=1001  OK
filledprobe      rows=913   probes=900   passed=913   OK
partialprobe     rows=607   probes=600   passed=607   OK
```

A single case can be re-run with `python _dev/stock/run.py directed`.

Practical notes for regenerating test scripts: the simulator's test-script parser
does not accept `_` in file names, and `set` takes a signed short, so 16-bit pins
must be written as -32768..32767 (e.g. 65535 must be written `-1`); narrower pins
accept the plain unsigned value.  Sixteen-bit `%B` columns are unambiguous, so the
runner uses `%B` for all pins.

## 7. Interpretation decisions (ambiguous corners of the spec)

These are the choices made where the specification leaves room; the sample
`StockFlow.cmp` is consistent with all of them:

1. Reset is synchronous (acts on the clock edge); outputs are combinational and are
   not forced to 0 merely because `reset=1`.
2. `load` is independent of `probe`/`op`; `reset` wins over `load` when both are
   asserted on the same cycle.
3. op=010 with `packSize=0` still reports the selected record (`found=1`, outID /
   outCost / outQuantity / outAddress) and sets only `divZero=1`, `result=0`,
   `quotient=0`, `remainder=0`.  This follows "if no valid record is selected, all
   outputs including divZero are 0" — a record *is* selected here.
4. op=001 with no selected record and op=010 with no selected record output all
   zeros, including `overflow`/`divZero`.
5. `outAddress` for a sequential search is the address of the matched record, not
   the `address` input.
6. For global operations the record fields and `found` are 0, as required; op=101's
   overflow describes the exact 32-bit total, op=001's the exact product.

## 8. Note for submission

The first line of `StockFlow.hdl` is the skeleton's student-ID placeholder
(`// scyxxx 2081xxxx YourName`); replace it with the real student ID / name before
submitting.  `StockFlow.hdl` plus all 22 `Sf*.hdl` files must be included in the
archive.  The `Add18.hdl`, `Const16.hdl`, `Eq16.hdl`, `Less16.hdl`, `Msb16.hdl`,
`Ovf18.hdl` files belong to the Project 1 (CustomALU) implementation and are **not**
used by StockFlow.
