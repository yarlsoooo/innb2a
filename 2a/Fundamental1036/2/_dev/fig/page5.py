# -*- coding: utf-8 -*-
"""page5.py - sheet 5: record selection, part a - the ID search of
StockFlow.hdl section 5 (lines 229-262).

    ALU(x=idK, y=itemID, zx=false, nx=false, zy=false, ny=true,
        f=true, no=true, zr=idEqualK);          x8, constant control bits
    And(a=validK, b=idEqualK, out=matchK);     x8
    Or(...)                                     x7 -> anyMatch
    SfPriEnc3(m0..m7=match0..match7, out=searchAddr);
"""
import schem

# ---- layout constants (mm) ------------------------------------------------
NROW = 8
ROW0, RP = 56.0, 26.0            # first row top, row pitch
ALUX, ALUW, ALUH = 90.0, 52.0, 16.0
ANDX, ANDY, ANDW, ANDH = 200.0, 1.7, 12.0, 9.0
MATCH_END = 470.0                # chain gate input x
BUNDLE = 440.0                   # match bundle column
CHX, CHW2, CHH2 = 470.0, 14.0, 12.0   # Or chain gate x / w / h
ENCX, ENCY, ENCW, ENCH = 470.0, 268.0, 70.0, 30.0
BGAP = 1.9


def entry(sh, x, y, d=(1.0, 0.0), bus=False, size=1.9):
    """Small solid arrow head whose tip is at the start of an incoming wire."""
    dx, dy = d
    px, py = -dy, dx
    col = schem.NAVY if bus else schem.SIG
    sh.poly([(x, y),
             (x - dx * size + px * size * 0.42, y - dy * size + py * size * 0.42),
             (x - dx * size - px * size * 0.42, y - dy * size - py * size * 0.42)],
            True, col, col, 0.1)


def row_y(k):
    return ROW0 + RP * k


