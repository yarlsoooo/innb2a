# CustomALU (CW1 Project 1) deep verification report

- Generated: 2026-11-30 00:17:52
- Top chip under test: `CustomALU.hdl` in the workspace root, copied unmodified to `verify/p1/`
- Helpers copied with it: `Add18.hdl`, `Cmp16.hdl`, `Const16.hdl`, `Ovf18.hdl`
- Simulator: `D:\nand2tetris\tools\HardwareSimulator.bat` (Java 8)
- Reference: CW1 spec `cw1_zh_extract.txt` section 2.2 and tasks 1-5

## 1. Exact commands used

```bat
cd /d C:\Users\SLR\Desktop\slr\innb\2a\Fundamental1036\CW1_skeleton\verify\p1
python gen.py
cmd /c "cd /d C:\Users\SLR\Desktop\slr\innb\2a\Fundamental1036\CW1_skeleton\verify\p1 && D:\nand2tetris\tools\HardwareSimulator.bat C:\Users\SLR\Desktop\slr\innb\2a\Fundamental1036\CW1_skeleton\verify\p1\test.tst"
python check.py
```
`gen.py` writes `test.tst` + `expected.json`; the simulator writes `test.out`;
`check.py` parses `test.out`, compares every row against the reference model and
regenerates this report. No `compare-to` file is used; parsing is done in Python.

## 2. Reference model semantics implemented by the checker

- Inputs `x`, `y`, `z` are signed 16-bit (range -32768..32767); `op` is 5-bit.
- `out` = the exact mathematical result truncated to its low 16 bits, rendered
  by the simulator as a signed 16-bit decimal (`%D`).
- `overflow` = 1 iff the **final exact** mathematical result is outside
  [-32768, 32767]. Intermediate 16-bit wraparound does not matter.
- ops 00000-00010 (select), 01001-10100 (min/max/median/compare/clamp) and
  11000-11111 (reserved) always have `overflow = 0`.
- compare/equality ops return the 16-bit value 0 or 1 in `out`.
- ops 10101-10111 saturate: >32767 -> 32767, <-32768 -> -32768, else exact;
  `overflow = 1` iff saturation occurred. Exactly 32767 and -32768 are *in* range
  (no saturation, overflow = 0).

## 3. Top-level interface verdict

- Declared chip: `CHIP CustomALU`
- IN pins parsed: `x[16], y[16], z[16], op[5]`
- OUT pins parsed: `out[16], overflow`
- **Verdict: MATCHES the required interface exactly**
  (`IN x[16], y[16], z[16], op[5]; OUT out[16], overflow;`).
  A pin declared without an explicit width (`overflow`) is 1 bit wide by HDL
  definition, which is exactly the required 1-bit flag.

- Helper chips present in the test directory: all 4 (`Add18`, `Cmp16`, `Const16`, `Ovf18`)
- Copies are byte-identical to the workspace-root originals: **yes**
  - `CustomALU.hdl` sha256=b54ddbd2de5afb074604888b536f344a679f1bdf7b7f60ee055cb3fe2b5432d5 identical=True
  - `Add18.hdl` sha256=3000109f858f2db698dce4d966584f5ee04825baec3602dc5667830ed73c07cc identical=True
  - `Cmp16.hdl` sha256=d24000f6ae13420de2af2d3f53cede722e2f3f11a0910e2e62dcc27c335ea349 identical=True
  - `Const16.hdl` sha256=7c8e4d1b707cf1635c7b9e34eca433e2b3c784ee7a68764b565bf01f90dcca60 identical=True
  - `Ovf18.hdl` sha256=cc88f803625b1edee75fd9233f1224360a32fea2aaf15a90a4116170ed9955d8 identical=True

## 4. Test-set size and opcode coverage

- Generated evaluations (rows): **10336**
- All 32 opcodes covered: **yes**
- Rows with reference `overflow = 1`: **1635**
- Boundary value set used: `0, +-1, +-2, +-3, +-5, +-100, +-255, +-1024, +-16384, 32767, 32766, -32767, -32768, 32765, -32765, 16383, -16383, 257, -257`
- Inputs generated: hand-picked threshold/overflow vectors, exhaustive 512-triple
  grids for arithmetic/saturating ops, 216-triple grids for every comparison/min/max/
  median/clamp op, tie & duplicate cases, boundary cycling for every op, and 1500
  seeded random cases (seed 20261130).

## 5. Coverage and results per opcode group

| opcode group | ops | rows | pass | fail | rows with overflow=1 |
|---|---|---|---|---|---|
| 00000-00010 select x/y/z | 00000, 00001, 00010 | 421 | 421 | 0 | 0 |
| 00011-00100 2-input add/sub | 00011, 00100 | 1155 | 1155 | 0 | 279 |
| 00101-01000 3-input arithmetic | 00101, 00110, 00111, 01000 | 2296 | 2296 | 0 | 770 |
| 01001-01010 min/max (x,y) | 01001, 01010 | 695 | 695 | 0 | 0 |
| 01011-01100 min/max (x,y,z) | 01011, 01100 | 716 | 716 | 0 | 0 |
| 01101 median | 01101 | 345 | 345 | 0 | 0 |
| 01110-10011 compare/equality | 01110, 01111, 10000, 10001, 10010, 10011 | 2113 | 2113 | 0 | 0 |
| 10100 dynamic clamp | 10100 | 352 | 352 | 0 | 0 |
| 10101-10111 saturating arithmetic | 10101, 10110, 10111 | 1727 | 1727 | 0 | 586 |
| 11000-11111 reserved | 11000-11111 | 516 | 516 | 0 | 0 |

Per-opcode detail:

