# Independent verification report — task-4

Verifier: independent reference models derived only from `_dev/spec.txt`
(Project 1 §2, Project 2 §3). Builder test scripts were not consulted.
Nothing outside `_dev/verify/` was modified; no `.hdl`, `.tst`, `.cmp`,
`chip.md` or spec file was touched.

---

## Round 3 — CURRENT, builtInChips-first version: **PASS**

Round-3 workspace: 18 root `.hdl` files (standard chips taken from the
simulator's built-in set / workspace `builtInChips/`; hand-made helpers
`Eq16, Less16, Msb16, SfDecode3, SfEq16, SfMask3, SfMask8, SfMask16, SfMsb16,
SfNeq0, SfZero16, SfZext1, SfReg8` deleted; new `Cmp16.hdl`).

Source of truth for the run: test directory `_dev/verify/` is wiped of `*.hdl`
and refilled with exactly the 18 root submission files before each run, so a
missing helper cannot be silently resolved from a stale copy. Standard chips
(`Add16, ALU, And16, Bit, DMux8Way, FullAdder, Inc16, Mux, Mux16, Mux4Way16,
Mux8Way16, Not, Not16, Or, Register, Xor`) resolve as simulator/builtInChips
built-ins; every non-built-in chip instantiated by the submission is present
among those 18 files (dangling-reference check clean).

Current hashes (SHA256, verified content):

| file | sha256 |
|---|---|
| CustomALU.hdl | AAAFA64C0114B2FBE0E7F4A634DFCF0C3536635012DF34A16612D5A9D7A4AFC3 |
| StockFlow.hdl | 0CDD36B3236E5616BDCF9B60854131A682472C307AFDE72968C167B46F93E611 |
| Cmp16.hdl | B4553AE755EFF2A34B117696550E049FC08BAF1135DBB212FAEB0D35CF1B1B1D |
| Add18.hdl | 9A00FDBD81F4B0DB60EA37969856E22EE0A7FD8B84B72058B41567DD7257FCFD |
| Ovf18.hdl | 22577EB4CB160B9B7517CA2899F00D87AB1402E2EECB6FEFF9AA0E0E4AA4D744 |
| Const16.hdl | 986CC0CB2C1E4F73AF6775A50974AE228205A8AA392A5594B58837E19E5E8B7A |
| SfAdd16C.hdl | 7FE6E89AEA203AB6686BB097BCF43461C13790A0257E7DA955C6DC51BE9784F6 |
| SfAdd32.hdl | A867B6FAD2142A94AA25F1AC56487A63544DB46D8E324F0A867C48375D478FE0 |
| SfDiv27x16.hdl | FDB45E4EF8E473B5E80A2E397903CA3FC85181BB0BA7A69BF5A4367D0715076C |
| SfDivStep.hdl | 20A4BBF41B1AD966ACB389ACFC67AF7CDD4025D8AEC588E6717470EFAF9F6583 |
| SfInc3.hdl | 53805FF953501D96419A5D2281E7B71D8A0F0640496988C3321A10BD93222BE6 |
| SfLow8.hdl | 36E0D45A9F837233BCBEC558A51DE49158FC1E576CA5BC9C43458ABB82B28D05 |
| SfMul16x8.hdl | CB31D5EB34180BA671A7F29E630563078E7DE379615696BD951FD46B70457B29 |
| SfMux3.hdl | 8E0AEC7CBA9DFE4791D87F9D71A57E804733B4AB30A746266A6C3C00187A2461 |
| SfMux8Way1.hdl | 15CC92693CAFA816BA759F082857DFD450D65B921682D2A9F4F4B6BF34EAABA1 |
| SfPriEnc3.hdl | 601C9104884E975C46F14B0D177C713D9BABA948168C1AEB509D66653428E7EE |
| SfReg3.hdl | 6DFD94EED0856E38C55260A969AE2E1908BF7113B71C31B22A2CF8ED4ACB4817 |
| SfZext8.hdl | 9A10EAB0E2D40F4EE254175E529A20440CF708C8EB11D90ECD1BCFE160A962EF |

Results on the real `D:\nand2tetris\tools\HardwareSimulator.bat`, re-run
against the live root files:

| Check | Result |
|---|---|
| `python _dev/verify/runalu.py` | **97,437 / 97,437 cases, 0 mismatches** |
| `python _dev/verify/gensf.py run` | **5,016 / 5,016 stateful rows, 0 mismatches** |
| provided `CustomALU.tst` (run from root) | `Comparison ended successfully` |
| provided `StockFlow.tst` (run from root) | `Comparison ended successfully` |

