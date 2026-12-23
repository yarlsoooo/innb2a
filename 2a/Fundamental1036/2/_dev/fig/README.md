# StockFlow architecture drawing set 鈥?drawing kit & rules

Goal: a 9-sheet A2-landscape vector PDF that shows the architecture of the
`StockFlow` chip (COMP1036 Project 2) as a schematic.

* sheet 1 鈥?architecture overview (Lead)
* sheets 2..9 鈥?detail schematics, one per functional section of `StockFlow.hdl`

## Files

| file | purpose |
|------|---------|
| `vg.py` | backend-neutral scene + PDF writer + PNG preview renderer. **do not edit** |
| `schem.py` | schematic primitives (gates, chips, wires, labels, frames, legend). **do not edit** |
| `build.py` | page loader / PDF+PNG builder |
| `pageN.py` | one module per sheet; **you only create/edit the page modules you own** |
| `py.cmd` | wrapper that runs the bundled Python (has Pillow) |
| `out/` | generated previews (ignored) |

Run everything from the workspace root:

```
_dev\fig\py.cmd _dev\fig\build.py --only page4 --png --dpi 120
_dev\fig\py.cmd _dev\fig\build.py --only page4 --png --dpi 300 --crop 20,40,180,120
_dev\fig\py.cmd _dev\fig\build.py --only page4,page5 --pdf _dev\fig\out\test.pdf
```

`--crop x,y,w,h` is in millimetres and is how you inspect detail at readable
resolution (the whole-sheet PNG is too small to judge labels).

Every page module exposes:

```python
import schem

def build():
    sh = schem.Sheet("sheet title", "one-line subtitle", 4, 10)  # sheet number, total sheets
    sh.header("section tag shown top-right, e.g.  搂4  record storage")
    ...
    sh.footer()          # footer text optional
    return sh
```

Each page module must be self-contained and importable at any time 鈥?build.py
loads all of them, so a broken module breaks the whole PDF.

## Coordinates and page geometry

* millimetres, origin top-left, **y grows downwards**.
* sheet is 594 脳 420 mm (A2 landscape).
* content area: x 鈭?[10, 584], y 鈭?[22, 404]. Header occupies y 鈮?19, footer y 鈮?408.
* Put the sheet's section frame(s) inside that area. Leave at least 4 mm
  between a section frame's border and anything else.

## API (`schem.Sheet`)

Wires / lines:

```python
sh.hw(x1, x2, y, bus=False)          # horizontal wire
sh.vw(x, y1, y2, bus=False)          # vertical wire
sh.wire([(x1,y1),(x2,y2),(x3,y3)], bus=False)   # arbitrary polyline
sh.arrow(x1, y1, x2, y2, bus=False)  # wire + filled arrow head
sh.dot(x, y)                         # junction dot (use bus=True colour via sh.dot(x,y) + navy pass?)
sh.line(x1,y1,x2,y2, w=0.3, color=.., dash=(2,1))
sh.bus_tick(x, y)                    # small 45掳 slash marking a bus
```

Net labels 鈥?**every wire carries the HDL variable name of its net**:

```python
sh.net(x, y, "load6", anchor="middle", bus=False)   # text sits just above the wire at (x,y)
sh.netv(x, y, "productHi0", side="left", bus=True)  # text sits beside a vertical wire
```

Use `anchor="start"`/`"end"` when several labels share one y (avoids collisions).
Never rotate text. Put bus labels on the long horizontal run; width suffix is
written inside the name, e.g. `itemID[16]`, `validProductLo3[16]`.

Gates 鈥?always real symbols, never a rectangle:

```python
g = sh.gate("AND", x, y)             # kinds: "AND","OR","NOT","XOR","NAND","NOR","XNOR"
g = sh.gate("NOT", x, y, n_in=1)
g.inp(0), g.inp(1), g.out()          # absolute anchor points; wire up to these
sh.hw(prev_x, g.inp(0)[0], g.inp(0)[1])
```

