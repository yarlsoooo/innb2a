# -*- coding: utf-8 -*-
"""page8.py - sheet 8 of 10.

StockFlow §7b: the exact total stock value (a chain of eight SfAdd32 chips
carrying the 32-bit sum as two 16-bit buses lo/hi) and the selected slot
product (two Mux8Way16, a gating Mux16 and a 16-bit overflow test).

StockFlow.hdl lines 321-357.
"""
import schem

F_AR = schem.FILL_ARITH
F_CT = schem.FILL_CTRL


def _term(sh, x, y, bus=False, color=None, size=1.6, side="left"):
    """Net terminal: a small filled square sitting just outside a wire end, so
    the net is visibly continued on another sheet (or is a constant).
    side = which side of (x, y) the wire leaves to (left/right/top/bottom)."""
    c = color if color is not None else (schem.NAVY if bus else schem.SIG)
    h = size / 2.0
    if side == "left":
        sh.rect(x - size, y - h, size, size, c, c, 0.35)
    elif side == "right":
        sh.rect(x, y - h, size, size, c, c, 0.35)
    elif side == "top":
        sh.rect(x - h, y - size, size, size, c, c, 0.35)
    else:
        sh.rect(x - h, y, size, size, c, c, 0.35)


def build():
    sh = schem.Sheet("Exact total stock value",
                     "§7b  32-bit accumulator chain and selected-product path", 8, 10)
    sh.header("§7b  total value")

    # =====================================================================
    # A. SfAdd32 chain - StockFlow.hdl 321-344
    # =====================================================================
    sh.frame(10, 24, 574, 168,
             "§7b  32-bit total-value accumulator   StockFlow.hdl 321-344")

    CW, CH = 40.0, 26.0            # SfAdd32 box
    X0, PITCH, CY = 30.0, 68.0, 112.0
    xs = [X0 + k * PITCH for k in range(8)]

    # ---- the eight SfAdd32 stages --------------------------------------
    for k in range(8):
        sh.chip(xs[k], CY, CW, CH, "SfAdd32", F_AR, name_size=2.7)

    # ---- b operand: one gated slot product per stage, enters from above
    for k in range(8):
        xl, xh = xs[k] + 10.0, xs[k] + 30.0      # blo / bhi pins
        sh.vw(xl, 58.0, CY, bus=True)
        sh.vw(xh, 58.0, CY, bus=True)
        _term(sh, xl, 58.0, bus=True, side="top")
        _term(sh, xh, 58.0, bus=True, side="top")
        sh.netv(xl, 74.0, "validProductLo%d[16]" % k, side="left", bus=True, size=2.25)
        sh.netv(xh, 88.0, "validProductHi%d[16]" % k, side="right", bus=True, size=2.25)

    # ---- stage 0 a operand: the constant 0 -----------------------------
    sh.hw(14, xs[0], CY + 8, bus=True)
    sh.net(22, CY + 8, "false", anchor="middle", gap=0.9, color=schem.GRAY, size=2.0, bold=False)
    _term(sh, 14, CY + 8, color=schem.GRAY)
    sh.hw(14, xs[0], CY + 18, bus=True)
    sh.net(22, CY + 18, "false", anchor="middle", gap=0.9, color=schem.GRAY, size=2.0, bold=False)
    _term(sh, 14, CY + 18, color=schem.GRAY)

    # ---- accumulator passing from stage to stage -----------------------
    for k in range(7):
        xa, xb = xs[k] + CW, xs[k + 1]
        sh.hw(xa, xb, CY + 8, bus=True)
        sh.net((xa + xb) / 2.0, CY + 8, "totalValueLo%d[16]" % (k + 1),
               anchor="middle", bus=True, size=2.25)
        sh.hw(xa, xb, CY + 18, bus=True)
        sh.net((xa + xb) / 2.0, CY + 18, "totalValueHi%d[16]" % (k + 1),
               anchor="middle", bus=True, size=2.25)

    # ---- final sum leaves the sheet ------------------------------------
    x7 = xs[7] + CW
    sh.arrow(x7, CY + 8, 574, CY + 8, bus=True)
    sh.net(x7 + 2, CY + 8, "totalValueLo[16]", anchor="start", bus=True, size=2.25)
    sh.arrow(x7, CY + 18, 574, CY + 18, bus=True)
    sh.net(x7 + 2, CY + 18, "totalValueHi[16]", anchor="start", bus=True, size=2.25)

    # ---- frame A notes --------------------------------------------------
    sh.note(16, 44, "from sheet 7:  validProductLo0..7 / validProductHi0..7 are the eight slot products, "
                    "already forced to 0 when the slot is invalid.")
    sh.note(16, 146, "32-bit convention:  a 32-bit value is carried as two 16-bit buses, hi and lo; "
                     "slot 0 starts from the constant 0.")
    sh.note(16, 155, "SfAdd32 pins:  alo/ahi = accumulator in (a),  blo/bhi = one gated slot product (b),  "
                     "slo/shi = sum out (s).")
    sh.note(16, 164, "Eight stages add eight products, so the last sum is the exact total stock value.")
    sh.note(16, 173, "Small squares mark nets that continue on another sheet (or constants); "
                     "arrow heads mark nets that leave the sheet.")
    sh.note(16, 182, "totalValueLo[16] / totalValueHi[16] leave to sheet 10 (divider numerator and "
                     "total-value overflow test).")

    # =====================================================================
    # B. selected slot product - StockFlow.hdl 346-357
    # =====================================================================
    sh.frame(10, 200, 574, 204,
             "§7b  selected slot product and 16-bit overflow   StockFlow.hdl 346-357")

    MW, MH = 66.0, 42.0
    MX1X, MX1Y = 56.0, 212.0       # Mux8Way16 -> selectedProductLo
    MX2Y = 288.0                   # Mux8Way16 -> selectedProductHi
    offs = [4.0 + 5.0 * i for i in range(8)]

    sh.chip(MX1X, MX1Y, MW, MH, "Mux8Way16")
    sh.chip(MX1X, MX2Y, MW, MH, "Mux8Way16")

    for k in range(8):
        sh.hw(16, MX1X, MX1Y + offs[k], bus=True)
        sh.net(17, MX1Y + offs[k], "productLo%d[16]" % k,
               anchor="start", bus=True, size=2.25)
        _term(sh, 16, MX1Y + offs[k], bus=True)
        sh.hw(16, MX1X, MX2Y + offs[k], bus=True)
        sh.net(17, MX2Y + offs[k], "productHi%d[16]" % k,
               anchor="start", bus=True, size=2.25)
        _term(sh, 16, MX2Y + offs[k], bus=True)

    # sel = readAddr[3] on both muxes (same net name = same wire)
    for my in (MX1Y, MX2Y):
        sh.hw(MX1X + MW, MX1X + MW + 22, my + 39, bus=True)
        sh.net(MX1X + MW + 2, my + 39, "readAddr[3]", anchor="start", bus=True, size=2.25)
        _term(sh, MX1X + MW + 22, my + 39, bus=True)

    # ---- selectedProductLo -> Mux16 b input ----------------------------
    sh.hw(MX1X + MW, 208, MX1Y + 13, bus=True)
    sh.net(MX1X + MW + 2, MX1Y + 13, "selectedProductLo[16]",
           anchor="start", bus=True, size=2.25)

    # ---- Mux16: a = false, b = selectedProductLo, sel = recordDataGate --
    sh.chip(208, 211, 54, 20, "Mux16")
    sh.hw(192, 208, 217, bus=True)
    sh.net(200, 217, "false", anchor="middle", gap=0.9, color=schem.GRAY, size=2.0, bold=False)
    _term(sh, 192, 217, color=schem.GRAY)
    sh.arrow(262, 221, 560, 221, bus=True)
    sh.net(264, 221, "selectedValue[16]", anchor="start", bus=True, size=2.25)

    # sel = recordDataGate: down, right and down again into the And gate
    sh.vw(238, 231, 244)
    sh.hw(238, 340, 244)
    sh.vw(340, 244, 300.4)
    sh.hw(340, 360, 300.4)
    sh.net(300, 244, "recordDataGate", anchor="middle", size=2.0)

    # ---- selectedProductHi -> ALU zero test, y = false -----------------
    sh.hw(MX1X + MW, 208, 304, bus=True)
    sh.net(MX1X + MW + 2, 304, "selectedProductHi[16]",
           anchor="start", bus=True, size=2.25)
    sh.chip(208, 295, 48, 28, "ALU", F_AR)
    sh.hw(192, 208, 316, bus=True)
    sh.net(200, 316, "false", anchor="middle", gap=0.9, color=schem.GRAY, size=2.0, bold=False)
    _term(sh, 192, 316, color=schem.GRAY)

    # zr -> Not -> selectedProductOverflow -> And
    sh.hw(256, 300, 304)
    sh.net(258, 304, "selectedProductHiIsZero", anchor="start", size=2.0)
    g = sh.gate("NOT", 300, 300.5, 8.0, 7.0, n_in=1, fill=F_CT)
    sh.hw(g.out()[0], 360, 304)
    sh.net(311, 304, "selectedProductOverflow", anchor="start", size=2.0)
    a = sh.gate("AND", 360, 297.7, 10.0, 9.0, fill=F_CT)
    sh.arrow(370, 302.2, 560, 302.2)
    sh.net(372, 302.2, "selectedValueOverflow", anchor="start", size=2.0)

    # ---- frame B notes --------------------------------------------------
    sh.note(208, 336, "ALU as zero test:  x = input, y = 0 (zy = 1)  =>  zr = (x == 0).")
    sh.note(16, 348, "Selected slot product (op = 001):  the two Mux8Way16 use sel = readAddr[3] to pick "
                     "one slot's product; product lo and product hi are the two")
    sh.note(16, 356, "16-bit halves of one 32-bit product, so each half has its own 8-way mux.  "
                     "productLo0..7 / productHi0..7 come from sheet 7.")
    sh.note(16, 366, "Mux16(a = false) forwards the lo half only while recordDataGate = 1.  "
                     "selectedProductHi != 0 means the product does not fit in 16 bits (overflow);")
    sh.note(16, 374, "the flag is ANDed with recordDataGate, so selectedValueOverflow only asserts for a real "
                     "op = 001 result.  selectedValue / selectedValueOverflow leave to sheet 10.")

    sh.footer()
    return sh
