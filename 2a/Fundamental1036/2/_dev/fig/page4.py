# -*- coding: utf-8 -*-
"""page4.py - sheet 4: record storage, the eight slots of StockFlow.hdl section 4
(lines 174-224).

Every slot is drawn explicitly as an identical column motif:
    Register(in=itemID,     load=loadK, out=idK);
    Register(in=unitCost,   load=loadK, out=costK);
    Register(in=quantity16, load=loadK, out=qtyK);
    Or(loadK, reset -> validLoadK);
    Bit(in=notReset, load=validLoadK, out=validK);
8 slots x (3 Register + 1 Or + 1 Bit) = 40 components.
"""
import schem

# ---- layout constants (mm) ------------------------------------------------
NSLOT = 8
COL0, PITCH = 48.0, 67.0         # left edge of slot 0, slot pitch
CHW, CHH = 32.0, 24.0            # Register box
R1, R2, R3 = 84.0, 124.0, 164.0  # register row tops
TR = (44.0, 52.0, 60.0)          # itemID / unitCost / quantity16 trunks
RISER = 50.0                     # load riser, x0 + RISER
ORX, ORY, ORW, ORH = 0.0, 210.0, 16.0, 12.0
BITX, BITY, BITW, BITH = 0.0, 232.0, 32.0, 16.0
OUTLEN = 14.0                    # output wire length from the register edge
BGAP = 1.9                       # label gap above a thick bus wire


def x0(k):
    return COL0 + PITCH * k


def entry(sh, x, y, d=(1.0, 0.0), bus=False, size=1.9):
    """Small solid arrow head whose tip is at the start of an incoming wire."""
    dx, dy = d
    px, py = -dy, dx
    col = schem.NAVY if bus else schem.SIG
    sh.poly([(x, y),
             (x - dx * size + px * size * 0.42, y - dy * size + py * size * 0.42),
             (x - dx * size - px * size * 0.42, y - dy * size - py * size * 0.42)],
            True, col, col, 0.1)


