# StockFlow drawing set - audit of all 10 sheets

Audit of `_dev/fig/page1.py` ... `page10.py` against `StockFlow.hdl`
(247 HDL instances in 9 sections plus the top-level overview).

Status at the time of writing: every automated gate passes and the two
defects found during the audit have been fixed by the sheet owners and
re-verified (section 2).

Tools used (all from `_dev/fig`, run with `py.cmd`):

| tool | purpose |
|------|---------|
| `verify.py` | HDL PARTS parse -> per-sheet instance counts + every section net labelled |
| `lint.py` | text/text collisions, text outside the sheet, dangling wire ends |
| `build.py --pdf` / `checkpdf.py` | whole-set build + PDF structure validation |
| ad-hoc scripts (run from `%TEMP%`, not added to the repo) | text-vs-component-outline overlap, wire-through-body, forbidden pin-name text, chip-internal text |

---

## 1. Automated results

### 1.1 `verify.py` (all sheets) - 0 count mismatches

```
== page2  (42 hdl instances)
   chips expected: {'And': 13, 'Not': 7, 'SfInc3': 7, 'SfMux3': 7, 'SfMux8Way1': 8}
   chips drawn   : {'And': 13, 'Not': 7, 'SfInc3': 7, 'SfMux3': 7, 'SfMux8Way1': 8}
   OK
== page3  (25 hdl instances)
   chips expected: {'And': 14, 'DMux8Way': 1, 'Not': 4, 'Or': 1, 'SfInc3': 1, 'SfMux3': 2, 'SfReg3': 1, 'SfZext8': 1}
   chips drawn   : {'And': 14, 'DMux8Way': 1, 'Not': 4, 'Or': 1, 'SfInc3': 1, 'SfMux3': 2, 'SfReg3': 1, 'SfZext8': 1}
   OK
== page4  (40 hdl instances)
   chips expected: {'Bit': 8, 'Or': 8, 'Register': 24}
   chips drawn   : {'Bit': 8, 'Or': 8, 'Register': 24}
   OK
== page5  (24 hdl instances)
   chips expected: {'ALU': 8, 'And': 8, 'Or': 7, 'SfPriEnc3': 1}
   chips drawn   : {'ALU': 8, 'And': 8, 'Or': 7, 'SfPriEnc3': 1}
   OK
== page6  (14 hdl instances)
   chips expected: {'And': 3, 'Mux': 1, 'Mux16': 3, 'Mux8Way16': 3, 'SfLow8': 1, 'SfMux3': 2, 'SfMux8Way1': 1}
   chips drawn   : {'And': 3, 'Mux': 1, 'Mux16': 3, 'Mux8Way16': 3, 'SfLow8': 1, 'SfMux3': 2, 'SfMux8Way1': 1}
   OK
== page7  (24 hdl instances)
   chips expected: {'Mux16': 16, 'SfMul16x8': 8}
   chips drawn   : {'Mux16': 16, 'SfMul16x8': 8}
   OK
== page8  (14 hdl instances)
   chips expected: {'ALU': 1, 'And': 1, 'Mux16': 1, 'Mux8Way16': 2, 'Not': 1, 'SfAdd32': 8}
   chips drawn   : {'ALU': 1, 'And': 1, 'Mux16': 1, 'Mux8Way16': 2, 'Not': 1, 'SfAdd32': 8}
   OK
== page9  (38 hdl instances)
   chips expected: {'ALU': 2, 'Add16': 16, 'Inc16': 1, 'Mux16': 16, 'Not': 2, 'SfZext8': 1}
   chips drawn   : {'ALU': 2, 'Add16': 16, 'Inc16': 1, 'Mux16': 16, 'Not': 2, 'SfZext8': 1}
   OK
== page10  (26 hdl instances)
   chips expected: {'ALU': 2, 'Add16': 1, 'And': 4, 'Mux16': 8, 'Mux8Way16': 6, 'Not': 2, 'SfDiv27x16': 1, 'SfMux8Way1': 2}
   chips drawn   : {'ALU': 2, 'Add16': 1, 'And': 4, 'Mux16': 8, 'Mux8Way16': 6, 'Not': 2, 'SfDiv27x16': 1, 'SfMux8Way1': 2}
   OK

0 count mismatches across 9 sheets
```

