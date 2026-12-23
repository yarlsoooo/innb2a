# -*- coding: utf-8 -*-
"""demo.py - kit smoke test (not part of the final drawing set)."""
import schem


def build():
    sh = schem.Sheet("Symbol / primitive test", "stockflow arch kit - smoke test", 1, 9)
    sh.header("demo")

    sh.frame(10, 24, 260, 80, "1  gates and chips")
    y = 40
    g = sh.gate("NOT", 20, y, 9, 7, n_in=1)
    sh.net(g.inp(0)[0] - 10, g.inp(0)[1], "notReset", bus=False)
    sh.hw(g.inp(0)[0] - 10, g.inp(0)[0], y + 3.5)
    sh.hw(g.out()[0], g.out()[0] + 14, y + 3.5)
    sh.net(g.out()[0] + 14, y + 3.5, "writeEnable", anchor="start")

    y = 60
    g = sh.gate("AND", 20, y, 10, 7)
    sh.hw(12, g.inp(0)[0], g.inp(0)[1])
    sh.hw(12, g.inp(1)[0], g.inp(1)[1])
    sh.net(12, g.inp(0)[1], "load", anchor="start")
    sh.net(12, g.inp(1)[1], "notReset", anchor="start")
    sh.hw(g.out()[0], g.out()[0] + 16, g.out()[1])
    sh.net(g.out()[0] + 16, g.out()[1], "writeEnable", anchor="start")

    y = 84
    g = sh.gate("OR", 20, y, 12, 7)
    sh.hw(12, g.inp(0)[0], g.inp(0)[1])
    sh.hw(12, g.inp(1)[0], g.inp(1)[1])
    sh.net(12, g.inp(0)[1], "load6", anchor="start")
    sh.net(12, g.inp(1)[1], "reset", anchor="start")
    sh.hw(g.out()[0], g.out()[0] + 18, g.out()[1])
    sh.net(g.out()[0] + 18, g.out()[1], "validLoad6", anchor="start")

    g = sh.gate("XOR", 120, 40, 12, 7)
    sh.gate("NAND", 120, 60, 12, 7)
    sh.gate("NOR", 120, 80, 12, 7)

    sh.chip(160, 36, 42, 12, "SfMul16x8")
    sh.chip(160, 54, 42, 12, "Register")
    sh.chip(160, 72, 42, 12, "SfDiv27x16", schem.FILL_ARITH)
    sh.chip(210, 36, 44, 12, "Bit")
    sh.hw(202, 212, 42, bus=True)

    sh.frame(280, 24, 300, 80, "2  bus / labels / legend")
    blk = sh.chip(292, 40, 60, 14, "SfAdd32", schem.FILL_ARITH)
    sh.hw(268, blk.x, 47, bus=True)
    sh.net(268, 47, "validProductLo0[16]", anchor="start", bus=True, size=2.2)
    sh.dot(275, 47)
    sh.vw(275, 47, 60, bus=True)
    sh.wire([(275, 60), (300, 60)], bus=True)
    sh.netv(275, 56, "productHi0", side="left", bus=True, size=2.2)

    sh.legend(292, 70, 180, 40)

    sh.port(20, 130, "itemID[16]", "in", length=8, bus=True)
    sh.port(560, 130, "result[16]", "out", length=8, bus=True)
    sh.port(20, 150, "load", "in", length=8)
    sh.port(560, 150, "found", "out", length=8)

    sh.note(20, 175, "small gray annotation text 2.15 mm")
    sh.text(20, 185, "bold navy heading text 3.6 mm", 3.6, "start", schem.NAVY, False, True)
    sh.text(20, 195, "net label 2.35 mm", 2.35, "start", schem.INK)
    sh.text(20, 205, "chip name 2.9 mm", 2.9, "start", schem.INK, False, True)
    sh.text(20, 215, "mono 2.6 mm op=101", 2.6, "start", schem.INK, True)

    sh.footer()
    return sh
