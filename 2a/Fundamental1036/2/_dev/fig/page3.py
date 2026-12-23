# -*- coding: utf-8 -*-
"""page3.py - sheet 3 of 10: control signals and the write path.

StockFlow.hdl section 1 (lines 56-72): the write strobe, the op-class decode
and the reserved-op / output-enable gating.
StockFlow.hdl section 3 (lines 145-172): write address, the 3-to-8 slot
decoder with its 8 write-enable gates, the pointer update register and the
quantity zero-extension.

Frames are drawn before their contents: schem.frame paints an opaque panel, so
a frame drawn later would erase the wires that cross its border.
"""
import schem


def const_in(sh, x, y):
    """Constant input pin: short stub closed by a small grey terminal square."""
    x2 = x - 9.0
    sh.hw(x2, x, y)
    sh.rect(x2 - 2.2, y - 1.1, 2.2, 2.2, (214, 219, 227), schem.GRAY, 0.35)


def out_arrow(sh, x1, x2, y):
    """Grey arrow: this net leaves the group / the sheet here."""
    sh.arrow(x1, y, x2, y, color=schem.GRAY)


def build():
    sh = schem.Sheet("Control and write path",
                     "\u00a71 + \u00a73  control signals, slot decoding, pointer - "
                     "StockFlow.hdl lines 56-72 and 145-172",
                     3, 10)
    sh.header("\u00a71  control  \u00b7  \u00a73  write path")

    # ---------------------------------------------------------------- frames
    sh.frame(12, 26, 340, 168, "\u00a71  control signals")
    sh.text(349, 30.6, "hdl 56-72", 2.3, "end", schem.GRAY)
    sh.frame(358, 26, 224, 168, "\u00a73.2  pointer update")
    sh.text(579, 30.6, "hdl 164-168", 2.3, "end", schem.GRAY)
    sh.frame(12, 200, 340, 188, "\u00a73.1  write address and slot enables")
    sh.text(349, 204.6, "hdl 148-160", 2.3, "end", schem.GRAY)
    sh.frame(358, 200, 224, 56, "\u00a73.3  quantity zero-extension")
    sh.text(579, 204.6, "hdl 172", 2.3, "end", schem.GRAY)
    sh.frame(358, 262, 224, 126, "\u00a73  how the write path works")

    # =====================================================================
    # 1.1  write strobe:  notReset = NOT reset,  writeEnable = load AND notReset
    # =====================================================================
    sh.hw(12, 44, 62.5)
    sh.net(14, 62.5, "reset", anchor="start")
    gn = sh.gate("NOT", 44, 58, 9, 9, n_in=1)
    sh.hw(gn.out()[0], 96, 62.5)
    sh.net(58, 62.5, "notReset", anchor="start")
    # load enters above the NOT and drops into the upper AND input
    sh.hw(12, 84, 44)
    sh.vw(84, 44, 58.9)
    sh.hw(84, 96, 58.9)
    sh.net(14, 44, "load", anchor="start")
    ga = sh.gate("AND", 96, 56.2, 10, 9)
    sh.hw(ga.out()[0], 150, 60.7)
    sh.net(110, 60.7, "writeEnable", anchor="start")
    out_arrow(sh, 150, 160, 60.7)
    sh.note(110, 66.4, "chip enable for every slot write -> 3.1", 2.0)
    # notReset also leaves for the slot valid-bit gates of sheet 4
    sh.dot(76, 62.5)
    sh.vw(76, 62.5, 74)
    sh.arrow(76, 74, 86, 74, color=schem.GRAY)
    sh.note(88, 74, "notReset -> sheet 4 (valid-bit gates)", 2.0)

    # =====================================================================
    # 1.2  op-class decode:  notOp2, op11, notOp11 -> isRecordOp
    # =====================================================================
    sh.hw(12, 40, 90)
    sh.net(14, 90, "op[2]", anchor="start")
    gn = sh.gate("NOT", 40, 85.5, 9, 9, n_in=1)      # notOp2
    sh.hw(gn.out()[0], 130, 90)
    sh.net(53, 90, "notOp2", anchor="start")
    sh.hw(12, 56, 104)
    sh.net(14, 104, "op[1]", anchor="start")
    sh.hw(12, 56, 107.6)
    sh.net(14, 107.6, "op[0]", anchor="start")
    ga = sh.gate("AND", 56, 101.3, 10, 9)            # op11
    sh.hw(ga.out()[0], 86, 105.8)
    sh.net(69, 105.8, "op11", anchor="start")
    gn = sh.gate("NOT", 86, 101.3, 9, 9, n_in=1)     # notOp11
    sh.hw(gn.out()[0], 124, 105.8)
    sh.vw(124, 105.8, 93.6)
    sh.hw(124, 130, 93.6)
    sh.net(99, 105.8, "notOp11", anchor="start")
    ga = sh.gate("AND", 130, 87.3, 10, 9)            # isRecordOp
    sh.hw(ga.out()[0], 186, 91.8)
    sh.net(146, 91.8, "isRecordOp", anchor="start")
    out_arrow(sh, 186, 196, 91.8)
    sh.note(146, 97.4, "op = 000/001/010 -> sheet 6", 2.0)

    # =====================================================================
    # 1.3  reserved op:  isReservedOp, notReservedOp -> outputEnable
    # =====================================================================
    # op11 drops out of 1.2 as a real wire; op[2] is re-referenced as one bit
    # of the op bus, which keeps this row free of crossings
    sh.dot(80, 105.8)
    sh.vw(80, 105.8, 159.7)
    sh.hw(80, 90, 159.7)
    sh.hw(12, 90, 163.3)
    sh.net(14, 163.3, "op[2]", anchor="start")
    ga = sh.gate("AND", 90, 157, 10, 9)              # isReservedOp
    sh.hw(ga.out()[0], 130, 161.5)
    sh.net(103, 161.5, "isReservedOp", anchor="start")
    gn = sh.gate("NOT", 130, 157, 9, 9, n_in=1)      # notReservedOp
    sh.hw(gn.out()[0], 150, 161.5)
    sh.vw(150, 161.5, 150.7)
    sh.hw(150, 250, 150.7)
    sh.net(154, 150.7, "notReservedOp", anchor="start")
    ga = sh.gate("AND", 250, 148, 10, 9)             # outputEnable
    sh.net(264, 152.5, "outputEnable", anchor="start")
    sh.hw(ga.out()[0], 320, 152.5)
    out_arrow(sh, 320, 330, 152.5)
    sh.note(264, 158.2, "probe=1 and op != 111 -> sheet 6 and 10", 2.0)
    # probe is a chip input: it enters at the bottom border of the frame
    sh.vw(240, 194, 154.3)
    sh.hw(240, 250, 154.3)
    sh.netv(240, 178, "probe", side="left")
    sh.note(208, 178, "chip input", 2.0)

    sh.note(15, 180, "reset and load gate every write; op[2], op[1], op[0] are the three bits of the op bus.", 2.15)
    sh.note(15, 186, "isRecordOp marks op 000-010, outputEnable is 0 for probe = 0 and for the reserved op 111.", 2.15)

    # destination summary of the gating results (fills the right of 1.x)
    sh.text(212, 84, "gating results and their consumers", 2.6,
            "start", schem.NAVY, False, True)
    sh.note(212, 92, "notReset      = NOT reset: 0 suppresses every slot write -> sheet 4", 2.1)
    sh.note(212, 98, "writeEnable   = load AND notReset -> 3.1, the slot write enables", 2.1)
    sh.note(212, 104, "isRecordOp    = op 000/001/010 -> sheet 6 (record fields)", 2.1)
    sh.note(212, 110, "outputEnable  = probe AND NOT isReservedOp -> sheets 6 and 10", 2.1)

    # =====================================================================
    # 3.1  write address, 3-to-8 decoder, slot write enables
    # =====================================================================
    # SfMux3: direct address or the sequential-write address of sec. 2
    sh.hw(12, 44, 253.5, bus=True)
    sh.net(14, 253.5, "address[3]", bus=True, anchor="start")
    sh.hw(12, 44, 259, bus=True)
    sh.net(14, 259, "seqWriteAddr[3]", bus=True, anchor="start")
    sh.hw(12, 44, 264)
    sh.net(14, 264, "sequential", anchor="start")
    sh.chip(44, 250, 52, 18, "SfMux3")
    sh.hw(96, 170, 259, bus=True)
    sh.net(100, 259, "writeAddr[3]", bus=True, anchor="start")
    sh.note(14, 272, "a = direct address, b = seqWriteAddr (from sheet 2), sel = sequential", 2.0)

    c = sh.chip(170, 214, 46, 132, "DMux8Way")
    const_in(sh, c.l(53)[0], c.l(53)[1])
    sh.note(130, 252.5, "in = true (constant 1)", 2.0)
    sh.note(130, 264, "a 3-to-8 one-hot decoder", 2.0)

    # 8 x And(writeEnable, decK -> loadK)
    sh.vw(250, 200, 345.6)                 # writeEnable rail, from sec. 1
    sh.netv(250, 214, "writeEnable", side="right")
    for k in range(8):
        dy = 230.0 + 16.0 * k              # dec<k> level = DMux output level
        gy = dy - 2.7                      # And gate top
        sh.hw(c.r(16 + 16 * k)[0], 290, dy)   # dec<k>
        sh.net(258, dy, "dec%d" % k, anchor="start")
        sh.dot(250, gy + 6.3)
        sh.hw(250, 290, gy + 6.3)          # writeEnable into the lower input
        ga = sh.gate("AND", 290, gy, 10, 9)
        sh.hw(ga.out()[0], 352, gy + 4.5)
        sh.net(302, gy + 4.5, "load%d" % k, anchor="start")

    sh.note(14, 300, "load<k> = writeEnable AND dec<k>: only the addressed slot is written,", 2.15)
    sh.note(14, 306, "and only while a load is pending (reset disables it through notReset).", 2.15)
    sh.note(300, 362, "load0 ... load7 -> sheet 4", 2.0)
    sh.note(300, 368, "writeAddr[3], dec0 ... dec7 -> sheet 4", 2.0)
    sh.note(14, 372, "address[3] and sequential are chip inputs; seqWriteAddr[3] comes from sheet 2.", 2.15)

    # =====================================================================
    # 3.2  pointer update:  nextPointerSeq, nextPointer, SfReg3 -> pointer
    # =====================================================================
    sh.hw(358, 382, 86.5, bus=True)
    sh.net(360, 86.5, "seqWriteAddr[3]", bus=True, anchor="start")
    sh.chip(382, 80, 48, 13, "SfInc3")
    sh.hw(430, 456, 86.5, bus=True)
    sh.net(432, 86.5, "nextPointerSeq[3]", bus=True, anchor="start")
    sh.chip(456, 83, 52, 18, "SfMux3")
    sh.hw(508, 528, 92, bus=True)
    sh.net(509, 92, "nextPointer[3]", bus=True, size=2.1, anchor="start")
    sh.chip(528, 85, 44, 20, "SfReg3")
    sh.hw(572, 576, 95, bus=True)
    sh.vw(576, 95, 194, bus=True)
    sh.netv(576, 132, "pointer[3]", side="left", bus=True)
    sh.note(470, 72, "clocked register (clock not drawn)", 2.0)
    # b = false constant
    const_in(sh, 456, 92)
    sh.note(428, 100, "b = false (constant 0)", 2.0)
    # sel = reset
    sh.hw(358, 456, 97)
    sh.net(360, 97, "reset", anchor="start")
    # pointerLoad = Or(reset, sequentialPointerLoad)
    sh.hw(358, 480, 130.7)
    sh.net(360, 130.7, "reset", anchor="start")
    sh.hw(358, 400, 142.7)
    sh.net(360, 142.7, "load", anchor="start")
    sh.hw(358, 400, 146.3)
    sh.net(360, 146.3, "sequential", anchor="start")
    ga = sh.gate("AND", 400, 140, 10, 9)
    sh.hw(ga.out()[0], 470, 144.5)
    sh.net(414, 144.5, "sequentialPointerLoad", anchor="start")
    sh.vw(470, 144.5, 134.3)
    sh.hw(470, 480, 134.3)
    go = sh.gate("OR", 480, 128, 12, 9)
    sh.hw(go.out()[0], 514, 132.5)
    sh.net(494, 132.5, "pointerLoad", anchor="start")
    sh.vw(514, 132.5, 99)
    sh.hw(514, 528, 99)
    sh.note(362, 160, "after a sequential write the pointer advances to writeAddr + 1;", 2.15)
    sh.note(362, 166, "reset forces it to 0, a direct load leaves it untouched.", 2.15)
    sh.note(362, 172, "pointer[3] feeds the scan chain of sheet 2.", 2.0)

    # =====================================================================
    # 3.3  quantity zero-extension
    # =====================================================================
    sh.hw(358, 420, 222.5)
    sh.net(362, 222.5, "quantity[8]", anchor="start")
    sh.chip(420, 216, 60, 14, "SfZext8")
    sh.hw(480, 582, 222.5, bus=True)
    sh.net(484, 222.5, "quantity16[16]", bus=True, anchor="start")
    sh.note(362, 242, "quantity is 8-bit while the slots need 16-bit, so it is", 2.15)
    sh.note(362, 248, "zero-extended once here and used by every slot (sheet 4).", 2.15)
    sh.note(486, 228, "-> sheet 4", 2.0)

    # =====================================================================
    # bottom right: reading guide
    # =====================================================================
    sh.note(362, 276, "writeAddr is either the direct address or the address the scan", 2.2)
    sh.note(362, 282, "chain of sheet 2 picked for a sequential write (sel = sequential).", 2.2)
    sh.note(362, 290, "DMux8Way with in = true is a pure 3-to-8 decoder: for exactly", 2.2)
    sh.note(362, 296, "one k, dec<k> = 1 and all seven other outputs are 0.", 2.2)
    sh.note(362, 304, "load<k> = writeEnable AND dec<k>, so a load pulse reaches only the", 2.2)
    sh.note(362, 310, "addressed slot, and reset suppresses it through notReset.", 2.2)
    sh.note(362, 318, "The pointer advances to writeAddr + 1 after a sequential write and", 2.2)
    sh.note(362, 324, "is cleared by reset; a direct load leaves it untouched.", 2.2)
    sh.note(362, 332, "quantity[8] is zero-extended once to quantity16[16].", 2.2)
    sh.note(362, 342, "25 parts on this sheet: 14 And, 4 Not, 2 SfMux3, 1 Or, 1 SfInc3,", 2.15)
    sh.note(362, 348, "1 SfReg3, 1 SfZext8, 1 DMux8Way - one drawing per HDL instance.", 2.15)
    sh.note(362, 356, "Signals leaving: load0..load7, writeAddr[3], dec0..dec7 and", 2.15)
    sh.note(362, 362, "quantity16[16] to sheet 4; pointer[3] to sheet 2; isRecordOp and", 2.15)
    sh.note(362, 368, "outputEnable to sheets 6 and 10; notReset to sheets 3 and 4.", 2.15)
    sh.note(362, 378, "Grey squares mark constants (in = true, b = false); grey arrows", 2.15)
    sh.note(362, 384, "mark the signals that leave a group or the sheet.", 2.15)

    sh.footer()
    return sh