No "net names never labelled" line was printed for any sheet, so every net of
every section appears at least once as a text label. Bundled nets are covered by
`name0 ... name7` labels (`valid0 ... valid7`, `match0 ... match7`, `id0 ... id7`,
`cost0 ... cost7`, `qty0 ... qty7`, `validProductLo/Hi`, `productLo/Hi`,
`load0 ... load7`).

### 1.2 `lint.py page1 ... page10` - 0 findings on every sheet

```
== page1 : 169 texts, 2274 segments, 0 findings
== page2 : 134 texts, 1539 segments, 0 findings
== page3 : 114 texts, 1023 segments, 0 findings
== page4 : 134 texts, 1709 segments, 0 findings
== page5 : 87 texts, 1040 segments, 0 findings
== page6 : 83 texts, 580 segments, 0 findings
== page7 : 123 texts, 850 segments, 0 findings
== page8 : 92 texts, 691 segments, 0 findings
== page9 : 143 texts, 1465 segments, 0 findings
== page10 : 220 texts, 1061 segments, 0 findings
```

### 1.3 Whole-set build + PDF validation

```
pdf: ...\_dev\fig\out\all.pdf 521029 bytes

== _dev\fig\out\all.pdf
  ok: objects: 27
  ok: pages: 10
  ok: MediaBox(pt): ['1683.8 x 1190.5']      (= 594 x 420 mm, A2 landscape)
  ok: content operators: 31045
  PASS
```

All 10 modules build; 10 pages of A2 landscape with valid xref, stream
lengths and content operators.

### 1.4 Ad-hoc geometric cross-checks (all sheets)