Submission-artifact checks: `yourstudentid_yourname.zip` contains exactly the
18 root `.hdl` files + `readme.txt`, and every HDL inside the zip is
byte-identical to the root file (hash-checked). `Coursework Assignment/` also
matches the root files byte-for-byte.

---

## Round history

* **Round 1 (24 Nov, hand-made-helper version):** CustomALU
  `E1B4D1A2…`, StockFlow `55E2B203…` — 97,437 ALU cases and 5,016 StockFlow
  rows, 0 mismatches; both samples passed. *Superseded by the Round-3 rework.*
* **Round 2 (24 Nov, final gate):** comment-only `// Student:` header check —
  content byte-identical to Round 1, same hashes, 0 mismatches.
* **Round 3 (25 Nov, current):** builtInChips-first rework — results above.

## Method

### Phase 1 — CustomALU reference model and stimulus

`_dev/verify/refalu.py` models all 32 opcodes from spec §2: two-input add/sub
overflow; exact three-input overflow independent of intermediate 16-bit
overflows; signed comparison/min/max/median; dynamic clamp with unordered
endpoints; saturating modes with overflow iff saturated; reserved = 0/0.
`_dev/verify/runalu.py` generates and checks:

| suite | contents | cases | mismatches |
|---|---|---|---|
| alua | exhaustive 9^3 edge triples × all 32 ops | 23,328 | 0 |
| alub | 1,600 random triples (incl. correlated) × all 32 ops | 51,200 | 0 |
| aluc | exhaustive 13^3 boundary triples × arith/sat ops + directed 2-input pairs | 22,333 | 0 |
| alud | exact 3-input overflow-cancellation corners × 32 ops | 576 | 0 |
| **total** | | **97,437** | **0** |

### Phase 2 — StockFlow reference model and stimulus

`_dev/verify/refsf.py` models spec §3: 8 slots with independent valid bits,
3-bit sequential-write pointer, reset, direct load overwrite, sequential load
(first invalid scanning from pointer, else overwrite at pointer, then advance),
direct probe, ID search lowest address, ops 000–111 including unsigned multiply
overflow, packaging division with divZero, count / total quantity / exact
32-bit total value with exact overflow (`>65535`), exact 27+-bit weighted
average (quotient/remainder/divZero when D=0), plus all-zero rules for probe=0,
op=111, no-record-selected and global record outputs.

Model cross-check: `_dev/verify/checksample.py` replays the authoritative
supplied `StockFlow.tst` through the model and reproduces `StockFlow.cmp`
19/19 rows exactly.

`_dev/verify/gensf.py`: 75 sequences / 5,016 clock-and-probe rows — mixed
random ops, fill/overwrite at pointer, duplicate IDs, max cost/quantity for the
27-bit numerator, overflow boundaries 65535/65536, divZero cases,
`packSize=0`, stale invalid data, id=0 records, `load=0` must not write,
pointer rules, reserved-op state preservation, direct + sequential probes for
all 8 ops — **0 / 5,016 mismatch**.

## Simulator quirks found (matter for further test generation)

* 16-bit input pins accept only `-32768..32767` in `set`; values ≥ 0x8000 must
  be written in signed form (e.g. cost 65535 → `-1`).
* 8-bit and 3-bit pins accept positive `0..2^n-1`. Negative values on a 3-bit
  bus are mis-decoded (`set op -4` behaves like op 0) — use positive 0..7.
* 1-bit pins must be driven 0/1; `set reset -1` is not a reliable 1.
* `output-file` names must not contain `_`; chip `.hdl` files resolve relative
  to the `.tst` directory.

## Spec ambiguities and how they were resolved

* `outAddress` for a sequential (ID-search) probe: assumed to be the matched
  record's address (the only meaningful choice; supplied `.cmp` only hits
  address 0, so it does not disambiguate). Implementation agrees.
* Record-level ops 001/010 with a valid record: `found=1` and
  `outID/outCost/outQuantity/outAddress` reflect the record (confirmed by the
  supplied `.cmp` op=010 row).
* `probe=1` together with `load=1` on the same clock: outputs expected to
  reflect the post-clock state; such rows were included and pass.
* `reset=1` together with `load=1` is unspecified and was not tested.

## Re-run commands

```
cd _dev/verify
python runalu.py        # Project 1, ~97k cases
python gensf.py run     # Project 2, ~5k stateful rows
```
Both scripts wipe `_dev/verify/*.hdl` and re-copy the current root `.hdl`
files before running (the simulator resolves chips relative to the `.tst`
directory). Underscore-free file names are used throughout.
