# -*- coding: utf-8 -*-
"""checkpdf.py - structural validator for the PDFs produced by vg.write_pdf.

Verifies, without any external tool:
  * header / startxref / trailer
  * every xref offset really points at "<n> 0 obj"
  * every content stream /Length matches its byte length
  * page count and MediaBox per page
  * the content stream tokenises and every operator gets the right number of
    operands (catches malformed "Tf", "rg", "m", ... op sequences)

usage: python checkpdf.py file.pdf
"""
import re
import sys

TOKEN = re.compile(rb"""
    (?P<num>[-+]?\d*\.?\d+)
  | (?P<name>/[^\s/\[\]()<>{}%]+)
  | (?P<str>\((?:[^()\\]|\\.)*\))
  | (?P<hex><[0-9A-Fa-f\s]*>)
  | (?P<op>[A-Za-z'"*]+)
  | (?P<arr>\[|\])
  | (?P<ws>\s+|%[^\r\n]*)
""", re.X)

ARITY = {b"m": 2, b"l": 2, b"c": 6, b"v": 4, b"y": 4, b"h": 0, b"re": 4,
         b"S": 0, b"s": 0, b"f": 0, b"F": 0, b"f*": 0, b"B": 0, b"B*": 0,
         b"n": 0, b"W": 0, b"W*": 0, b"w": 1, b"J": 1, b"j": 1, b"M": 1,
         b"d": 2, b"ri": 1, b"i": 1, b"gs": 1, b"q": 0, b"Q": 0,
         b"BT": 0, b"ET": 0, b"Tc": 1, b"Tw": 1, b"Tz": 1, b"TL": 1,
         b"Tf": 2, b"Tr": 1, b"Ts": 1, b"Td": 2, b"TD": 2, b"Tm": 6,
         b"T*": 0, b"Tj": 1, b"TJ": 1, b"'": 1, b'"': 3,
         b"cm": 6, b"g": 1, b"G": 1, b"rg": 3, b"RG": 3, b"k": 4, b"K": 4,
         b"cs": 1, b"CS": 1, b"sc": -1, b"SC": -1, b"scn": -1, b"SCN": -1,
         b"sh": 1, b"do": 1, b"BI": 0, b"ID": 0, b"EI": 0}


def validate(path):
    data = open(path, "rb").read()
    errs = []
    ok = []
    if not data.startswith(b"%PDF-1."):
        errs.append("bad header")
    sx = data.rfind(b"startxref")
    if sx < 0:
        errs.append("no startxref")
        return errs, ok
    m = re.match(rb"startxref\s+(\d+)\s*%%EOF", data[sx:])
    if not m:
        errs.append("malformed startxref")
        return errs, ok
    xref_pos = int(m.group(1))
    if not data[xref_pos:xref_pos + 4] == b"xref":
        errs.append("startxref does not point at xref")
        return errs, ok
    lines = data[xref_pos:].split(b"\n")
    head = lines[1].strip()
    first, count = map(int, head.split()[:2])
    offsets = []
    for i in range(count):
        row = lines[2 + i].split()
        offsets.append(int(row[0]) if row[0] != b"0000000000" else None)
    objs = {}
    for num, off in enumerate(offsets, start=first):
        if off is None:
            continue
        if not re.match(rb"%d 0 obj" % num, data[off:off + 12]):
            errs.append("object %d: offset %d does not point at its header" % (num, off))
            continue
        objs[num] = off
    if not objs:
        errs.append("no objects")
    # objects referenced but never found
    refs = set(int(r) for r in re.findall(rb"(\d+) 0 R", data[:xref_pos]))
    missing = refs - set(objs)
    if missing:
        errs.append("dangling object references: %s" % sorted(missing))
    # stream lengths
    for m2 in re.finditer(rb"<< /Length (\d+) >>\nstream\n", data):
        ln = int(m2.group(1))
        start = m2.end()
        if data[start + ln:start + ln + 10] != b"\nendstream":
            errs.append("stream at %d: /Length %d wrong" % (m2.start(), ln))
    pages = [m2 for m2 in re.finditer(rb"/Type /Page\b", data)]
    boxes = re.findall(rb"/MediaBox \[0 0 ([\d.]+) ([\d.]+)\]", data)
    ok.append("objects: %d" % len(objs))
    ok.append("pages: %d" % len(pages))
    ok.append("MediaBox(pt): %s" % sorted(set(
        ("%.1f x %.1f" % (float(a), float(b))) for a, b in
        [(x.decode(), y.decode()) for x, y in boxes])))
    # content streams
    total_ops = 0
    for m2 in re.finditer(rb"<< /Length (\d+) >>\nstream\n", data):
        ln = int(m2.group(1))
        body = data[m2.end():m2.end() + ln]
        pos = 0
        stack = []
        depth_q = 0
        in_text = 0
        for tm in TOKEN.finditer(body):
            if tm.group("ws"):
                continue
            if tm.group("op"):
                op = tm.group("op")
                if op in (b"true", b"false", b"null"):
                    stack.append(op)
                    continue
                if op not in ARITY:
                    errs.append("unknown operator %r in stream at %d" % (op, m2.start()))
                    stack = []
                    continue
                n = ARITY[op]
                if n >= 0 and len(stack) < n:
                    errs.append("operator %r at byte %d: wants %d operands, has %d"
                                % (op, tm.start(), n, len(stack)))
                if op == b"q":
                    depth_q += 1
                elif op == b"Q":
                    depth_q -= 1
                elif op == b"BT":
                    in_text += 1
                elif op == b"ET":
                    in_text -= 1
                total_ops += 1
                stack = []
            else:
                stack.append(tm.group(0))
        if depth_q:
            errs.append("stream at %d: unbalanced q/Q (%d)" % (m2.start(), depth_q))
        if in_text:
            errs.append("stream at %d: unbalanced BT/ET (%d)" % (m2.start(), in_text))
        if stack:
            errs.append("stream at %d: trailing operands %r" % (m2.start(), stack[-3:]))
    ok.append("content operators: %d" % total_ops)
    return errs, ok


if __name__ == "__main__":
    for path in sys.argv[1:]:
        errs, ok = validate(path)
        print("== %s" % path)
        for line in ok:
            print("  ok:", line)
        for e in errs[:40]:
            print("  ERR:", e)
        print("  %s" % ("PASS" if not errs else "FAIL (%d)" % len(errs)))
