# -*- coding: utf-8 -*-
"""lint.py - geometric sanity checks for the StockFlow drawing set.

Loads one or more page modules, replays their op list and reports:

  * text-text collisions          (label sitting on another label)
  * text outside the content area (x 0..594, y 0..420 minus header/footer)
  * wire endpoints that touch nothing (dangling wire ends)

usage:
  python lint.py page1 page2 ...      (module names in _dev/fig)
Exit code 1 if any finding.
"""
import importlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import vg  # noqa: E402

AREA = (5.0, 2.0, 589.0, 418.0)      # x0, y0, x1, y1 usable area
TOL = 0.9


def load(name):
    mod = importlib.import_module(name)
    importlib.reload(mod)
    sh = mod.build()
    return sh.sc


def text_items(sc):
    out = []
    for op in sc.ops:
        if op[0] == "text":
            _, x, y, s, size, anchor, color, mono, bold = op
            w = vg.text_width(s, size, mono, bold)
            out.append({"s": s, "x": x, "y": y, "w": w, "h": size,
                        "box": (x, y - size * 0.80, x + w, y + size * 0.22)})
    return out


def boxes_overlap(a, b, pad=0.15):
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    return (ax0 < bx1 - pad and bx0 < ax1 - pad and
            ay0 < by1 - pad and by0 < ay1 - pad)


def polys(sc):
    """Wire / outline segments: only thin strokes count as wires."""
    segs = []
    rects = []
    for op in sc.ops:
        if op[0] != "poly":
            continue
        _, pts, closed, fill, stroke, lw, dash = op
        if stroke is None:
            continue
        if closed and fill is not None and lw >= 0.34:
            # component outline -> treat as a body rectangle for "touching" tests
            xs = [p[0] for p in pts]
            ys = [p[1] for p in pts]
            rects.append((min(xs), min(ys), max(xs), max(ys)))
        if lw > 1.0:
            continue
        for i in range(len(pts) - 1):
            segs.append((pts[i], pts[i + 1]))
        if closed:
            segs.append((pts[-1], pts[0]))
    return segs, rects


def on_rect(pt, rect, tol=TOL):
    x, y = pt
    x0, y0, x1, y1 = rect
    if x < x0 - tol or x > x1 + tol or y < y0 - tol or y > y1 + tol:
        return False
    return (abs(x - x0) <= tol or abs(x - x1) <= tol or
            abs(y - y0) <= tol or abs(y - y1) <= tol)


def seg_dist(p, a, b):
    px, py = p
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)
    t = max(0.0, min(1.0, t))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def lint(name, verbose=True):
    sc = load(name)
    findings = []
    texts = text_items(sc)
    segs, rects = polys(sc)

    # 1. text / text collisions
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            ti, tj = texts[i], texts[j]
            if boxes_overlap(ti["box"], tj["box"]):
                findings.append("text overlap: %r (%.1f,%.1f) <-> %r (%.1f,%.1f)"
                                % (ti["s"], ti["x"], ti["y"], tj["s"], tj["x"], tj["y"]))

    # 2. text outside the usable area
    ax0, ay0, ax1, ay1 = AREA
    for t in texts:
        x0, y0, x1, y1 = t["box"]
        if x0 < ax0 or x1 > ax1 or y0 < ay0 or y1 > ay1:
            findings.append("text outside area: %r box=(%.1f,%.1f)-(%.1f,%.1f)"
                            % (t["s"], x0, y0, x1, y1))

    # 3. dangling wire ends
    ends = []
    for a, b in segs:
        for p in (a, b):
            ends.append(p)
    uniq = []
    for p in ends:
        if not any(abs(p[0] - q[0]) < 1e-6 and abs(p[1] - q[1]) < 1e-6 for q in uniq):
            uniq.append(p)
    dangling = []
    for p in uniq:
        touch = False
        for r in rects:
            if on_rect(p, r):
                touch = True
                break
        if not touch:
            cnt = 0
            for a, b in segs:
                if seg_dist(p, a, b) < 0.45:
                    cnt += 1
            # a normal end touches its own segment (cnt>=1); a real junction or
            # continuation needs more than one segment within tolerance
            if cnt < 2:
                dangling.append(p)
    # 4. a wire drawn before an opaque filled panel is hidden where it crosses it
    filled = []
    for op in sc.ops:
        if op[0] == "poly" and op[3] is not None and len(op[1]) > 2:
            filled.append((op[1], (min(p[0] for p in op[1]), min(p[1] for p in op[1]),
                                   max(p[0] for p in op[1]), max(p[1] for p in op[1]))))
    wire_items = [op for op in sc.ops
                  if op[0] == "poly" and op[3] is None and op[5] <= 1.0]
    for pts, box in filled:
        x0, y0, x1, y1 = box
        if (x1 - x0) * (y1 - y0) < 60:      # ignore small glyph-like fills
            continue
        for op in wire_items:
            if op not in sc.ops:
                continue
            if sc.ops.index(op) > sc.ops.index(("poly", pts, op[2], op[3], op[4], op[5], op[6])
                                               if False else op):
                pass
        # order-aware: index of the fill op
    fill_index = [i for i, op in enumerate(sc.ops)
                  if op[0] == "poly" and op[3] is not None and len(op[1]) > 2]
    for fi in fill_index:
        op = sc.ops[fi]
        pts = op[1]
        x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
        x1, y1 = max(p[0] for p in pts), max(p[1] for p in pts)
        if (x1 - x0) * (y1 - y0) < 300:
            continue
        for wi in range(fi):
            wop = sc.ops[wi]
            if wop[0] != "poly" or wop[3] is not None or wop[5] > 1.0:
                continue
            for a, b in ((wop[1][i], wop[1][i + 1]) for i in range(len(wop[1]) - 1)):
                mx, my = (a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0
                if x0 + 1.0 < mx < x1 - 1.0 and y0 + 1.0 < my < y1 - 1.0:
                    findings.append("wire segment (%.1f,%.1f)-(%.1f,%.1f) covered by a "
                                    "filled panel drawn later"
                                    % (a[0], a[1], b[0], b[1]))
                    break

    for p in dangling:
        if p[1] < 21.0 or p[1] > 405.0:      # header / footer rules
            continue
        if p[0] > 465.0 and 230.0 < p[1] < 305.0:   # legend symbol samples
            continue
        findings.append("dangling wire end at (%.1f, %.1f)" % p)

    if verbose:
        print("== %s : %d texts, %d segments, %d findings"
              % (name, len(texts), len(segs), len(findings)))
        for f in findings:
            print("   -", f)
    return findings


if __name__ == "__main__":
    names = sys.argv[1:] or ["page1"]
    total = 0
    for n in names:
        total += len(lint(n))
    sys.exit(1 if total else 0)
