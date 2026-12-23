# -*- coding: utf-8 -*-
"""build.py - assemble the StockFlow architecture drawing set.

Usage (from anywhere):
    <bundled python> _dev/fig/build.py --pdf StockFlow_Architecture.pdf
    <bundled python> _dev/fig/build.py --only page3 --png --dpi 120
    <bundled python> _dev/fig/build.py --only page3 --png --dpi 300 --crop 20,40,200,140

Every page module (page1.py ... page9.py) must expose build() -> schem.Sheet.
"""
import argparse
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import vg          # noqa: E402
import schem       # noqa: E402

OUT = os.path.join(HERE, "out")
MODULES = ["page%d" % i for i in range(1, 11)]


def build_page(name):
    mod = importlib.import_module(name)
    module = importlib.reload(mod)
    return module.build()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="comma separated page module names")
    ap.add_argument("--pdf", default="", help="output pdf path")
    ap.add_argument("--png", action="store_true", help="also write png preview(s)")
    ap.add_argument("--dpi", type=float, default=110.0)
    ap.add_argument("--crop", default="", help="x,y,w,h in mm for the png preview")
    ap.add_argument("--ss", type=int, default=2)
    args = ap.parse_args()

    os.makedirs(OUT, exist_ok=True)
    names = [n.strip() for n in args.only.split(",") if n.strip()] or MODULES
    sheets = [build_page(n) for n in names]

    if args.png or not args.pdf:
        crop = None
        if args.crop:
            crop = tuple(float(v) for v in args.crop.split(","))
        for n, sh in zip(names, sheets):
            sfx = "_crop" if crop else ""
            path = os.path.join(OUT, "%s%s.png" % (n, sfx))
            vg.write_png(sh.sc, path, dpi=args.dpi, ss=args.ss, crop=crop)
            print("png:", path)

    pdf = args.pdf
    if pdf:
        if not os.path.isabs(pdf):
            pdf = os.path.abspath(os.path.join(HERE, "..", "..", pdf))
        vg.write_pdf([sh.sc for sh in sheets], pdf,
                     title="StockFlow (COMP1036 Project 2) architecture",
                     author="COMP1036 coursework",
                     subject="StockFlow chip architecture",
                     titles=["%d  %s" % (i + 1, sh.title) for i, sh in enumerate(sheets)])
        print("pdf:", pdf, os.path.getsize(pdf), "bytes")


if __name__ == "__main__":
    main()
