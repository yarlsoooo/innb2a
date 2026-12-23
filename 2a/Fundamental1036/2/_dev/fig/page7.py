# -*- coding: utf-8 -*-
"""page7.py - sheet 7: per-record value, the eight 16x8 multipliers (§7a).

StockFlow.hdl lines 296-320.  Eight identical columns, one per record slot.
Signal flow is top -> bottom inside every column: the stored costK / qtyK
enter through the top border of the panel, SfMul16x8 forms the exact 24-bit
product (lo + hi 16-bit halves), two Mux16 gates force the product to 0 when
the slot is invalid, and the two gated buses leave through the bottom border
for the accumulator and the selected-product muxes of sheet 8.
"""
import schem


def build():
    sh = schem.Sheet("Per-record value: 16 x 8 multiplier",
                     "\u00a77a  eight exact products, valid-slot gating, "
                     "outputs to sheet 8",
                     7, 10)
    sh.header("\u00a77a  per-record value")

    # =====================================================================
    # frame 1: the eight slot columns
    # =====================================================================
    sh.text(13, 34.5,
            "\u00a77a  per-slot value: SfMul16x8 and valid gating   "
            "(StockFlow.hdl 296-320)",
            3.7, "start", schem.NAVY, False, True)
    sh.frame(10, 40, 574, 160)

    for k in range(8):
        x0 = 12 + 70 * k

        # ---- slot signals enter through the top border of the panel
        sh.vw(x0 + 2, 40, 124)                                  # validK
        sh.netv(x0 + 2, 42.5, "valid%d" % k, side="right", size=2.1)
        sh.vw(x0 + 22, 40, 56, bus=True)                        # costK
        sh.netv(x0 + 22, 42.5, "cost%d[16]" % k, side="right", bus=True, size=2.1)
        sh.vw(x0 + 42, 40, 56, bus=True)                        # qtyK
        sh.netv(x0 + 42, 42.5, "qty%d[8]" % k, side="right", bus=True, size=2.1)

        # ---- SfMul16x8(a=costK, b=qtyK, lo=productLoK, hi=productHiK)
        sh.chip(x0 + 6, 56, 52, 20, "SfMul16x8", schem.FILL_ARITH)

        # product lo drops straight into the lo gating mux
        sh.vw(x0 + 24, 76, 96, bus=True)
        sh.netv(x0 + 24, 81, "productLo%d[16]" % k, side="right", bus=True,
                size=2.0)
        # product hi steps round the lo mux on its own vertical
        sh.wire([(x0 + 54, 76), (x0 + 54, 118), (x0 + 30, 118), (x0 + 30, 130)],
                bus=True)
        sh.net(x0 + 52, 118, "productHi%d[16]" % k, anchor="end", bus=True,
               size=2.0)

        # ---- gating muxes: Mux16(false, productLoK, sel=validK -> validProductLoK)
        sh.chip(x0 + 7, 96, 30, 18, "Mux16", schem.FILL_OUT)
        sh.chip(x0 + 18, 130, 30, 18, "Mux16", schem.FILL_OUT)
        sh.note(x0 + 14, 120, "a = false", size=2.0)
        sh.note(x0 + 20, 156, "a = false", size=2.0)

        # sel = validK, from the rail on the left of the column
        sh.hw(x0 + 2, x0 + 11, 90)
        sh.dot(x0 + 2, 90)
        sh.vw(x0 + 11, 90, 96)
        sh.hw(x0 + 2, x0 + 22, 124)
        sh.vw(x0 + 22, 124, 130)

        # ---- gated products leave through the bottom border
        sh.vw(x0 + 11, 114, 200, bus=True)
        sh.wire([(x0 + 48, 139), (x0 + 66, 139), (x0 + 66, 200)], bus=True)
        sh.netv(x0 + 11, 162, "validProductLo%d[16]" % k, side="right",
                bus=True, size=2.0)
        sh.netv(x0 + 66, 180, "validProductHi%d[16]" % k, side="left",
                bus=True, size=2.0)

    # =====================================================================
    # frame 2: what the 24 bits mean and where they go
    # =====================================================================
    sh.frame(10, 208, 574, 196,
             "\u00a77b  the 24-bit product: width, gating and destination")

    # ---- width diagram: hi 8 bits + lo 16 bits = 24 bits
    sh.rect(140, 240, 80, 26, schem.FILL_ARITH, schem.NAVY, 0.45)
    sh.rect(220, 240, 160, 26, schem.FILL_OUT, schem.NAVY, 0.45)
    sh.text(180, 236, "productHi0[16]", 2.45, "middle", schem.NAVY, False, True)
    sh.text(300, 236, "productLo0[16]", 2.45, "middle", schem.NAVY, False, True)
    sh.text(180, 256, "bits 23..16", 2.5, "middle", schem.INK, True)
    sh.text(300, 256, "bits 15..0", 2.5, "middle", schem.INK, True)
    sh.text(180, 274, "8 bits used", 2.1, "middle", schem.GRAY)
    sh.text(300, 274, "16 bits", 2.1, "middle", schem.GRAY)
    sh.text(132, 252, "costK x qtyK", 2.5, "end", schem.INK)
    sh.text(132, 258, "exact 24 bits", 2.1, "end", schem.GRAY)
    sh.text(388, 252, "= (hi << 16) + lo", 2.5, "start", schem.INK)
    sh.text(388, 258, "a 24-bit unsigned value", 2.1, "start", schem.GRAY)

    # ---- reading notes
    sh.note(16, 300,
            "costK[16] is the unsigned unit cost of slot K; qtyK[8] is its "
            "unsigned quantity, stored zero-extended to 16 bits (SfZext8, sheet 3).",
            size=2.15)
    sh.note(16, 310,
            "SfMul16x8 forms the exact product (24 bits): productLoK[16] holds "
            "bits 15..0, productHiK[16] holds bits 23..16, so only 8 of hi's 16 "
            "bits can be non-zero.",
            size=2.15)
    sh.note(16, 324,
            "Mux16(false, productLoK, sel=validK) and Mux16(false, productHiK, "
            "sel=validK) gate the product: when slot K is invalid (validK=0) both",
            size=2.15)
    sh.note(16, 332,
            "halves are forced to 0, so an invalid slot adds nothing to any "
            "total - the adders on sheet 8 need no extra masking.",
            size=2.15)
    sh.note(16, 348,
            "validProductLoK and validProductHiK leave this sheet for (a) the "
            "eight-stage SfAdd32 total-value accumulator and (b) the two",
            size=2.15)
    sh.note(16, 356,
            "selected-product Mux8Way16 of sheet 8.  The eight columns are "
            "identical apart from the slot index K.",
            size=2.15)
    sh.note(16, 372,
            "a / b / lo / hi are the pin names of the SfMul16x8 part; inside a "
            "sub-chip rectangle only the chip name is written (see the legend on",
            size=2.05)
    sh.note(16, 380,
            "the overview sheet).  A clocked register bank (sheet 4) supplies "
            "costK, qtyK and validK; each column is one complete gating slice.",
            size=2.05)
    sh.note(16, 394,
            "An invalid slot therefore contributes no partial product to the "
            "total stock value - the gating is done once, here, not in the adder tree.",
            size=2.05)

    sh.footer()
    return sh
