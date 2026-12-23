# -*- coding: utf-8 -*-
"""page1.py - sheet 1: StockFlow architecture overview (block diagram)."""
import schem
from schem import NAVY, INK, GRAY, LGRAY, FRAME
from schem import FILL_CHIP, FILL_STORE, FILL_CTRL, FILL_ARITH, FILL_OUT

TOTAL = 10
CHIP_L, CHIP_R = 40.0, 548.0
CHIP_T, CHIP_B = 44.0, 374.0

CH_A = {"writeEnable": 108.0, "address": 112.0, "load": 118.0, "outputEnable": 124.0}
CH_C = {"mul2acc": 304.0, "acc2div": 308.0, "packSize": 312.0}


class Box:
    """Overview block: rectangle + title + section tag + rows of inner cells."""

    def __init__(self, sh, x, y, w, h, title, tag="", fill=FILL_CHIP, rows=None,
                 lines=None, note=None, title_size=3.25):
        self.sh, self.x, self.y, self.w, self.h = sh, x, y, w, h
        sh.rect(x, y, w, h, fill, NAVY, 0.6, r=2.2)
        sh.text(x + w / 2.0, y + 10.5, title, title_size, "middle", NAVY, False, True)
        if tag:
            sh.text(x + w / 2.0, y + 15.6, tag, 2.2, "middle", GRAY)
        yy = y + 22.0
        for ln in (lines or []):
            sh.text(x + w / 2.0, yy, ln, 2.05, "middle", INK)
            yy += 4.5
        for row in (rows or []):
            total = sum(c[1] for c in row) + 3.0 * (len(row) - 1)
            cx = x + (w - total) / 2.0
            for label, cw in row:
                sh.rect(cx, yy, cw, 11.0, (255, 255, 255), NAVY, 0.32, r=0.7)
                fs = 2.0
                while schem.text_width(label, fs) > cw - 1.6 and fs > 1.6:
                    fs -= 0.05
                sh.text(cx + cw / 2.0, yy + 7.4, label, fs, "middle", INK)
                cx += cw + 3.0
            yy += 14.0
        if note:
            sh.text(x + w / 2.0, yy + 3.4, note, 1.95, "middle", GRAY)

    def l(self, off):
        return (self.x, self.y + off)

    def r(self, off):
        return (self.x + self.w, self.y + off)

    def t(self, off):
        return (self.x + off, self.y)

    def b(self, off):
        return (self.x + off, self.y + self.h)

    @property
    def cx(self):
        return self.x + self.w / 2.0


