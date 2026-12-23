# -*- coding: utf-8 -*-
"""textcheck.py - end-to-end check that every drawn label really is in the PDF.

Rebuilds the page modules, collects the text of every sheet in order, then
extracts the strings from the PDF content streams (decoding WinAnsi octal
escapes) and compares the two lists per page.  This proves the PDF text layer
is complete and correctly encoded, independently of the geometry.

usage: python textcheck.py <pdf> [page1 page2 ...]
"""
import importlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import vg  # noqa: E402

STREAM = re.compile(rb"<< /Length (\d+) >>\nstream\n")


def page_texts(modnames):
    out = []
    for n in modnames:
        mod = importlib.import_module(n)
        importlib.reload(mod)
        sh = mod.build()
        texts = [op[3] for op in sh.sc.ops if op[0] == "text"]
        out.append(texts)
    return out


def decode(s):
    res = []
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            nxt = s[i + 1]
            m = re.match(r"[0-7]{1,3}", s[i + 1:i + 4])
            if m:
                b = int(m.group(0), 8)
                res.append(bytes([b]).decode("cp1252", errors="replace")
                           if b >= 128 else chr(b))
                i += 1 + len(m.group(0))
                continue
            res.append({"n": "\n", "r": "\r", "t": "\t", "b": "\b",
                        "f": "\f", "(": "(", ")": ")", "\\": "\\"}.get(nxt, nxt))
            i += 2
            continue
        res.append(ch)
        i += 1
    return "".join(res)


def pdf_texts(path):
    data = open(path, "rb").read()
    pages = []
    for m in STREAM.finditer(data):
        ln = int(m.group(1))
        body = data[m.end():m.end() + ln].decode("latin-1")
        items = []
        for bt in re.finditer(r"BT(.*?)ET", body, re.S):
            for s in re.finditer(r"\((?:[^()\\]|\\.)*\) Tj", bt.group(1)):
                items.append(decode(s.group(0)[1:s.group(0).rindex(")")]))
        pages.append(items)
    return pages


def main():
    pdf = sys.argv[1]
    names = sys.argv[2:] or ["page%d" % i for i in range(1, 11)]
    want = page_texts(names)
    got = pdf_texts(pdf)
    print("pages: scene=%d pdf=%d" % (len(want), len(got)))
    bad = 0
    for idx, (w, g) in enumerate(zip(want, got), start=1):
        if w == g:
            print("  page %-2d ok (%d strings)" % (idx, len(w)))
            continue
        bad += 1
        print("  page %-2d MISMATCH: scene %d, pdf %d" % (idx, len(w), len(g)))
        for i, (a, b) in enumerate(zip(w, g)):
            if a != b:
                print("      first diff at %d: scene %r  pdf %r" % (i, a, b))
                break
        if len(w) != len(g):
            sw, sg = set(w), set(g)
            for s in list(sw - sg)[:5]:
                print("      missing in pdf:", repr(s))
            for s in list(sg - sw)[:5]:
                print("      extra in pdf  :", repr(s))
    print("RESULT:", "PASS" if not bad and len(want) == len(got) else "FAIL")
    return 0 if not bad and len(want) == len(got) else 1


if __name__ == "__main__":
    sys.exit(main())
