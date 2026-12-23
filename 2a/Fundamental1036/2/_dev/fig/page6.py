# -*- coding: utf-8 -*-
"""page6.py - sheet 6: read address, record found and record-field gating.

StockFlow.hdl lines 263-291 (the tail of section 5b and the whole of
section 6).  Signal flow is left column (the two read-address muxes and the
two AND gates of the data-gating control) -> centre column (the three
Mux8Way16 that read the selected slot) -> right column (the Mux16 / SfLow8 /
SfMux3 output stage that ends in the chip output ports).

Input stubs start on their section frame border, i.e. the signal enters the
group from elsewhere in the chip; every junction where a third wire meets is
dotted.
"""
import schem


# ------------------------------------------------------------------ helpers
def stub(sh, x0, x1, y, name, bus=False, size=2.25, lx=None):
    """A labelled input stub from the frame border x0 to a pin at (x1, y)."""
    sh.hw(x0, x1, y, bus=bus)
    sh.net(x0 + 2 if lx is None else lx, y, name, anchor="start", bus=bus, size=size)


def build():
    sh = schem.Sheet("Read address and record data",
                     "\u00a75b + \u00a76  slot selection, found flag, record-field gating",
                     6, 10)
    sh.header("\u00a75b + \u00a76  read path")

    # every frame is drawn first: the frames are filled, so a wire that runs
    # from one group into another must be drawn on top of both fills
    sh.frame(10, 24, 200, 208,
             "\u00a75b  read address and record found   (263-267, 290)")
    sh.frame(226, 24, 180, 290,
             "\u00a76a  selected-slot field muxes   (272-279)")
    sh.frame(422, 24, 162, 322,
             "\u00a76b  gated record outputs   (285-289)")
    sh.frame(10, 240, 200, 164,
             "\u00a76b  record data gating control   (281-291)")

    # =====================================================================
    # frame 1: §5b  read address selection and record found
    # =====================================================================

    # ---- SfMux3(a=address, b=searchAddr, sel=sequential -> readAddr)
    m3 = sh.chip(44, 42, 48, 28, "SfMux3")
    stub(sh, 10, m3.l(7)[0], m3.l(7)[1], "address[3]", bus=True)
    stub(sh, 10, m3.l(14)[0], m3.l(14)[1], "searchAddr[3]", bus=True)
    stub(sh, 10, m3.l(21)[0], m3.l(21)[1], "sequential")
    # readAddr leaves to the right and runs down the distribution rail
    sh.hw(m3.r(14)[0], 218, m3.r(14)[1], bus=True)
    sh.net(m3.r(14)[0] + 5, m3.r(14)[1], "readAddr[3]", anchor="start", bus=True)

    # ---- SfMux8Way1(valid0..valid7, sel=address -> directFound)
    m8 = sh.chip(44, 110, 52, 34, "SfMux8Way1")
    sh.hw(10, m8.l(9)[0], m8.l(9)[1], bus=True)
    sh.net(12, m8.l(9)[1], "valid0 ... valid7", anchor="start", bus=True, size=2.2)
    stub(sh, 10, m8.l(25)[0], m8.l(25)[1], "address[3]", bus=True)
    sh.note(12, 100,
            "valid0 ... valid7: the eight 1-bit valid states of the record bank (sheet 4),",
            size=2.05)
    sh.note(12, 106,
            "carried here as one labelled bundle so that the sheet stays readable",
            size=2.05)

    # ---- Mux(a=directFound, b=anyMatch, sel=sequential -> recordFound)
    mx = sh.chip(114, 170, 40, 22, "Mux")
    sh.wire([(m8.r(17)[0], m8.r(17)[1]), (106, m8.r(17)[1]), (106, 176), mx.l(6)])
    sh.net(m8.r(17)[0] + 2, m8.r(17)[1], "directFound", anchor="start")
    stub(sh, 10, mx.l(12)[0], mx.l(12)[1], "anyMatch")
    stub(sh, 10, mx.l(18)[0], mx.l(18)[1], "sequential")
    # recordFound runs down into the gating control frame and branches there
    sh.wire([(mx.r(11)[0], mx.r(11)[1]), (160, 181), (160, 196), (146, 196),
             (146, 348.4), (150, 348.4)])
    sh.netv(146, 206, "recordFound", side="right")

    sh.note(12, 160,
            "searchAddr is the lowest matching slot address (SfPriEnc3, sheet 5):",
            size=2.05)
    sh.note(12, 166,
            "sequential=0 selects address, sequential=1 selects searchAddr.",
            size=2.05)
    sh.note(12, 205,
            "Mux is the built-in 1-bit mux: it reports directFound (sequential=0)",
            size=2.05)
    sh.note(12, 211,
            "or anyMatch (sequential=1). readAddr also feeds the three field",
            size=2.05)
    sh.note(12, 217, "muxes at the centre and the outAddress mux at the bottom right.",
            size=2.05)
    sh.note(160, 96, "readAddr leaves to the right;", size=2.05)
    sh.note(160, 102, "recordFound drops into the", size=2.05)
    sh.note(160, 108, "gating control frame below.", size=2.05)

    # =====================================================================
    # frame 2: §6a  selected-slot field muxes
    # =====================================================================

    # readAddr distribution rail (x = 218, in the corridor between the frames)
    sh.vw(218, 56, 325, bus=True)
    # ... and on into the outAddress mux at the bottom of the right column
    sh.hw(218, 438, 325, bus=True)

    field_rows = [
        (70, "id0 ... id7[16]", "readID[16]"),
        (145, "cost0 ... cost7[16]", "readCost[16]"),
        (220, "qty0 ... qty7[16]", "readQuantity16[16]"),
    ]
    for i, (yb, bundle, onet) in enumerate(field_rows):
        c = sh.chip(300, yb, 56, 30, "Mux8Way16")
        # the eight data inputs drawn as one labelled bundle
        sh.hw(226, c.l(20)[0], c.l(20)[1], bus=True)
        sh.net(228, c.l(20)[1], bundle, anchor="start", bus=True, size=2.2)
        # sel = readAddr[3], tapped off the rail
        sh.hw(218, c.l(6)[0], c.l(6)[1], bus=True)
        if i < 2:
            sh.dot(218, c.l(6)[1])
        if i == 0:
            sh.net(232, c.l(6)[1], "readAddr[3]", anchor="start", bus=True, size=2.2)
        # the selected 16-bit field leaves for the right column
        sh.hw(c.r(20)[0], 438, c.r(20)[1], bus=True)
        sh.net(c.r(20)[0] + 6, c.r(20)[1], onet, anchor="start", bus=True, size=2.2)

    sh.note(232, 268,
            "One Mux8Way16 per field: it returns the 16-bit field of the slot",
            size=2.05)
    sh.note(232, 274,
            "addressed by readAddr[3].  The eight data inputs are drawn as one",
            size=2.05)
    sh.note(232, 280,
            "labelled bundle (a..h = id0 ... id7 / cost0 ... cost7 / qty0 ... qty7).",
            size=2.05)
    sh.note(232, 290,
            "qty0..qty7 are 16-bit: they carry quantity16, the SfZext8 output of sheet 3.",
            size=2.05)
    sh.note(232, 300,
            "sel is fed from the SfMux3 above; every junction on the rail is dotted.",
            size=2.05)

    # =====================================================================
    # frame 3: §6b  gated record outputs (right column)
    # =====================================================================

    # recordDataGate distribution rail inside the right column
    sh.vw(430, 76, 372)

    # ---- outID
    c1 = sh.chip(438, 70, 52, 30, "Mux16", schem.FILL_OUT)
    sh.hw(c1.r(20)[0], 571, c1.r(20)[1], bus=True)
    sh.port(578, c1.r(20)[1], "outID[16]", "out", bus=True)
    sh.net(500, c1.r(20)[1], "outID[16]", anchor="start", bus=True, size=2.2)
    sh.hw(430, c1.l(6)[0], c1.l(6)[1])
    sh.note(438, 106, "in a: false (constant 0)", size=2.0)
    sh.note(438, 118, "outID = itemID of the selected record, else 0", size=2.05)

    # ---- outCost
    c2 = sh.chip(438, 145, 52, 30, "Mux16", schem.FILL_OUT)
    sh.hw(c2.r(20)[0], 571, c2.r(20)[1], bus=True)
    sh.port(578, c2.r(20)[1], "outCost[16]", "out", bus=True)
    sh.net(500, c2.r(20)[1], "outCost[16]", anchor="start", bus=True, size=2.2)
    sh.hw(430, c2.l(6)[0], c2.l(6)[1])
    sh.note(438, 181, "in a: false (constant 0)", size=2.0)
    sh.note(438, 193, "outCost = unitCost of the selected record, else 0", size=2.05)

    # ---- readQuantityGated -> SfLow8 -> outQuantity
    c3 = sh.chip(438, 220, 52, 30, "Mux16", schem.FILL_OUT)
    sh.wire([(c3.r(20)[0], c3.r(20)[1]), (500, c3.r(20)[1]), (500, 280), (508, 280)],
            bus=True)
    sh.netv(500, 254, "readQuantityGated[16]", side="right", bus=True, size=2.1)
    lo8 = sh.chip(508, 271, 40, 18, "SfLow8", schem.FILL_OUT)
    sh.hw(lo8.r(9)[0], 571, lo8.r(9)[1], bus=True)
    sh.port(578, lo8.r(9)[1], "outQuantity[8]", "out", bus=True)
    sh.hw(430, c3.l(6)[0], c3.l(6)[1])
    sh.note(438, 256, "in a: false (constant 0)", size=2.0)
    sh.note(438, 266, "readQuantity16 is 16-bit; SfLow8 keeps bits 7..0", size=2.05)

    # ---- outAddress
    c4 = sh.chip(438, 305, 52, 30, "SfMux3", schem.FILL_OUT)
    sh.hw(c4.r(20)[0], 571, c4.r(20)[1], bus=True)
    sh.port(578, c4.r(20)[1], "outAddress[3]", "out", bus=True)
    sh.net(500, c4.r(20)[1], "outAddress[3]", anchor="start", bus=True, size=2.2)
    sh.hw(430, c4.l(6)[0], c4.l(6)[1])
    sh.note(438, 341, "in a: false (constant 0)", size=2.0)
    sh.note(438, 298,
            "outAddress = readAddr when a record was selected, else 000", size=2.05)

    # dots where the gate rail taps the four selects
    for yy in (151, 226, 311):
        sh.dot(430, yy)

    sh.note(425, 58, "sel = recordDataGate (gating control, below left)", size=2.0)
    sh.note(425, 64, "every record output is 0 until a valid record is selected",
            size=2.0)

    # =====================================================================
    # frame 4: §6b  gating control
    # =====================================================================

    # And(outputEnable, isRecordOp -> recordEnable)
    g1 = sh.gate("AND", 60, 268, 12, 12, schem.FILL_CTRL)
    stub(sh, 10, g1.inp(0)[0], g1.inp(0)[1], "outputEnable")
    stub(sh, 10, g1.inp(1)[0], g1.inp(1)[1], "isRecordOp")
    sh.hw(g1.out()[0], 130, g1.out()[1])
    sh.net(78, g1.out()[1], "recordEnable", anchor="start")

    # And(recordEnable, recordFound -> recordDataGate) and
    # And(recordEnable, recordFound -> found)
    g2 = sh.gate("AND", 150, 290, 12, 12, schem.FILL_CTRL)
    g3 = sh.gate("AND", 150, 340, 12, 12, schem.FILL_CTRL)

    # recordEnable: one vertical, tapped by both AND gates
    sh.vw(130, g1.out()[1], 343.6)
    sh.hw(130, g2.inp(0)[0], g2.inp(0)[1])
    sh.dot(130, g2.inp(0)[1])
    sh.hw(130, g3.inp(0)[0], g3.inp(0)[1])

    # recordFound comes down from the Mux in frame 1 (already routed to x = 146)
    sh.hw(146, g2.inp(1)[0], g2.inp(1)[1])
    sh.dot(146, g2.inp(1)[1])

    # recordDataGate -> the four select pins of the right column
    sh.wire([(g2.out()[0], g2.out()[1]), (172, g2.out()[1]), (172, 372), (430, 372)])
    sh.net(300, 372, "recordDataGate", anchor="middle")

    # found -> right edge output port
    sh.wire([(g3.out()[0], g3.out()[1]), (162, 380), (571, 380)])
    sh.port(578, 380, "found", "out")
    sh.net(330, 380, "found", anchor="middle")

    sh.note(16, 256, "outputEnable is 0 for probe=0 and for op=111 (sheet 3).",
            size=2.05)
    sh.note(16, 330, "recordEnable  = outputEnable AND isRecordOp", size=2.05)
    sh.note(16, 338, "recordDataGate = recordEnable AND recordFound", size=2.05)
    sh.note(16, 364,
            "found is the same AND drawn as a second HDL instance (line 291),", size=2.05)
    sh.note(16, 371, "so found and recordDataGate always carry the same value.",
            size=2.05)
    sh.note(16, 396,
            "record fields are forced to 0 unless probe=1, op is a record op "
            "(000/001/010) and a valid record was selected", size=2.05)

    sh.footer()
    return sh
