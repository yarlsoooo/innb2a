# -*- coding: utf-8 -*-
"""page10.py - sheet 10 of 10: the shared divider (section 9) and the output
stage (section 10).

StockFlow.hdl lines 409-493:
  * three Mux8Way16 that turn op[3] into the divider operands,
  * the one shared SfDiv27x16,
  * the packaging result (op=010): ceil(quantity / packSize),
  * the weighted-average operands (op=110),
  * the three output operation muxes, the outputEnable gating and the two
    status multiplexers (overflow / divZero).

The frames are painted first: schem.frame fills an opaque panel, so a frame
drawn after the wiring would erase the wires that cross its border.

Every operand bus enters through a frame border, so the sheet reads as a
closed block: nothing dangles in the middle of a frame.
"""
import schem
from schem import NAVY, INK, GRAY, FILL_CHIP, FILL_ARITH, FILL_OUT

OPNAME = ("000 read record", "001 unitCost*qty", "010 qty / packSize",
          "011 valid count", "100 total quantity", "101 exact total value",
          "110 weighted average", "111 reserved")

OFF8 = [3.0 + 3.9 * i for i in range(8)]     # data-pin offsets of a Mux8Way16
H8 = 34.0                                     # Mux8Way16 height


# ---------------------------------------------------------------- helpers
def zero(sh, x, y):
    """Grey constant '0' just left of a pin at (x, y)."""
    sh.note(x - 2.0, y + 0.78, "0", 2.0, GRAY, "end")


def mux8(sh, x, y, ins, fill=FILL_CHIP, opnotes=False):
    """Mux8Way16 block fed from the left frame border.

    ins = 8 entries: a net name, or None for a 16-bit constant 0.
    opnotes: write the op encoding of every input above its row.
    """
    c = sh.chip(x, y, 50.0, H8, "Mux8Way16", fill)
    for i, net in enumerate(ins):
        py = y + OFF8[i]
        if net:
            sh.hw(12, x, py, bus=True)
            sh.net(49, py, net, anchor="start", bus=True, size=2.15)
        else:
            zero(sh, x, py)
        if opnotes:
            sh.note(46, py - 0.62, OPNAME[i], 2.1, GRAY, "end")
    return c


def mux16(sh, x, y, fill=FILL_CHIP):
    """A Mux16 block; pins: a = l(4), b = l(9), sel = l(14), out = r(9)."""
    return sh.chip(x, y, 40.0, 18.0, "Mux16", fill)