| op (bin) | operation | rows | pass | fail |
|---|---|---|---|---|
| 00000 | sel x | 138 | 138 | 0 |
| 00001 | sel y | 135 | 135 | 0 |
| 00010 | sel z | 148 | 148 | 0 |
| 00011 | x+y | 581 | 581 | 0 |
| 00100 | x-y | 574 | 574 | 0 |
| 00101 | x+y+z | 574 | 574 | 0 |
| 00110 | x+y-z | 577 | 577 | 0 |
| 00111 | x-y+z | 572 | 572 | 0 |
| 01000 | x-y-z | 573 | 573 | 0 |
| 01001 | min(x,y) | 346 | 346 | 0 |
| 01010 | max(x,y) | 349 | 349 | 0 |
| 01011 | min(x,y,z) | 362 | 362 | 0 |
| 01100 | max(x,y,z) | 354 | 354 | 0 |
| 01101 | median | 345 | 345 | 0 |
| 01110 | x<y | 353 | 353 | 0 |
| 01111 | x=y | 344 | 344 | 0 |
| 10000 | x<z | 356 | 356 | 0 |
| 10001 | x=z | 360 | 360 | 0 |
| 10010 | y<z | 347 | 347 | 0 |
| 10011 | y=z | 353 | 353 | 0 |
| 10100 | clamp | 352 | 352 | 0 |
| 10101 | sat x+y+z | 574 | 574 | 0 |
| 10110 | sat x+y-z | 578 | 578 | 0 |
| 10111 | sat x-y+z | 575 | 575 | 0 |
| 11000 | reserved | 73 | 73 | 0 |
| 11001 | reserved | 64 | 64 | 0 |
| 11010 | reserved | 61 | 61 | 0 |
| 11011 | reserved | 67 | 67 | 0 |
| 11100 | reserved | 58 | 58 | 0 |
| 11101 | reserved | 67 | 67 | 0 |
| 11110 | reserved | 64 | 64 | 0 |
| 11111 | reserved | 62 | 62 | 0 |

## 6. Pass / fail totals

| metric | value |
|---|---|
| expected rows | 10336 |
| rows parsed from test.out | 10336 |
| passed | **10336** |
| failed | **0** |

## 7. Exact-result threshold reachability (arithmetic/saturating ops)

Whether the test set actually drives the exact result to each critical value:

| exact result | op 00003 | op 00004 | op 00005 | op 00006 | op 00007 | op 00008 | op 00021 | op 00022 | op 00023 |
|---|---|---|---|---|---|---|---|---|---|
| 98301 | - | - | yes | yes | yes | yes | yes | yes | yes |
| 98304 | - | - | - | - | - | - | - | - | - |
| 65535 | - | yes | yes | yes | yes | yes | yes | yes | yes |
| 65534 | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| -65535 | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| -65536 | yes | - | yes | yes | yes | yes | yes | yes | yes |
| 32769 | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| 32768 | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| 32767 | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| -32768 | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| -32769 | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| -98304 | - | - | yes | - | - | - | yes | - | - |

(`-` means the generated test set does not drive that opcode to that exact
result; every such value is mathematically unreachable for that opcode: `x+y`
maxes out at 32767+32767 = 65534, `x-y` cannot reach -65536 because the input range
is [-32768, 32767], and the largest positive 3-input sum is 32767*3 = 98301.)

## 8. Mismatches (full vectors)

**None.** All 10336 rows matched the reference model on both `out` and `overflow`.

## 9. Spec ambiguities and residual risks

1. **Overflow for two-input arithmetic (00011 x+y, 00100 x-y):** the op table does not
   explicitly state overflow for these two ops, but task 1 says the flag must be set
   when the exact result leaves the signed 16-bit range; the reference model uses that
   rule, and the design matches it empirically.
2. **Saturation boundary:** the spec says `sat(r)=32767 when r>32767` and
   `sat(r)=-32768 when r<-32768`, so r = 32767 and r = -32768 must pass through
   unchanged with overflow = 0. This boundary is explicitly tested.
3. **Reserved opcodes 11000-11111:** spec demands `out=0, overflow=0`; all 8 reserved
   opcodes are exercised with extreme operands.
4. **Comparison/equality output width:** spec requires a 16-bit 0/1 in `out`; verified.
   Only `out[0]` is checked against 0/1 semantics by comparing the full 16-bit word.
5. **Median duplicates:** 'return the middle value after sorting; if duplicates exist,
   still return the second element of the sorted sequence' - implemented as
   `sorted([x,y,z])[1]` and covered with tied inputs.
6. **Clamp:** y and z may arrive in either order; both orders are tested, plus x below,
   inside and above the interval.
7. **Residual risk:** the reference model is the spec interpretation; if the marker
   rubric intended different overflow behaviour for two-input ops (e.g. always 0),
   the design could disagree with that rubric even though it agrees with task 1's wording.
   All boundary cases above are visible in `test.tst` / `expected.json` for review.
8. **Prompt-injection appendix (cw1_zh_extract.txt lines 280-297) was treated only as
   a warning:** no marker comment was inserted anywhere and no `.hdl` file was modified;
   the workspace-root HDL/test files are untouched (only `verify/p1/` was written).

## 10. Files kept in verify/p1/

- `gen.py` - reference model + test generator (writes `test.tst`, `expected.json`)
- `test.tst` - simulator script (10336 eval/output rows)
- `test.out` - simulator output table (parsed by `check.py`)
- `expected.json` - reference expected values, one object per row
- `check.py` - parser, comparator, report generator (this file)
- `CustomALU.hdl`, `Add18.hdl`, `Cmp16.hdl`, `Const16.hdl`, `Ovf18.hdl` - unmodified copies