def build():
    sh = schem.Sheet("ID search - compare, match, priority",
                     "§5a  eight equality detectors, valid gating, OR reduction and "
                     "lowest-slot priority encoder", 5, 10)
    sh.header("§5a  record selection - ID search")

    sh.frame(10, 24, 574, 286,
             "§5a  equality compare, valid gating and match reduction  "
             "(StockFlow.hdl 229-262)")

    # --------------------------------------------------------------- rows
    for k in range(NROW):
        y = row_y(k)
        sh.note(22, y - 1.0, "slot %d" % k, size=2.0)

        # ALU x / y inputs (16-bit buses: idK from sheet 4, itemID search key)
        entry(sh, 22, y + 6, bus=True)
        sh.hw(22, ALUX, y + 6, bus=True)
        sh.net(25, y + 6, "id%d[16]" % k, anchor="start", bus=True, gap=BGAP)
        entry(sh, 22, y + 11, bus=True)
        sh.hw(22, ALUX, y + 11, bus=True)
        sh.net(25, y + 11, "itemID[16]", anchor="start", bus=True, gap=BGAP)

        sh.chip(ALUX, y, ALUW, ALUH, "ALU", schem.FILL_ARITH)

        # zr = equality result, straight into the And
        sh.hw(ALUX + ALUW, ANDX, y + 8)
        sh.net(ALUX + ALUW + 4, y + 8, "idEqual%d" % k, anchor="start", gap=1.35)

        sh.gate("AND", ANDX, y + ANDY, ANDW, ANDH, schem.FILL_CTRL)
        entry(sh, 188, y + 4.4)
        sh.hw(188, ANDX, y + 4.4)
        sh.net(190.5, y + 4.4, "valid%d" % k, anchor="start")

        # matchK: qualified equality result, to the OR chain and the encoder
        my = y + 6.2
        sh.dot(BUNDLE, my)
        sh.net(216, my, "match%d" % k, anchor="start")
        if k == 0:
            sh.wire([(ANDX + ANDW, my), (MATCH_END - 16.0, my),
                     (MATCH_END - 16.0, row_y(1) + 1.4),
                     (MATCH_END, row_y(1) + 1.4)])
        else:
            sh.hw(ANDX + ANDW, MATCH_END, my)

    # ----------------------------------------------------------- OR chain
    chain_labels = ("anyMatch01", "anyMatch012", "anyMatch0123", "anyMatch01234",
                    "anyMatch012345", "anyMatch0123456", "anyMatch")
    prev_out = None
    for i in range(1, NROW):
        gy = row_y(i) - 2.2
        g = sh.gate("OR", CHX, gy, CHW2, CHH2, schem.FILL_CTRL)
        if i >= 2:
            # inp0: the accumulated value, routed round the gate from above
            px, py = prev_out
            sh.wire([(px, py), (px + 8, py), (px + 8, gy - 4.2), (CHX - 10, gy - 4.2),
                     (CHX - 10, gy + 3.6), (CHX, gy + 3.6)])
            sh.net(CHX - 9, gy - 4.2, chain_labels[i - 2], anchor="start")
        prev_out = g.out()
        if i == NROW - 1:
            sh.arrow(prev_out[0], prev_out[1], prev_out[0] + 26, prev_out[1])
            sh.net(prev_out[0] + 2, prev_out[1], chain_labels[-1], anchor="start")

    # ------------------------------------------------- match bundle to encoder
    sh.wire([(BUNDLE, row_y(0) + 6.2), (BUNDLE, 264.0), (505.0, 264.0),
             (505.0, ENCY)], bus=True)
    sh.netv(BUNDLE, 258.0, "match0 ... match7  (m0..m7)", side="left", bus=True,
            size=2.2)

    # how to read the reduction column
    sh.text(502, 62, "OR reduction", 2.8, "start", schem.NAVY, False, True)
    sh.note(502, 71, "one Or stage per slot, so the")
    sh.note(502, 77.5, "running value anyMatch01 ..")
    sh.note(502, 84, "anyMatch descends the column")
    sh.note(502, 90.5, "and leaves as anyMatch.")

    # ------------------------------------------------------ priority encoder
    sh.chip(ENCX, ENCY, ENCW, ENCH, "SfPriEnc3", schem.FILL_ARITH)
    sh.arrow(ENCX + ENCW, ENCY + 15, 570, ENCY + 15, bus=True)
    sh.net(ENCX + ENCW + 2, ENCY + 15, "searchAddr[3]", anchor="start", bus=True,
           gap=BGAP)

    # ------------------------------------------------------------ notes
    sh.note(22, 268,
            "all eight ALUs:  zx=0 nx=0 zy=0 ny=1 f=1 no=1   =>   zr = (idK == itemID)   "
            "- the six control pins are constant, so they are not drawn, and the ALU "
            "out bus is unused", size=2.15)
    sh.note(22, 275,
            "each row is one slot: the ALU compares the stored idK with the search key "
            "itemID, and the And qualifies that hit with the slot's valid bit",
            size=2.15)

    # ------------------------------------------------------ meaning / usage
    sh.frame(10, 318, 574, 78, "§5a  what the result means, and where it is used")
    sh.note(14, 332,
            "SfPriEnc3 returns the lowest matching slot index: searchAddr = min{ k | "
            "matchK = 1 };  the eight match bits enter it as one bundle.", size=2.15)
    sh.note(14, 340,
            "anyMatch = 'some slot matches'.  Sheet 6 uses it as the sequential-mode "
            "alternative to directFound:  Mux(a=directFound, b=anyMatch, sel=sequential "
            "-> recordFound).", size=2.15)
    sh.note(14, 348,
            "idK (16 bit) and validK (1 bit) come from sheet 4;  itemID is the 16-bit "
            "top-level search key;  searchAddr[3] goes to sheet 6, which uses it as "
            "readAddr when the read is sequential.", size=2.15)
    sh.note(14, 356,
            "match0..match7 feed the Or chain and the encoder in parallel;  the chain "
            "produces the level signal earlier, the encoder the index.", size=2.15)
    sh.note(14, 364,
            "a slot whose validK is 0 can never match, so an empty slot is skipped even "
            "if its stale idK happens to equal itemID.", size=2.15)
    sh.note(14, 380,
            "A small solid arrow head marks a net that enters the section from another "
            "sheet;  an arrow at the end of a wire marks a net that leaves it.",
            size=2.15)

    sh.footer()
    return sh