def build():
    sh = schem.Sheet("StockFlow - architecture overview",
                     "eight-slot stock-control unit  \u00b7  COMP1036 Project 2  \u00b7  "
                     "every label is an HDL variable name of StockFlow.hdl",
                     1, TOTAL)
    sh.header("sheet 1  \u00b7  top level")

    # ---------------------------------------------------------------- boundary
    sh.rect(CHIP_L, CHIP_T, CHIP_R - CHIP_L, CHIP_B - CHIP_T, None, GRAY, 0.5, r=3.0,
            dash=(3.4, 1.8))
    sh.text(CHIP_L + 2.0, CHIP_B - 2.5, "StockFlow", 2.4, "start", GRAY, False, True)

    # ------------------------------------------------------------------ row 1
    ctrl = Box(sh, 72, 54, 92, 50, "Control", "\u00a71  \u00b7  gate logic", FILL_CTRL,
               lines=["notReset, writeEnable", "isRecordOp, isReservedOp",
                      "outputEnable"], note="4 \u00d7 Not + 5 \u00d7 And")

    scan = Box(sh, 186, 54, 92, 50, "Sequential-write", "\u00a72  \u00b7  first-invalid scan",
               FILL_CHIP, rows=[[("SfInc3", 20), ("SfMux8Way1", 28)],
                                [("SfMux3", 24), ("SfMux3", 24)]])
    wdec = Box(sh, 300, 54, 108, 50, "Write address", "\u00a73  \u00b7  slot decode",
               FILL_CHIP, rows=[[("SfMux3", 22), ("DMux8Way", 30), ("SfReg3", 24)]],
               note="8 \u00d7 And -> loadK, SfZext8")

    # op table panel
    otx, oty, otw, oth = 424, 54, 124, 50
    sh.rect(otx, oty, otw, oth, (252, 252, 250), FRAME, 0.45, r=1.6)
    sh.text(otx + 2.6, oty + 5.0, "op[3] (active while probe=1)", 2.45, "start", NAVY,
            False, True)
    rows = ["000  read record", "001  cost x quantity", "010  quantity / packSize",
            "011  valid record count", "100  total quantity", "101  exact total value",
            "110  weighted average", "111  reserved (outputs 0)"]
    yy = oty + 11.0
    for r in rows:
        sh.text(otx + 2.6, yy, r, 2.0, "start", INK, True)
        yy += 4.9

    # ------------------------------------------------------------------ row 2
    store = Box(sh, 96, 130, 166, 82, "Record store", "\u00a74  \u00b7  8 slots", FILL_STORE)
    for k in range(8):
        bx = 102 + k * 20.0
        sh.rect(bx, 172, 16.5, 16, (255, 255, 255), NAVY, 0.35, r=0.8)
        sh.text(bx + 8.25, 179.4, str(k), 2.4, "middle", NAVY, False, True)
        sh.text(bx + 8.25, 185.6, "Reg", 1.9, "middle", GRAY)
    sh.text(store.cx, 158.0, "8 x { 3 Register + Bit + Or }", 2.0, "middle", GRAY)
    sh.text(store.cx, 198.5, "out: idK, costK, qtyK, validK", 1.95, "middle", GRAY)
    sh.text(store.cx, 204.0, "in: itemID, unitCost, quantity16, loadK", 1.95,
            "middle", GRAY)

    dmux = Box(sh, 300, 130, 228, 82, "Record data muxes and field gating",
               "\u00a76  \u00b7  read path output", FILL_OUT,
               rows=[[("Mux8Way16", 40), ("Mux8Way16", 40), ("Mux8Way16", 40)],
                     [("Mux16", 30), ("Mux16", 30), ("SfLow8", 30)]],
               note="gated by recordDataGate -> outID, outCost, outQuantity, outAddress, found")

    # ------------------------------------------------------------------ row 3
    rsel = Box(sh, 72, 234, 114, 66, "Read address", "\u00a75b  \u00b7  found", FILL_CHIP,
               rows=[[("SfMux3", 30), ("SfMux8Way1", 40)], [("Mux", 24)]],
               note="-> readAddr, recordFound")
    srch = Box(sh, 212, 234, 114, 66, "ID search", "\u00a75a  \u00b7  lowest address",
               FILL_CHIP,
               rows=[[("ALU", 15), ("ALU", 15), ("ALU", 15), ("ALU", 15)],
                     [("ALU", 15), ("ALU", 15), ("ALU", 15), ("ALU", 15)]],
               note="And -> matchK, Or tree, SfPriEnc3 -> searchAddr")
    mul = Box(sh, 352, 234, 104, 66, "Per-record value", "\u00a77a  \u00b7  exact 16x8",
              FILL_ARITH)
    for k in range(8):
        bx = 358 + (k % 4) * 24.0
        by = 252 + (k // 4) * 19.0
        sh.rect(bx, by, 21.0, 15.0, (255, 255, 255), NAVY, 0.35, r=0.8)
        sh.text(bx + 10.5, by + 9.6, "k=%d" % k, 2.0, "middle", GRAY)
    sh.text(mul.cx, 290.0, "-> productLoK, productHiK", 1.95, "middle", GRAY)

    # ------------------------------------------------------------------ row 4
    acc = Box(sh, 72, 318, 110, 52, "Total value", "\u00a77b  \u00b7  32 bit", FILL_ARITH,
              rows=[[("SfAdd32", 15), ("SfAdd32", 15), ("SfAdd32", 15), ("SfAdd32", 15)]],
              note="8 x SfAdd32, 2 x 16 bit -> totalValue")
    tot = Box(sh, 206, 318, 110, 52, "Totals", "\u00a78  \u00b7  16 bit", FILL_ARITH,
              rows=[[("Mux16", 14), ("Add16", 14), ("Mux16", 14), ("Add16", 14)]],
              note="2 trees: totalQuantity, validCount")
    div = Box(sh, 340, 318, 100, 52, "Divider", "\u00a79  \u00b7  shared", FILL_ARITH,
              rows=[[("SfDiv27x16", 44)]],
              note="27 restoring steps, combinational")
    out = Box(sh, 464, 318, 72, 52, "Output stage", "\u00a710  \u00b7  op muxes", FILL_OUT,
              rows=[[("Mux8Way16", 34)], [("Mux16", 22)]],
              note="probe / op gating")

    # ------------------------------------------------------------------ inputs
    IN_X = 40.0
    for y, name, bus in [(58, "load", False), (68, "sequential", False),
                         (78, "reset", False), (88, "probe", False),
                         (98, "op[3]", True)]:
        sh.port(IN_X, y, name, "in", 8.0, bus)
        sh.hw(48, ctrl.x, y, bus)
    for y, name in [(140, "itemID[16]"), (156, "unitCost[16]"), (172, "quantity[8]")]:
        sh.port(IN_X, y, name, "in", 8.0, True)
        sh.hw(48, store.x, y, bus=True)

    sh.port(IN_X, 112, "address[3]", "in", 8.0, True)
    sh.wire([(48, 112), (66, 112)], bus=True)
    sh.dot(66, 112)
    sh.vw(66, 112, 250, bus=True)
    sh.arrow_path([(66, 250), (rsel.x, 250)], bus=True)
    sh.arrow_path([(66, 112), (380, CH_A["address"]), (380, wdec.y + wdec.h)], bus=True)
    sh.net(330, CH_A["address"], "address[3]", anchor="middle", bus=True, size=2.2)

    sh.port(IN_X, CH_C["packSize"], "packSize[8]", "in", 8.0, True)
    sh.wire([(48, CH_C["packSize"]), (250, CH_C["packSize"])], bus=True)
    sh.dot(250, CH_C["packSize"])
    sh.arrow_path([(250, CH_C["packSize"]), (250, tot.y)], bus=True)
    sh.arrow_path([(250, CH_C["packSize"]), (350, CH_C["packSize"]), (350, div.y)],
                  bus=True)
    sh.net(300, CH_C["packSize"], "packSize[8]", anchor="middle", bus=True, size=2.2)

    # ---------------------------------------------------------- internal wiring
    sh.arrow_path([(130, ctrl.y + ctrl.h), (130, CH_A["writeEnable"]),
                   (390, CH_A["writeEnable"]), (390, wdec.y + wdec.h)])
    sh.net(250, CH_A["writeEnable"], "writeEnable", anchor="middle")

    sh.arrow_path([(150, ctrl.y + ctrl.h), (150, CH_A["outputEnable"]),
                   (420, CH_A["outputEnable"]), (420, dmux.y)])
    sh.net(300, CH_A["outputEnable"], "outputEnable", anchor="middle")

    sh.arrow_path([(scan.x + scan.w, 66), (wdec.x, 66)], bus=True)
    sh.net(289, 66, "seqWriteAddr", anchor="middle", bus=True, size=2.1)
    sh.arrow_path([(wdec.x, 90), (scan.x + scan.w, 90)], bus=True)
    sh.net(289, 90, "pointer", anchor="middle", bus=True, size=2.1)

    sh.arrow_path([(340, wdec.y + wdec.h), (340, CH_A["load"]), (150, CH_A["load"]),
                   (150, store.y)], bus=True)
    sh.net(250, CH_A["load"], "load0 \u2026 load7", anchor="middle", bus=True, size=2.2)

    for yy, name in [(146, "id0 \u2026 id7"), (164, "cost0 \u2026 cost7"),
                     (182, "qty0 \u2026 qty7")]:
        sh.arrow_path([store.r(yy - store.y), (dmux.x, yy)], bus=True)
        sh.net(281, yy, name, anchor="middle", bus=True, size=2.2)

    sh.arrow_path([(240, store.y + store.h), (240, srch.y)], bus=True)
    sh.netv(240, 221, "id0 \u2026 id7", side="left", bus=True, size=2.05)
    sh.arrow_path([(256, store.y + store.h), (256, srch.y)], bus=True)
    sh.netv(256, 228, "valid0 \u2026 valid7", side="left", bus=True, size=2.05)
    sh.arrow_path([(110, store.y + store.h), (110, rsel.y)], bus=True)
    sh.netv(110, 222, "valid0 \u2026 valid7", side="right", bus=True, size=2.05)

    sh.arrow_path([(srch.x, 250), (rsel.x + rsel.w, 250)], bus=True)
    sh.net(199, 250, "searchAddr", anchor="middle", bus=True, size=2.05, gap=0.9)
    sh.arrow_path([(srch.x, 266), (rsel.x + rsel.w, 266)])
    sh.net(199, 266, "anyMatch", anchor="middle", size=2.05, gap=0.9)

    sh.arrow_path([(150, rsel.y), (150, 214), (330, 214), (330, dmux.y + dmux.h)])
    sh.net(330, 214, "readAddr, recordFound", anchor="start", bus=True, size=2.05)

    sh.arrow_path([(store.x + store.w, 206), (270, 206), (270, 224), (380, 224),
                   (380, mul.y)], bus=True)
    sh.net(340, 224, "cost0 \u2026 cost7, qty0 \u2026 qty7", anchor="start", bus=True,
           size=2.05)

    sh.arrow_path([(400, mul.y + mul.h), (400, CH_C["mul2acc"]),
                   (120, CH_C["mul2acc"]), (120, acc.y)], bus=True)
    sh.net(300, CH_C["mul2acc"], "validProductLo / Hi", anchor="middle", bus=True,
           size=2.1)

    sh.arrow_path([(acc.x + acc.w, 350), (196, 350), (196, CH_C["acc2div"]),
                   (360, CH_C["acc2div"]), (360, div.y)], bus=True)
    sh.net(250, CH_C["acc2div"], "totalValueLo / Hi", anchor="middle", bus=True,
           size=2.1)

    sh.arrow_path([(tot.x + tot.w, 334), (div.x, 334)], bus=True)
    sh.net(328, 334, "totalQuantity", anchor="middle", bus=True, size=2.05)

    sh.arrow_path([(div.x + div.w, 340), (out.x, 340)], bus=True)
    sh.net(452, 340, "quotient/remainder", anchor="middle", bus=True, size=1.95)

    # --------------------------------------------------------------- outputs
    OUT_X = 548.0
    for y, name, bus in [(146, "outID[16]", True), (164, "outCost[16]", True),
                         (182, "outQuantity[8]", True), (200, "outAddress[3]", True)]:
        sh.port(OUT_X, y, name, "out", 8.0, bus)
        sh.hw(dmux.x + dmux.w, OUT_X - 8.0, y, bus=bus)
    sh.port(OUT_X, 210, "found", "out", 8.0, False)
    sh.hw(dmux.x + dmux.w, OUT_X - 8.0, 210)
    for y, name, bus in [(328, "result[16]", True), (339, "quotient[16]", True),
                         (350, "remainder[16]", True), (360, "overflow", False),
                         (368, "divZero", False)]:
        sh.port(OUT_X, y, name, "out", 8.0, bus)
        sh.hw(out.x + out.w, OUT_X - 8.0, y, bus=bus)

    # ------------------------------------------------------------ legend panel
    lx, ly, lw, lh = 470, 234, 78, 66
    sh.rect(lx, ly, lw, lh, (250, 252, 255), FRAME, 0.45, r=1.6)
    sh.text(lx + 2.6, ly + 5.2, "symbols", 2.45, "start", NAVY, False, True)
    gy = ly + 13.4
    for kind in ("NOT", "AND", "OR", "XOR"):
        sh.gate(kind, lx + 3.0, gy - 3.4, 6.4, 5.4, (255, 255, 255), 0.35,
                1 if kind == "NOT" else 2)
        sh.text(lx + 12.2, gy + 0.2, kind, 2.05, "start", INK)
        gy += 8.0
    gy = ly + 47.0
    sh.hw(lx + 3.0, lx + 12.0, gy, True)
    sh.text(lx + 14.0, gy + 0.8, "16-bit bus", 2.0, "start", INK)
    gy += 5.6
    sh.hw(lx + 3.0, lx + 12.0, gy)
    sh.dot(lx + 7.5, gy)
    sh.text(lx + 14.0, gy + 0.8, "1-bit + junction", 2.0, "start", INK)
    gy += 5.6
    sh.rect(lx + 3.0, gy - 2.8, 9.0, 5.6, FILL_CHIP, NAVY, 0.35, r=0.8)
    sh.text(lx + 14.0, gy + 0.8, "sub-chip", 2.0, "start", INK)

    # ---------------------------------------------------------------- notes
    sh.text(72, 383, "sheet map", 2.3, "start", NAVY, False, True)
    sh.note(100, 383, "2 scan \u00b7 3 control + write path \u00b7 4 storage \u00b7 5 ID search "
                      "\u00b7 6 read address + record data \u00b7 7 multiply \u00b7 "
                      "8 total value \u00b7 9 totals \u00b7 10 divider + output stage", 2.2)
    sh.note(72, 390, "Read left to right / top to bottom.  This sheet shows the functional blocks "
                     "and the dominant buses; sheets 2-10 draw one HDL section each in full,")
    sh.note(72, 396, "labelling every wire with its HDL variable name.  Constants (0 / false / 1 / "
                     "true) are annotations, not nets; clock inputs are not drawn.", 2.2)
    sh.note(72, 402, "Every Register, Bit and SfReg3 updates on the clock; all read, search, "
                     "arithmetic and division logic is combinational.", 2.2)

    sh.footer()
    return sh