def build():
    sh = schem.Sheet("Shared divider and output stage",
                     "\u00a79 + \u00a710  SfDiv27x16, op multiplexers, output gating",
                     10, 10)
    sh.header("\u00a79 + \u00a710  divider and outputs")

    # =====================================================================
    # frames (opaque panels -> drawn before anything that crosses a border)
    # =====================================================================
    sh.frame(12, 26, 166, 168, "\u00a79a  divider input select (sel = op)")
    sh.text(176, 32.7, "hdl 415-423", 2.3, "end", GRAY)
    sh.frame(184, 26, 96, 168, "\u00a79b  SfDiv27x16")
    sh.text(278, 32.7, "hdl 424-425", 2.3, "end", GRAY)
    sh.frame(286, 26, 172, 168, "\u00a79c  packaging result (op = 010)")
    sh.text(456, 32.7, "hdl 428-436", 2.3, "end", GRAY)
    sh.frame(464, 26, 116, 92, "\u00a79d  weighted average (op = 110)")
    sh.text(578, 32.7, "hdl 440-441", 2.3, "end", GRAY)
    sh.frame(464, 124, 116, 70, "op encoding  (probe = 1)")
    sh.frame(12, 202, 548, 142, "\u00a710a  output operation muxes and enabling")
    sh.text(558, 208.7, "hdl 446-477", 2.3, "end", GRAY)
    sh.frame(12, 344, 548, 56, "\u00a710b  status outputs")
    sh.text(558, 350.7, "hdl 479-493", 2.3, "end", GRAY)

    # =====================================================================
    # 9a  divider input multiplexers   3 x Mux8Way16        (hdl 415-423)
    # =====================================================================
    spec = ((48, [None, None, "readQuantity16", None, None, None,
                  "totalValueLo", None]),
            (96, [None, None, None, None, None, None, "totalValueHi", None]),
            (144, [None, None, "packSize16", None, None, None,
                   "totalQuantity", None]))
    for yt, ins in spec:
        mux8(sh, 72, yt, ins, FILL_CHIP)
        for idx, txt in ((2, "op = 010"), (6, "op = 110")):
            if ins[idx]:
                sh.note(46, yt + OFF8[idx] - 0.62, txt, 2.1, GRAY, "end")
        # sel = op[3]: bottom edge, then out to the left frame border
        sh.wire([(90, yt + H8), (90, yt + 40), (12, yt + 40)])
        sh.net(20, yt + 40, "op[3]", anchor="start", bus=True, size=2.2)

    # mux outputs -> divider operands (straight runs across both frame borders)
    for yt, net in ((48, "dividerNumeratorLo"), (96, "dividerNumeratorHi"),
                    (144, "dividerDivisor")):
        y = yt + 17
        sh.hw(122, 210, y, bus=True)
        sh.net(126, y, net + "[16]", anchor="start", bus=True, size=2.2)

    sh.note(16, 187.5, "sel = op picks the one operand the operation needs;",
            2.1)
    sh.note(16, 192, "every other data input is a 16-bit constant 0.", 2.1)

    # =====================================================================
    # 9b  the one shared divider                            (hdl 424-425)
    # =====================================================================
    sh.chip(210, 50, 44, 124, "SfDiv27x16", FILL_ARITH)
    sh.note(187, 180, "27-step restoring divider;", 2.1)
    sh.note(187, 184.4, "quotient / remainder feed", 2.1)
    sh.note(187, 188.8, "both divisions.", 2.1)

    # =====================================================================
    # 9c  packaging result (op = 010)                       (hdl 428-436)
    # =====================================================================
    #   dividerQuotient arrives at y = 88, dividerRemainder at y = 60
    # And(recordDataGate, packSizeNonZero) -> packValid
    g1 = sh.gate("AND", 316, 40, 10, 9)
    for i, net in ((0, "recordDataGate"), (1, "packSizeNonZero")):
        sh.hw(286, g1.inp(i)[0], g1.inp(i)[1])
        sh.net(288, g1.inp(i)[1], net, anchor="start", size=2.15)
    # And(recordDataGate, packSizeIsZero) -> packageDivZero
    g2 = sh.gate("AND", 316, 112, 10, 9)
    for i, net in ((0, "recordDataGate"), (1, "packSizeIsZero")):
        sh.hw(286, g2.inp(i)[0], g2.inp(i)[1])
        sh.net(288, g2.inp(i)[1], net, anchor="start", size=2.15)
    sh.wire([(326, 116.5), (332, 116.5), (332, 194)])
    sh.netv(332, 132, "packageDivZero", side="right", size=2.05)

    # ALU(dividerRemainder vs 0) -> dividerRemainderIsZero ; Not -> ...NonZero
    sh.chip(328, 54, 44, 14, "ALU", FILL_ARITH)
    sh.hw(254, 328, 60, bus=True)
    sh.net(256, 60, "dividerRemainder[16]", anchor="start", bus=True, size=2.1)
    zero(sh, 328, 65)
    sh.note(330, 70.4, "zero test", 2.0)
    nt = sh.gate("NOT", 400, 55.5, 10, 9)
    sh.hw(372, nt.inp(0)[0], 60)
    sh.net(374, 60, "dividerRemainderIsZero", anchor="start", size=2.05)

    # Add16(a = dividerQuotient, b[0] = dividerRemainderNonZero) -> packageCountRaw
    sh.chip(328, 84, 44, 14, "Add16", FILL_ARITH)
    sh.hw(254, 328, 88, bus=True)
    sh.net(256, 88, "dividerQuotient[16]", anchor="start", bus=True, size=2.1)
    sh.note(330, 102.5, "b[0] = carry-in, b[1..15] = 0", 2.0)
    sh.wire([(nt.out()[0], 60), (416, 60), (416, 74), (350, 74), (350, 84)])
    sh.netv(416, 64, "dividerRemainderNonZero", side="right", size=2.0)

    # the three packaging muxes, enabled by packValid
    for yt in (118, 146, 174):
        mux16(sh, 386, yt, FILL_CHIP)
        zero(sh, 386, yt + 4)

    # b inputs: packageCountRaw (from Add16), dividerQuotient, dividerRemainder
    sh.wire([(372, 91), (374, 91), (374, 127), (386, 127)])
    sh.netv(374, 104, "packageCountRaw[16]", side="left", size=2.0)
    sh.hw(286, 386, 155, bus=True)
    sh.net(290, 155, "dividerQuotient[16]", anchor="start", bus=True, size=2.1)
    sh.hw(286, 386, 183, bus=True)
    sh.net(290, 183, "dividerRemainder[16]", anchor="start", bus=True, size=2.1)

    # packValid rail: And#1 output down the frame, taps into every sel pin
    sh.wire([(326, 44.5), (380, 44.5), (380, 188)])
    sh.netv(380, 50, "packValid", side="right", size=2.0)
    for yy in (132, 160):
        sh.dot(380, yy)
        sh.hw(380, 386, yy)
    sh.hw(380, 386, 188)

    # the mux outputs leave through the right frame border
    for yy, net in ((127, "packageCount"), (155, "packageQuotient"),
                    (183, "packageRemainder")):
        sh.hw(426, 458, yy, bus=True)
        sh.net(430, yy, net + "[16]", anchor="start", bus=True, size=2.05)

    sh.note(336, 191.5, "op = 010: count = q + (r != 0), gated by packValid",
            2.05)

    # =====================================================================
    # 9d  weighted-average operands                         (hdl 440-441)
    # =====================================================================
    for yt, bnet, onet in ((40, "dividerQuotient", "averageQuotient"),
                           (74, "dividerRemainder", "averageRemainder")):
        mux16(sh, 508, yt, FILL_CHIP)
        zero(sh, 508, yt + 4)
        sh.hw(464, 508, yt + 9, bus=True)
        sh.net(466, yt + 9, bnet + "[16]", anchor="start", bus=True, size=2.2)
        sh.hw(464, 508, yt + 14)
        sh.net(466, yt + 14, "totalQuantityNonZero", anchor="start", size=2.1)
        sh.hw(548, 580, yt + 9, bus=True)
        sh.net(552, yt + 9, onet + "[16]", anchor="start", bus=True, size=2.2)

    sh.note(467, 100, "quotient and remainder of the", 2.1)
    sh.note(467, 104.4, "exact total value, forced to 0", 2.1)
    sh.note(467, 108.8, "when totalQuantity = 0.", 2.1)

    # ------------------------------------------------------------- op table
    for i, txt in enumerate(OPNAME):
        sh.text(468, 136.5 + 5.6 * i, txt.replace("*", " x "), 2.1, "start",
                INK, True)
    sh.note(468, 186, "the same op field selects the", 2.05)
    sh.note(468, 190.4, "divider inputs and the outputs.", 2.05)

    # =====================================================================
    # 10a  output operation muxes + outputEnable gating     (hdl 446-477)
    # =====================================================================
    # outputEnable rail: enters through the top frame border
    sh.vw(146, 202, 322)
    sh.netv(146, 208, "outputEnable", side="right", size=2.05)

    rows = ((212, [None, "selectedValue", "packageCount", "validCount",
                   "totalQuantity", "totalValueLo", "averageQuotient", None],
             "resultMuxed", "result"),
            (256, [None, None, "packageQuotient", None, None, None,
                   "averageQuotient", None], "quotientMuxed", "quotient"),
            (300, [None, None, "packageRemainder", None, None, None,
                   "averageRemainder", None], "remainderMuxed", "remainder"))
    for yt, ins, muxed, onet in rows:
        mux8(sh, 86, yt, ins, FILL_OUT, opnotes=True)
        oy = yt + 17
        # sel = op[3]: bottom edge, then out to the left frame border
        sh.wire([(104, yt + H8), (104, yt + 39), (12, yt + 39)])
        sh.net(20, yt + 39, "op[3]", anchor="start", bus=True, size=2.2)
        # final Mux16(false, muxed, sel = outputEnable) -> top-level output
        mux16(sh, 170, oy - 9, FILL_OUT)
        zero(sh, 170, oy - 5)
        sh.hw(136, 170, oy, bus=True)
        sh.net(149, oy, muxed + "[16]", anchor="start", bus=True, size=2.05)
        sh.hw(146, 170, oy + 5)
        sh.hw(210, 577, oy, bus=True)
        sh.net(218, oy, onet + "[16]", anchor="start", bus=True, size=2.15)
        sh.port(583, oy, onet + "[16]", "out", 6.0, True, size=2.4)

    sh.note(250, 262, "outputEnable = probe AND NOT isReservedOp: every output",
            2.1)
    sh.note(250, 266.4, "is forced to 0 while it is 0.  The grey note on each", 2.1)
    sh.note(250, 270.8, "row names the op that selects that input; 0 marks a", 2.1)
    sh.note(250, 275.2, "16-bit constant 0 input.", 2.1)
    sh.note(250, 300, "result[16] = selectedValue, packageCount, validCount,", 2.1)
    sh.note(250, 304.4, "totalQuantity, totalValueLo or averageQuotient", 2.1)
    sh.note(250, 308.8, "according to op; quotient / remainder only export", 2.1)
    sh.note(250, 313.2, "the two division results.", 2.1)

    # =====================================================================
    # 10b  overflow and divZero status outputs              (hdl 479-493)
    # =====================================================================
    # overflow = And(SfMux8Way1(op), outputEnable)
    sh.hw(12, 54, 359, bus=True)
    sh.net(14, 359, "totalValueHi[16]", anchor="start", bus=True, size=2.1)
    sh.chip(54, 353, 44, 14, "ALU", FILL_ARITH)
    zero(sh, 54, 364)
    sh.note(56, 369.4, "zero test", 2.0)
    nt2 = sh.gate("NOT", 120, 354.5, 10, 9)
    sh.hw(98, nt2.inp(0)[0], 359)
    sh.net(99, 359, "totalValueHiIsZero", anchor="start", size=2.0)
    sh.chip(160, 352, 46, 14, "SfMux8Way1", FILL_OUT)
    sh.hw(nt2.out()[0], 160, 359)
    sh.net(133, 359, "totalValueOverflow", anchor="start", size=2.0)
    sh.wire([(140, 344), (140, 355), (160, 355)])
    sh.netv(140, 347, "selectedValueOverflow", side="right", size=2.0)
    sh.note(162, 369, "a,c,d,e,g,h = 0", 2.0)
    g3 = sh.gate("AND", 230, 356, 10, 10)
    sh.hw(206, 230, 359)
    sh.net(208, 359, "overflowMuxed", anchor="start", size=2.0)
    sh.wire([(230, 363), (224, 363), (224, 344)])
    sh.netv(224, 348, "outputEnable", side="right", size=2.0)
    sh.hw(240, 577, 361)
    sh.net(246, 361, "overflow", anchor="start", size=2.1)
    sh.port(583, 361, "overflow", "out", 6.0, False, size=2.4)

    # divZero = And(SfMux8Way1(op), outputEnable)
    sh.hw(12, 160, 383)
    sh.net(14, 383, "packageDivZero", anchor="start", size=2.0)
    sh.hw(12, 160, 390)
    sh.net(14, 390, "totalQuantityIsZero", anchor="start", size=2.0)
    sh.chip(160, 380, 46, 14, "SfMux8Way1", FILL_OUT)
    sh.note(162, 397, "a,b,d,e,f,h = 0", 2.0)
    g4 = sh.gate("AND", 230, 384, 10, 10)
    sh.hw(206, 230, 387)
    sh.net(208, 387, "divZeroMuxed", anchor="start", size=2.0)
    sh.wire([(230, 391), (224, 391), (224, 400)])
    sh.netv(224, 396, "outputEnable", side="right", size=2.0)
    sh.hw(240, 577, 389)
    sh.net(246, 389, "divZero", anchor="start", size=2.1)
    sh.port(583, 389, "divZero", "out", 6.0, False, size=2.4)

    sh.note(260, 349, "overflow = 1 for op = 001 (selected product > 65535) and", 2.05)
    sh.note(260, 353.5, "op = 101 (exact total value > 65535);  divZero = 1 for", 2.05)
    sh.note(260, 358, "op = 010 (packSize = 0) and op = 110 (total quantity = 0).", 2.05)

    sh.note(260, 368, "SfMux8Way1 selects the status source with sel = op; its unused", 2.05)
    sh.note(260, 372.5, "inputs are 0.  Both pins are then ANDed with outputEnable, so", 2.05)
    sh.note(260, 377, "they are 0 whenever probe = 0 or op = 111.", 2.05)
    sh.note(260, 382, "zero test: zx = nx = ny = 0, zy = f = no = 1 -> zr = (x == 0), "
                      "used by both ALUs on this sheet", 2.05)

    sh.footer()
    return sh