def build():
    sh = schem.Sheet("Record storage - 8 slots",
                     "§4  id / cost / quantity registers and valid bits per slot",
                     4, 10)
    sh.header("§4  record storage")

    sh.frame(10, 24, 574, 272,
             "§4  eight identical slots - three 16-bit registers + one valid bit  "
             "(StockFlow.hdl 174-224)")

    # ---------------------------------------------------------- input trunks
    sh.note(15, 35,
            "the three 16-bit data buses enter the section at its left edge and are "
            "tapped by every slot (dot = connection)", size=2.15)
    # rightmost tap of itemID / unitCost / quantity16 is in slot 7
    last = (x0(7) - 5.0, x0(7) - 9.0, x0(7) - 13.0)
    trunks = ((TR[0], "itemID[16]", last[0]), (TR[1], "unitCost[16]", last[1]),
              (TR[2], "quantity16[16]", last[2]))
    for y, name, xend in trunks:
        sh.hw(10.0, xend, y, bus=True)
        sh.net(15, y, name, anchor="start", bus=True, gap=BGAP)

    # ------------------------------------------------------------- one slot
    for k in range(NSLOT):
        xk = x0(k)
        sh.note(xk + 2, 70, "slot %d" % k, size=2.0)

        # the three data buses drop from the trunk and run straight into the
        # Register in-pins (deepest drop leftmost -> no crossing inside a slot)
        drops = ((xk - 13.0, TR[2], R3 + CHH / 2.0),
                 (xk - 9.0, TR[1], R2 + CHH / 2.0),
                 (xk - 5.0, TR[0], R1 + CHH / 2.0))
        for xd, ty, ry in drops:
            sh.vw(xd, ty, ry, bus=True)
            sh.hw(xd, xk, ry, bus=True)
            if k < NSLOT - 1:            # last tap is the end of the trunk
                sh.dot(xd, ty)

        # registers + output stubs
        for ry, name in ((R1, "id%d[16]" % k), (R2, "cost%d[16]" % k),
                         (R3, "qty%d[16]" % k)):
            sh.chip(xk, ry, CHW, CHH, "Register", schem.FILL_STORE)
            cy = ry + CHH / 2.0
            sh.arrow(xk + CHW, cy, xk + CHW + OUTLEN, cy, bus=True)
            sh.net(xk + CHW + 1.0, cy, name, anchor="start", bus=True, gap=BGAP)

        # loadK riser on the right of the slot, three taps into the chip tops
        xr = xk + RISER
        entry(sh, xr, 68.0, (0.0, 1.0))
        sh.vw(xr, 68.0, R3 - 6.0)
        sh.netv(xr, 71.5, "load%d" % k, side="left", size=2.25)
        for ry in (R1, R2, R3):
            sh.hw(xk + 20, xr, ry - 6.0)
            sh.vw(xk + 20, ry - 6.0, ry)
            if ry != R3:
                sh.dot(xr, ry - 6.0)

        # Or(loadK, reset -> validLoadK)
        g = sh.gate("OR", xk + ORX, ORY, ORW, ORH, schem.FILL_CTRL)
        entry(sh, xk - 16.0, g.inp(0)[1])
        sh.hw(xk - 16.0, g.inp(0)[0], g.inp(0)[1])
        sh.net(xk - 13.0, g.inp(0)[1], "load%d" % k, anchor="start")
        entry(sh, xk - 16.0, g.inp(1)[1])
        sh.hw(xk - 16.0, g.inp(1)[0], g.inp(1)[1])
        sh.net(xk - 13.0, g.inp(1)[1], "reset", anchor="start")

        # Bit(in=notReset, load=validLoadK -> validK)
        sh.chip(xk + BITX, BITY, BITW, BITH, "Bit", schem.FILL_STORE)
        by = BITY + BITH / 2.0
        sh.vw(g.out()[0], g.out()[1], BITY)
        sh.netv(g.out()[0], 228, "validLoad%d" % k, side="right", size=2.25)
        entry(sh, xk - 16.0, by)
        sh.hw(xk - 16.0, xk + BITX, by)
        sh.net(xk - 13.0, by, "notReset", anchor="start")
        sh.arrow(xk + BITX + BITW, by, xk + BITX + BITW + OUTLEN, by)
        sh.net(xk + BITX + BITW + 1.0, by, "valid%d" % k, anchor="start")

    # ------------------------------------------------------------- notes
    sh.note(20, 264,
            "Registers and Bits are clocked on the chip clock; the clock net is drawn on "
            "sheet 1 and is not repeated in every slot.", size=2.15)
    sh.note(20, 272,
            "load0..load7 are the per-slot write enables from sheet 3 "
            "(And(writeEnable, decK));  notReset comes from sheet 3 (Not(reset));  "
            "reset is a top-level input.", size=2.15)
    sh.note(20, 280,
            "quantity16 is the zero-extended 8-bit quantity from sheet 3 (SfZext8);  "
            "itemID and unitCost are 16-bit top-level inputs.", size=2.15)
    sh.note(20, 288,
            "Each Or forces the valid bit to load 0 on reset, so a reset clears every "
            "slot while the stored data stays untouched.", size=2.15)

    # ------------------------------------------- sources / consumers frame
    sh.frame(10, 304, 574, 92, "§4  where the slot nets come from and where they go")
    sh.note(14, 318,
            "idK         ->  sheet 5 (ALU x input of the ID comparators) and sheet 6 "
            "(Mux8Way16 that drives readID).", size=2.15)
    sh.note(14, 328,
            "costK, qtyK ->  sheet 6 (readCost / readQuantity16 muxes), sheet 7 "
            "(SfMul16x8 per slot) and sheet 9 (quantity accumulator).", size=2.15)
    sh.note(14, 338,
            "validK      ->  sheet 2 (SfMux8Way1 scan), sheet 5 (matchK gates), sheet 6 "
            "(directFound), sheet 7 (product gating), sheet 9 (valid counter).", size=2.15)
    sh.note(14, 348,
            "loadK       ->  the three Registers and the Or of the same slot;  every slot "
            "reads the same itemID / unitCost / quantity16 buses.", size=2.15)
    sh.note(14, 358,
            "quantity16  <-  sheet 3, SfZext8: the 8-bit quantity zero-extended once, "
            "because the built-in Register is 16 bit wide.", size=2.15)
    sh.note(14, 374,
            "A small solid arrow head marks a net that enters the section from another "
            "sheet;  a plain arrow at the end of a wire marks a net that leaves it.",
            size=2.15)

    sh.footer()
    return sh