Default gate is 10 脳 9 mm (2 inputs 3.6 mm apart), which leaves room for the two
input labels above the two input wires. Keep it at least 9 mm high when both
inputs are labelled.

Sub-chips 鈥?a rounded rectangle with **only the chip name inside** (never the
inner pin names a/b/out):

```python
c = sh.chip(x, y, w, h, "SfMux3")           # fill defaults to FILL_CHIP
c = sh.chip(x, y, 26, 12, "Register", schem.FILL_STORE)
c.l(off), c.r(off), c.t(off), c.b(off)      # pin anchors, off in mm from top/left edge
sh.hw(c.l(4), prev, c.y + 4)
```

Pin `off` must sit inside the box height (e.g. for h=12 use 3/6/9).

Top-level ports (only on the overview sheet):

```python
p = sh.port(x, y, "itemID[16]", "in", bus=True)    # stub + arrow + bold name; returns wire anchor
p = sh.port(584, y, "result[16]", "out", bus=True)
```

Decorations:

```python
sh.frame(x, y, w, h, "3  slot write enables")      # section frame + heading
sh.note(x, y, "constant 0", size=2.15)             # small grey annotation
sh.text(x, y, "bold heading", 3.6, "start", schem.NAVY, False, True)
sh.legend(x, y)                                    # symbol legend panel (182 脳 37)
```

Fills: `FILL_CHIP` (ordinary part), `FILL_STORE` (registers/bits),
`FILL_CTRL` (control gates), `FILL_ARITH` (arithmetic chips), `FILL_OUT`
(output stage). Gates default to `FILL_CHIP`; pass `fill=schem.FILL_CTRL` etc.
Colours: `INK`, `NAVY`, `BUS`, `RED`, `GREEN`, `GRAY`, `FRAME`.

## Style rules for a detail sheet

1. Signal flow left 鈫?right (or top 鈫?bottom for chains), never backwards.
2. One `sh.frame(...)` per logical group; heading = `"搂<n>  <name>"` plus
   `"StockFlow.hdl lines a-b"` on the right of the frame heading if useful.
3. Net label on **every** wire; no unlabelled wire, no label without a wire.
   Constants may be labelled `0` / `1` (or `false` / `true`) in grey note text.
4. Bus wires (`bus=True`) for 16/8/3-bit nets, thin wires for 1-bit nets.
5. A junction where three wires meet: `sh.dot(x, y)`.
6. Repeat blocks (slot 0..7) must actually be drawn 8 times, as a column/row of
   identical motifs; give each repetition its own net names (`load3`, `id3`, 鈥?.
   Do not write "脳8" unless the repetition is genuinely 8 identical
   single-chip rows that are already fully represented once.
7. Text sizes: frame heading 3.7, chip name 2.9 (automatic), net label 2.25,
   annotation 2.15, small note 2.0. Do not use smaller than 2.0 mm text.
8. Keep every label at least 1.5 mm away from any other text and from
   component outlines. Verify with `--crop` at 300 dpi.
9. Reading a whole sheet must not need the HDL: add one or two `sh.note(...)`
   lines at the bottom of a frame explaining the intent of the group.

## Verify before you report done

```
_dev\fig\py.cmd _dev\fig\build.py --only pageN --png --dpi 120        # whole sheet
_dev\fig\py.cmd _dev\fig\build.py --only pageN --png --dpi 300 --crop x,y,w,h   # 2-4 crops
```

Read the PNGs with the image tool and check: no overlapping text, no wire
ending in space, no label on the wrong side of a box, arrows pointing the right
way, and that every HDL instance of your section appears exactly once.

## Coordination

* Only touch the page modules you were assigned. `vg.py`, `schem.py`,
  `build.py` are shared 鈥?ask the Lead for a change instead of editing.
* Budget a few iterations: first draft, then crops, then fix, then re-check.
* Report back: which sheet, which HDL lines covered, instance count, remaining
  known imperfections.