| check | result |
|-------|--------|
| wire segment passing through the interior of a chip/gate body | 0 on all sheets |
| text label overlapping a chip/gate outline (excluding the chip's own name) | 0 after the two fixes in section 2 |
| standalone pin-name text (`a b c d e f g h out in sel x y zr nlo nhi q r`) | 0 on all sheets |
| text inside a chip rectangle that is not that chip's name | 0 on all sheets |
| identifier-shaped labels that are not HDL net names | 0 real findings (only chip names such as `SfMul16x8`, the constants `false`, and the overview cell word `Reg`) |
| gate drawn as a plain rectangle instead of a `sh.gate` symbol | 0 - every And/Or/Not/Xor on sheets 2-10 uses `sh.gate`; the only raw `sh.rect` uses are panels (page1 cells/legend), the page7 bit-width diagram and the small "continues elsewhere" square markers (page3, page8, page9) |
| arrow pointing into an output | 0 - every `port(..., "out")` arrow points at the right edge and all "leaves the sheet" arrows point away from the block |

### 1.5 Index consistency of the repetitive motifs (read in the sources)

`page4` (8 slots), `page7` (8 column multipliers), `page8` (8-stage 32-bit adder
chain), `page9` (two 8-stage adder chains), `page2` (7-stage ring / pick /
address chains) and `page5` (8 compare rows + 7-stage Or cascade) all derive
both the k-th chip position and the k-th net names from the same loop variable.
Spot checks at 300 dpi (slot 0/1, column 0/1, stage 1/2 and the last stage)
confirm the labels increment with the motif, and the HDL order is respected:
page9 stage 1 is `Add16(false, validQuantity0 -> totalQuantity1)` and stage 2
takes its `a` input from the stage-1 output; page8 feeds `slo/shi` of stage k
into `alo/ahi` of stage k+1; page7's `productLo/hi` of each multiplier go to
that column's two gating Mux16 and become `validProductLo/Hi<k>`.

---

## 2. Findings (verified defects)

Two label-placement defects were found; both were repaired by the sheet owners
while the audit was running and re-checked here (0 text-over-outline overlaps
now).

### D1 - page6 (`§6b`, bottom right): port name printed over the SfLow8 block - FIXED

Was: `page6.py:172  sh.port(578, lo8.r(9)[1], "outQuantity[8]", "out", bus=True)`
with `SfLow8 = sh.chip(520, 271, 40, 18)` (rectangle 520,271 - 560,289).
`port()` right-aligns an "out" name at `x - 1.2` = 576.8 with size 2.7, so the
18.4 mm label `outQuantity[8]` started at x = 558.4 - 1.6 mm inside the block
(the "o" sat on the chip border; verified on a 300 dpi crop).
Now: `SfLow8 = sh.chip(508, 271, 40, 18)` (right edge 548), text starts at
558.4 -> 10.4 mm clear. Re-measured: no overlap.

### D2 - page9 (`§8` zero tests, right): net label printed across the NOT symbol - FIXED

Was: `page9.py:183  sh.net(468, 352, "totalQuantityIsZero", anchor="start", size=2.1)`
with the NOT gate at `sh.gate("NOT", 478, 348.5, 8.0, 7.0, ...)`. The 17.7 mm
label covered x 468-485.7 while the gate occupies 478-486, so 7.7 mm of the text
lay on the triangle and the name read as "totalQuant...Zero" at 300 dpi.
Now: gate moved to x = 494 and the ALU-to-gate wire lengthened to 28 mm
(`sh.hw(466, 494, 352)`), label box 468-485.7 -> 8.3 mm clear of the symbol.
Re-measured: no overlap.

### 2.1 Cosmetic notes (not defects)

* `page7` - the eight 70 mm-wide columns are dense: `a = false` notes and
  `productLoK/productHiK` labels sit in the narrow gaps between the multiplier
  and the two gating muxes. `lint.py` finds no collision, but the columns read
  better at 300 dpi than at whole-sheet size.
* `page8 §7b` - `recordDataGate` is drawn only between the gating Mux16 select
  pin and the final And b input, without the "continues on another sheet" square
  marker that this sheet uses elsewhere for nets from sheet 6. The net name
  still identifies it.

---

## 3. Per-sheet verdict

| sheet | section | verify | lint | manual review | defects |
|-------|---------|--------|------|---------------|---------|
| page1 | overview (block diagram) | n/a | 0 | blocks, ports on the dashed boundary, op table, legend all legible | none |
| page2 | `§2` sequential write (75-143) | 42/42 | 0 | ring, valid lookups, pick ripple and address chain checked; pointer/scanAddrK/pickK/allValid... labels match HDL order | none |
| page3 | `§1`+`§3` (56-72, 145-172) | 25/25 | 0 | notOp2/op11/notOp11/isRecordOp, isReservedOp/notReservedOp/outputEnable, DMux decode and pointer update match HDL | none |
| page4 | `§4` storage (174-224) | 40/40 | 0 | 8 identical slots, three 16-bit trunks, loadK/validLoadK/validK wiring; index order matches the columns | none |
| page5 | `§5a` (229-262) | 24/24 | 0 | 8 ALU equality rows, valid gating and the 7-stage Or cascade verified stage by stage | none |
| page6 | `§5b`+`§6` (263-291) | 14/14 | 0 | address muxes, three field muxes, gating Ands and output muxes correct | D1 (fixed) |
| page7 | `§7a` (296-320) | 24/24 | 0 | product lo -> lo-mux -> validProductLoK, hi -> hi-mux -> validProductHiK, sel = validK rail | none |
| page8 | `§7b` (321-357) | 14/14 | 0 | 8-stage 32-bit chain, selected-product muxes, overflow flag | none |
| page9 | `§8` (360-407) | 38/38 | 0 | two 8-stage adder chains, Inc16/one16, zero tests | D2 (fixed) |
| page10 | `§9`+`§10` (409-493) | 26/26 | 0 | divider input muxes, divider, packaging, weighted average, output stage, op table | none |

**Summary: 0 open defects. During the audit 2 label/text placement defects were
found (D1 page6, D2 page9); both were repaired by the sheet owners and
re-verified. 0 instance-count mismatches, 0 unlabelled section nets, 0 lint
findings, 0 text-over-outline overlaps, PDF PASS.**
