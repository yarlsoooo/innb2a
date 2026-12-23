# -*- coding: utf-8 -*-
"""verify.py - cross-check every drawing sheet against StockFlow.hdl.

1. Parse the HDL PARTS block into instances (chip, pins, nets, line number).
2. Map HDL line ranges to sheets.
3. Rebuild each page module with instrumentation that counts every
   sh.chip(...) / sh.gate(...) actually drawn (loops included).
4. Compare per-sheet instance counts with the HDL.
5. Check that every net name of a section appears somewhere as a label.

usage: python verify.py [page2 page3 ...]        (default: all sheets 2..10)
"""
import collections
import importlib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import schem  # noqa: E402
import vg     # noqa: E402

HDL = os.path.join(ROOT, "StockFlow.hdl")

SECTIONS = {
    "page2": [(76, 143)],
    "page3": [(56, 72), (145, 172)],
    "page4": [(174, 224)],
    "page5": [(229, 262)],
    "page6": [(263, 291)],
    "page7": [(296, 320)],
    "page8": [(321, 357)],
    "page9": [(360, 407)],
    "page10": [(409, 493)],
}

GATE_NAMES = {"And", "Or", "Not", "Xor", "Nand", "Nor"}
CONST = re.compile(r"^(true|false|-?\d+)$")


def parse_hdl():
    """-> list of dicts {chip, pins, nets, line}"""
    lines = io.open(HDL, encoding="utf-8").read().splitlines()
    inst = []
    in_parts = False
    start = None
    stmt = ""
    for i, raw in enumerate(lines, start=1):
        line = raw.strip()
        if line.startswith("PARTS:"):
            in_parts = True
            continue
        if not in_parts or not line or line.startswith("//"):
            continue
        if start is None:
            start = i
        stmt += " " + line
        if ";" not in stmt:
            continue
        # one full part statement
        m = re.match(r"^([A-Za-z][A-Za-z0-9]*)\((.*)\)\s*;", stmt.strip())
        text, stmt, lineno = stmt, "", start
        start = None
        if not m:
            continue
        chip = m.group(1)
        body = m.group(2)
        i = lineno
        pins = {}
        for part in body.split(","):
            part = part.strip()
            if not part or "=" not in part:
                continue
            pin, val = part.split("=", 1)
            pins[pin.strip()] = val.strip()
        nets = set()
        for pin, val in pins.items():
            for name in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", val):
                if not CONST.match(name):
                    nets.add(name)
        inst.append({"chip": chip, "pins": pins, "nets": nets, "line": i})
    return inst


def expected_for(ranges):
    inst = parse_hdl()
    sel = [x for x in inst if any(a <= x["line"] <= b for a, b in ranges)]
    counts = collections.Counter(x["chip"] for x in sel)
    nets = set()
    for x in sel:
        nets |= x["nets"]
    return counts, nets, sel


_COUNT = []


_IGNORE = [False]


def instrument():
    """Record every gate/chip drawn on the sheet currently being built."""
    orig_chip = schem.Chip.__init__
    orig_gate = schem.Gate.__init__
    orig_legend = schem.Sheet.legend

    def legend(self, *a, **kw):
        _IGNORE[0] = True
        try:
            return orig_legend(self, *a, **kw)
        finally:
            _IGNORE[0] = False

    def chip_init(self, sheet, x, y, w, h, name, *a, **kw):
        if not _IGNORE[0]:
            _COUNT.append(name)
        return orig_chip(self, sheet, x, y, w, h, name, *a, **kw)

    def gate_init(self, sheet, kind, x, y, *a, **kw):
        k = kind.upper()
        if not _IGNORE[0]:
            _COUNT.append({"AND": "And", "OR": "Or", "NOT": "Not",
                           "XOR": "Xor", "NAND": "Nand", "NOR": "Nor"}.get(k, k))
        return orig_gate(self, sheet, kind, x, y, *a, **kw)

    schem.Chip.__init__ = chip_init
    schem.Gate.__init__ = gate_init
    schem.Sheet.legend = legend


BUNDLE = re.compile(r"^([A-Za-z_]+)(\d+)\s*(?:\u2026|\.\.\.|-)\s*[A-Za-z_]*(\d+)")


def bundle_cover(labels):
    """Expand labels like 'valid0 … valid7' into the set of names they stand for."""
    covered = set()
    for lab in labels:
        m = BUNDLE.match(lab.strip())
        if not m:
            continue
        prefix, lo, hi = m.group(1), int(m.group(2)), int(m.group(3))
        if hi - lo <= 32:
            for k in range(lo, hi + 1):
                covered.add("%s%d" % (prefix, k))
    return covered


def labels_of(sc):
    out = set()
    for op in sc.ops:
        if op[0] == "text":
            s = op[3]
            out.add(s.strip())
            out.add(re.sub(r"\[\d+\]$", "", s.strip()))
    return out


def check(name, verbose=True):
    exp_counts, exp_nets, sel = expected_for(SECTIONS[name])
    del _COUNT[:]
    mod = importlib.import_module(name)
    importlib.reload(mod)
    sh = mod.build()
    got = collections.Counter(_COUNT)
    labels = labels_of(sh.sc)

    bad = []
    for chip, n in sorted(exp_counts.items()):
        g = got.get(chip, 0)
        if g != n:
            bad.append("%s: expected %d, drawn %d" % (chip, n, g))
    for chip, g in sorted(got.items()):
        if chip not in exp_counts:
            bad.append("%s: drawn %d, not in this section" % (chip, g))

    covered = bundle_cover(labels)
    missing = []
    for net in sorted(exp_nets):
        if net in labels or net in covered:
            continue
        # bundle labels like "valid0 鈥?valid7" cover members
        if any(net in lab for lab in labels):
            continue
        missing.append(net)

    if verbose:
        print("== %s  (%d hdl instances)" % (name, len(sel)))
        print("   chips expected:", dict(sorted(exp_counts.items())))
        print("   chips drawn   :", dict(sorted(got.items())))
        for b in bad:
            print("   COUNT MISMATCH:", b)
        if missing:
            print("   net names never labelled (%d): %s"
                  % (len(missing), ", ".join(missing)))
        if not bad and not missing:
            print("   OK")
    return bad, missing


if __name__ == "__main__":
    instrument()
    names = sys.argv[1:] or list(SECTIONS)
    nbad = 0
    for n in names:
        if not os.path.exists(os.path.join(HERE, n + ".py")):
            print("== %s  (not drawn yet)" % n)
            continue
        b, m = check(n)
        nbad += len(b)
    print("\n%d count mismatches across %d sheets" % (nbad, len(names)))
