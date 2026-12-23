# -*- coding: utf-8 -*-
"""page2.py - sheet 2 of 10: the sequential-write engine.

StockFlow.hdl section 2 (lines 75-143): the circular first-invalid scan
(7x SfInc3 + 8x SfMux8Way1), the first-invalid pick ripple (7x Not, 14x And)
and the address pick chain (7x SfMux3).

The four groups sit in four columns that share one row pitch P, so every
signal that has to travel between two columns is a straight horizontal wire.
All frames are drawn first: schem.frame paints an opaque panel, so a frame
drawn later would erase the wires that cross its border.
"""
import schem

P = 34.0                 # shared row pitch of the four columns
R0 = 44.0                # baseline (select / output level) of circular offset 0
TRUNK = 150.0            # x of the valid-bundle trunk in sec. 2.2
CX = 497.0               # sec. 2.4 chain column


def R(k):
    """Row baseline of circular offset k: the select and output level of row k."""
    return R0 + P * k


def build():
    sh = schem.Sheet("Sequential-write engine",
                     "\u00a72  circular first-invalid scan \u00b7 StockFlow.hdl lines 75-143",
                     2, 10)
    sh.header("\u00a72  scan and pick logic")

    # ---------------------------------------------------------------- frames
    sh.frame(12, 26, 108, 290, "\u00a72.1  address scan")
    sh.text(117, 30.6, "hdl 78-84", 2.3, "end", schem.GRAY)
    sh.frame(124, 26, 164, 290, "\u00a72.2  valid state lookup")
    sh.text(285, 30.6, "hdl 87-110", 2.3, "end", schem.GRAY)
    sh.frame(292, 26, 142, 290, "\u00a72.3  first-invalid pick")
    sh.text(429, 30.6, "hdl 112-133", 2.3, "end", schem.GRAY)
    sh.frame(436, 26, 146, 290, "\u00a72.4  pick the address")
    sh.text(579, 30.6, "hdl 137-143", 2.3, "end", schem.GRAY)
    sh.frame(398, 328, 184, 58, "\u00a72  parts on this sheet")

    # =====================================================================
    # 2.1  circular address scan        7 x SfInc3      (hdl 78-84)
    # =====================================================================
    # pointer[3] comes from the pointer register on sheet 3 and starts the ring
    sh.hw(12, 48, R0, bus=True)
    sh.net(16, R0, "pointer[3]", anchor="start", bus=True)
    sh.note(16, 49.2, "from sheet 3 (SfReg3)", 2.0)
    sh.dot(48, R0)
    sh.vw(48, R0, 58, bus=True)
    sh.hw(48, 180, R0, bus=True)          # sel of the validAt0 lookup

    for j in range(7):
        y = 58 + P * j
        sh.chip(26, y, 44, 13, "SfInc3")
        tap = R(j + 1)
        # output -> next chip's top pin; the last one ends on the scanAddr7 tap
        sh.vw(48, y + 13, tap if j == 6 else y + P, bus=True)
        sh.dot(48, tap)
        sh.hw(48, 180, tap, bus=True)
        sh.netv(48, tap + 2.2, "scanAddr%d[3]" % (j + 1), side="right", bus=True, gap=1.4)

    # select labels, right where the lookup muxes read them
    sh.net(158, R0, "pointer[3]", anchor="start", bus=True)
    for k in range(1, 8):
        sh.net(158, R(k), "scanAddr%d[3]" % k, anchor="start", bus=True)

    sh.note(15, 300, "scanAddr<k> = (pointer + k) mod 8: the chain walks the", 2.15)
    sh.note(15, 305, "eight slots in circular order, starting at the pointer.", 2.15)
    sh.note(15, 310, "Each SfInc3 is a 3-bit increment; the ring wraps at 8.", 2.15)

    # =====================================================================
    # 2.2  valid-state lookup           8 x SfMux8Way1   (hdl 87-110)
    # =====================================================================
    # one bundle line carries the eight slot valid bits into all eight muxes
    sh.hw(124, 180, 38, bus=True)
    sh.net(129, 38, "valid0 \u2026 valid7", anchor="start", bus=True)
    sh.dot(TRUNK, 38)
    sh.vw(TRUNK, 38, R(7) - 6, bus=True)

    for k in range(8):
        c = sh.chip(180, R(k) - 9.5, 54, 13, "SfMux8Way1")
        # 8-way data input, tapped off the bundle trunk
        sh.hw(TRUNK, c.l(3.5)[0], c.l(3.5)[1], bus=True)
        if k:
            sh.dot(TRUNK, c.l(3.5)[1])
        # output: validAt<k> -> sec. 2.3 (validAt0 feeds the first ripple stage)
        if k == 0:
            sh.hw(c.r(6.5)[0], 336, R(k) - 3)
        else:
            sh.hw(c.r(6.5)[0], 310, R(k) - 3)
        sh.net(c.r(6.5)[0] + 4, R(k) - 3, "validAt%d" % k, anchor="start")

    sh.note(128, 296, "upper left input = the valid bundle, lower left input = the", 2.15)
    sh.note(128, 301, "circular address of the same offset (see 2.1).  Each mux reads", 2.15)
    sh.note(128, 306, "one slot valid bit: validAt<k> is the state of slot at offset k.", 2.15)

    # =====================================================================
    # 2.3  first-invalid pick ripple    7 x Not, 14 x And (hdl 112-133)
    # =====================================================================
    for k in range(1, 8):
        Y = R(k) - 3
        # --- Not(validAt<k>) -> notValidAt<k>
        gn = sh.gate("NOT", 310, Y - 4.5, 9, 9, n_in=1)
        sh.vw(gn.out()[0], Y, Y - 6.3)
        sh.hw(gn.out()[0], 342, Y - 6.3)
        sh.net(gn.out()[0] + 1.8, Y - 6.3, "notValidAt%d" % k,
               anchor="start", size=2.1)
        # --- And(notValidAt<k>, allValid<0..k-1>) -> pick<k>
        gp = sh.gate("AND", 342, Y - 9, 10, 9)
        sh.hw(gp.out()[0], 470, Y - 4.5)
        sh.net(gp.out()[0] + 5, Y - 4.5, "pick%d" % k, anchor="start")
        # --- allValid<0..k-1> enters from the stage above, feeds both And gates
        if k == 1:
            sh.vw(336, R(0) - 3, Y + 4.7)      # the riser starts at validAt0
        elif k < 7:
            sh.vw(336, Y - 14, Y + 4.7)
        else:
            sh.vw(336, Y - 14, Y - 2.7)        # stage 7 has no allValid output
        sh.dot(336, Y - 2.7)
        sh.hw(336, 342, Y - 2.7)
        if k < 7:
            sh.hw(336, 342, Y + 4.7)
            # --- And(allValid<0..k-1>, validAt<k>) -> allValid<0..k>
            ga = sh.gate("AND", 342, Y + 2, 10, 9)
            sh.hw(ga.out()[0], 368, Y + 6.5)
            sh.vw(368, Y + 6.5, Y + 20)
            sh.hw(368, 336, Y + 20)
            sh.net(340, Y + 20, "allValid" + "".join(str(i) for i in range(k + 1)),
                   anchor="start")
            # --- validAt<k> also feeds the b input of the second And gate
            sh.dot(306, Y)
            sh.vw(306, Y, Y + 8.3)
            sh.hw(306, 342, Y + 8.3)

    sh.note(296, 300, "first invalid slot wins; if every slot is valid the pointer", 2.15)
    sh.note(296, 305, "itself (offset 0) is kept, so every pick is 0 and the SfMux3", 2.15)
    sh.note(296, 310, "chain of 2.4 simply passes the pointer through.", 2.15)

    # =====================================================================
    # 2.4  address pick chain          7 x SfMux3        (hdl 137-143)
    # =====================================================================
    for k in range(1, 8):
        cy = R(k) - 17
        c = sh.chip(470, cy, 54, 14, "SfMux3")
        # b = circular address of this offset (enters at the frame border)
        sh.hw(436, c.l(3.5)[0], c.l(3.5)[1], bus=True)
        sh.net(444, c.l(3.5)[1], "scanAddr%d[3]" % k, anchor="start", bus=True)
        # sel = pick<k> (wire itself is drawn by sec. 2.3)
        sh.net(444, c.l(9.5)[1], "pick%d" % k, anchor="start")
        # out = the running address; it is the a input of the next stage
        sh.vw(CX, c.b(c.w * 0.5)[1], R(k + 1) - 17 if k < 7 else 296, bus=True)
        sh.netv(CX, c.b(0.0)[1] + 6.0,
                ("seqWrite%d[3]" % (k - 1)) if k < 7 else "seqWriteAddr[3]",
                side="right", bus=True)

    # stage 1's a input: the pointer itself
    sh.vw(CX, 26, R(1) - 17, bus=True)
    sh.netv(CX, 45, "pointer[3]", side="right", bus=True)
    sh.note(501, 51, "a = pointer, from", 2.0)
    sh.note(501, 55, "sheet 3 (SfReg3)", 2.0)
    sh.arrow(CX, 296, CX, 302, color=schem.GRAY)

    sh.note(440, 305, "a = running address, b = scanAddr<k>, sel = pick<k>.", 2.15)
    sh.note(440, 310, "seqWriteAddr[3] leaves this sheet for sheet 3.", 2.15)

    # ---------------------------------------------------------- parts panel
    sh.note(403, 341, "7 \u00d7 SfInc3        ring addresses scanAddr1 \u2026 scanAddr7", 2.2)
    sh.note(403, 347, "8 \u00d7 SfMux8Way1   one valid-bit lookup per offset", 2.2)
    sh.note(403, 353, "7 \u00d7 Not            notValidAt1 \u2026 notValidAt7", 2.2)
    sh.note(403, 359, "13 \u00d7 And           pick1..7 and allValid01..allValid0123456", 2.2)
    sh.note(403, 365, "7 \u00d7 SfMux3       seqWrite0 \u2026 seqWriteAddr", 2.2)
    sh.note(403, 372, "42 parts, one drawing each, StockFlow.hdl 75-143", 2.2)
    sh.note(403, 379, "all wires carry their HDL net name", 2.2)

    # =====================================================================
    # bottom band: how to read sec. 2
    # =====================================================================
    sh.text(12, 336, "\u00a72  how the engine finds a free slot", 3.6,
            "start", schem.NAVY, False, True)
    sh.note(12, 344, "1  The pointer names the slot to inspect first; the seven SfInc3 chips turn it into the circular", 2.25)
    sh.note(12, 349, "    order scanAddr1 \u2026 scanAddr7, so offset k is slot (pointer + k) mod 8.  2  Eight SfMux8Way1", 2.25)
    sh.note(12, 354, "    lookups read the valid bit of every offset, giving validAt0 \u2026 validAt7 in circular order.", 2.25)
    sh.note(12, 359, "3  The pick column is a ripple: pick<k> = notValidAt<k> AND allValid<0..k-1>, and the next", 2.25)
    sh.note(12, 364, "    allValid<0..k> = allValid<0..k-1> AND validAt<k>, so the first invalid slot wins.", 2.25)
    sh.note(12, 369, "4  The seven SfMux3 stages keep the running address and take scanAddr<k> only when pick<k> is 1;", 2.25)
    sh.note(12, 374, "    the last stage drives seqWriteAddr[3], which sheet 3 turns into one slot write enable.", 2.25)
    sh.note(12, 382, "Direction of travel:  pointer -> 2.1 ring -> 2.2 lookups -> 2.3 pick ripple -> 2.4 address chain -> sheet 3.", 2.15)

    sh.footer()
    return sh
