# -*- coding: utf-8 -*-
"""page9.py - sheet 9 of 10.

StockFlow §8: the two accumulator trees (total stock quantity and valid
record count) and the zero tests that later sheets use.

StockFlow.hdl lines 360-407.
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
    sh = schem.Sheet("Total quantity and valid record count",
                     "§8  two accumulator trees and the zero tests they feed", 9, 10)
    sh.header("§8  quantity / count")

    Y0, PITCH = 76.0, 28.0
    ys = [Y0 + PITCH * k for k in range(8)]

    # =====================================================================
    # A. total quantity - StockFlow.hdl 362-377
    # =====================================================================
    sh.frame(10, 24, 270, 292, "§8  total quantity   StockFlow.hdl 362-377")
    MX, AX, CH = 46.0, 184.0, 207.0      # mux column, adder column, chain x

    for k, y in enumerate(ys):
        sh.chip(MX, y, 46, 20, "Mux16")
        sh.chip(AX, y, 46, 20, "Add16", F_AR)

    for k, y in enumerate(ys):
        # a = false
        sh.hw(36, MX, y + 4, bus=True)
        sh.net(41, y + 4, "false", anchor="middle", gap=0.9, color=schem.GRAY,
               size=2.0, bold=False)
        _term(sh, 36, y + 4, color=schem.GRAY)
        # b = qtyK
        sh.hw(24, MX, y + 10, bus=True)
        sh.net(25, y + 10, "qty%d[16]" % k, anchor="start", bus=True)
        _term(sh, 24, y + 10, bus=True)
        # sel = validK
        sh.hw(36, MX, y + 16)
        sh.net(36, y + 16, "valid%d" % k, anchor="start", size=2.1)
        _term(sh, 36, y + 16)
        # mux out -> adder b
        sh.hw(MX + 46, AX, y + 16, bus=True)
        sh.net((MX + 46 + AX) / 2.0, y + 16, "validQuantity%d[16]" % k, anchor="middle", bus=True)

    # Add16 chain: the running total flows down the a input (top pin)
    for k in range(7):
        y = ys[k]
        sh.vw(CH, y + 20, y + PITCH, bus=True)
        sh.netv(CH, y + 24, "totalQuantity%d[16]" % (k + 1), side="right", bus=True)

    # stage 0 a operand = constant 0
    sh.vw(CH, ys[0] - 10, ys[0], bus=True)
    sh.note(CH + 1, ys[0] - 4, "false", 2.0)
    _term(sh, CH, ys[0] - 10, color=schem.GRAY, side="top")

    # final sum: down, jog right to a free vertical lane, then on into frame C
    # (the part below frame C's border is redrawn there: its fill would hide it)
    sh.vw(CH, ys[7] + 20, 304, bus=True)
    sh.hw(CH, 244, 304, bus=True)
    sh.netv(CH, 298, "totalQuantity[16]", side="right", bus=True)

    sh.note(16, 44, "Slot k:  Mux16(a = false, b = qtyK, sel = validK) -> validQuantityK,")
    sh.note(16, 52, "so an invalid slot contributes 0 instead of its stale quantity.")
    sh.note(16, 60, "Add16 chain:  totalQuantity1..7 are the running sums;  the 8th sum is totalQuantity.")
    sh.note(16, 68, "Squares mark nets that come from another sheet (or constants);  "
                    "arrow heads mark nets that leave the sheet.")
    sh.note(16, 302, "qty0..7 and valid0..7 arrive from sheet 4 (record storage).")
    sh.note(16, 310, "totalQuantity[16] leaves to sheet 10 (weighted average) and feeds the zero test below.")

    # =====================================================================
    # B. valid record count - StockFlow.hdl 379-397
    # =====================================================================
    sh.frame(290, 24, 294, 292, "§8  valid record count   StockFlow.hdl 379-397")
    MX2, AX2, C2 = 340.0, 476.0, 498.0

    # one16 = 0x0001, built from the constant 0 by Inc16
    sh.chip(302, 38, 42, 18, "Inc16", F_AR)
    sh.hw(296, 302, 47, bus=True)
    sh.net(299, 47, "false", anchor="middle", gap=0.9, color=schem.GRAY, size=2.0,
           bold=False)
    _term(sh, 296, 47, color=schem.GRAY)
    sh.vw(312, 56, ys[7] + 10, bus=True)          # the one16 distribution bus
    sh.netv(312, 64, "one16[16]", side="left", bus=True)

    for k, y in enumerate(ys):
        sh.chip(MX2, y, 44, 20, "Mux16")
        sh.chip(AX2, y, 44, 20, "Add16", F_AR)
        # b = one16 (from the bus, junction dot except at the bus end)
        sh.hw(312, MX2, y + 10, bus=True)
        if k < 7:
            sh.dot(312, y + 10)
        # a = false
        sh.hw(330, MX2, y + 4, bus=True)
        sh.net(335, y + 4, "false", anchor="middle", gap=0.9, color=schem.GRAY,
               size=2.0, bold=False)
        _term(sh, 330, y + 4, color=schem.GRAY)
        # sel = validK
        sh.hw(330, MX2, y + 16)
        sh.net(330, y + 16, "valid%d" % k, anchor="start", size=2.1)
        _term(sh, 330, y + 16)
        # mux out -> adder b
        sh.hw(MX2 + 44, AX2, y + 16, bus=True)
        sh.net((MX2 + 44 + AX2) / 2.0, y + 16, "validBit%d[16]" % k, anchor="middle", bus=True)

    # Add16 chain counting the valid slots
    for k in range(7):
        y = ys[k]
        sh.vw(C2, y + 20, y + PITCH, bus=True)
        sh.netv(C2, y + 24, "validCount%d[16]" % (k + 1), side="right", bus=True)

    sh.vw(C2, ys[0] - 10, ys[0], bus=True)
    sh.note(C2 + 1, ys[0] - 4, "false", 2.0)
    _term(sh, C2, ys[0] - 10, color=schem.GRAY, side="top")

    # final count leaves the sheet
    sh.vw(C2, ys[7] + 20, 306, bus=True)
    sh.arrow(C2, 306, 556, 306, bus=True)
    sh.net(C2 + 2, 306, "validCount[16]", anchor="start", bus=True)

    sh.note(360, 44, "validBitK = one16 when validK = 1, else 0.")
    sh.note(360, 52, "The Add16 chain counts the valid slots: validCount = 0..8.")
    sh.note(294, 302, "Inc16 builds one16 = 0x0001 from the constant 0 (a 16-bit value 1).")
    sh.note(294, 310, "validCount[16] leaves to sheet 10 (op=011 result value).")

    # =====================================================================
    # C. zero tests used by later sheets - StockFlow.hdl 399-407
    # =====================================================================
    sh.frame(10, 324, 574, 80,
             "§8  zero tests used by later sheets   StockFlow.hdl 399-407")

    # packSize -> SfZext8 -> ALU zero test -> Not
    sh.chip(34, 348, 54, 20, "SfZext8", F_AR)
    sh.hw(18, 34, 358, bus=True)
    sh.net(18, 358, "packSize[8]", anchor="start", bus=True)
    _term(sh, 18, 358, bus=True)
    sh.hw(88, 116, 358, bus=True)
    sh.net(90, 358, "packSize16[16]", anchor="start", bus=True)
    sh.chip(116, 345, 46, 26, "ALU", F_AR)
    sh.hw(102, 116, 370, bus=True)
    sh.net(109, 370, "false", anchor="middle", gap=0.9, color=schem.GRAY, size=2.0,
           bold=False)
    _term(sh, 102, 370, color=schem.GRAY)
    sh.hw(162, 184, 358)
    sh.net(164, 358, "packSizeIsZero", anchor="start", size=2.1)
    sh.gate("NOT", 184, 354.5, 8.0, 7.0, n_in=1, fill=F_CT)
    sh.arrow(193.6, 358, 222, 358)
    sh.net(195, 358, "packSizeNonZero", anchor="start", size=2.1)

    # totalQuantity -> ALU zero test -> Not
    sh.vw(244, 304, 376, bus=True)                # crossing drawn after frame C
    sh.hw(244, 404, 376, bus=True)
    sh.net(324, 376, "totalQuantity[16]", anchor="middle", bus=True)
    sh.vw(404, 352, 376, bus=True)
    sh.hw(404, 420, 352, bus=True)
    sh.chip(420, 340, 46, 26, "ALU", F_AR)
    sh.hw(410, 420, 364, bus=True)
    sh.net(415, 364, "false", anchor="middle", gap=0.9, color=schem.GRAY, size=2.0,
           bold=False)
    _term(sh, 410, 364, color=schem.GRAY)
    sh.hw(466, 494, 352)
    sh.net(468, 352, "totalQuantityIsZero", anchor="start", size=2.1)
    sh.gate("NOT", 494, 348.5, 8.0, 7.0, n_in=1, fill=F_CT)
    sh.arrow(503.6, 352, 534, 352)
    sh.net(505, 352, "totalQuantityNonZero", anchor="start", size=2.1)

    sh.note(16, 384, "ALU as zero test:  x = input, y = 0 (zy = 1)  =>  zr = (x == 0).")
    sh.note(16, 392, "packSize is zero-extended to 16 bits first (the divider needs a 16-bit divisor);  "
                     "totalQuantity is already 16 bits.")
    sh.note(16, 400, "packSizeNonZero / totalQuantityNonZero leave to sheet 10 "
                     "(packaging guard / weighted-average guard).")

    sh.footer()
    return sh
