# -*- coding: utf-8 -*-
"""schem.py - schematic drawing kit on top of vg.Scene (millimetres, y down).

Sheets are A2 landscape (594 x 420 mm) by default.  All coordinates are mm.
Content area: x in [8, 586], y in [22, 408].

Conventions used by every sheet of the StockFlow drawing set:
  * a sub-chip is a rounded rectangle carrying the chip name only
    (never its inner pin names a/b/out);
  * primitive gates (AND / OR / NOT / XOR) are drawn with real gate symbols;
  * every wire carries the HDL variable name of its net;
  * data buses are thick navy lines, 1-bit signals are thin dark lines;
  * a junction is a filled dot.
"""
import vg
from vg import (Scene, INK, NAVY, BUS as BUS_COL, SIG, GRAY, LGRAY, PALE,
                RED, GREEN, ORANGE, PURPLE, FILL_CHIP, FILL_STORE, FILL_CTRL,
                FILL_ARITH, FILL_OUT, FRAME, FRAME_FILL, text_width, bez, arc_pts)

LW = 0.3          # 1-bit signal width
LW_BUS = 0.85     # data bus width
LW_BOX = 0.45     # chip outline
LW_GATE = 0.45

W, H = 594.0, 420.0
ML, MR = 8.0, 586.0
TOP, BOT = 22.0, 406.0


# --------------------------------------------------------------------- gate
class Gate:
    """A primitive logic gate drawn with its standard symbol."""

    def __init__(self, sheet, kind, x, y, w=10.0, h=9.0, fill=vg.FILL_CHIP,
                 lw=LW_GATE, n_in=2, bubble=False):
        self.s = sheet
        self.kind = kind.upper()
        self.x, self.y, self.w, self.h = float(x), float(y), float(w), float(h)
        self.n_in = n_in
        self.bubble = bubble or kind.upper() in ("NAND", "NOR", "XNOR")
        self.rb = 0.8 if bubble else 0.0
        self._draw(fill, lw)

    # ---- geometry -------------------------------------------------------
    def _draw(self, fill, lw):
        x, y, w, h = self.x, self.y, self.w, self.h
        sc = self.s
        k = self.kind
        if k == "NOT":
            pts = [(x, y), (x, y + h), (x + w, y + h / 2.0)]
            sc.poly(pts, True, fill, INK, lw)
            sc.circle(x + w + 0.8, y + h / 2.0, 0.8, (255, 255, 255), INK, lw)
            return
        if k in ("AND", "NAND"):
            arc = arc_pts(x + w - h / 2.0, y + h / 2.0, h / 2.0, -90, 90, 26)
            pts = [(x, y), (x + w - h / 2.0, y)] + arc[1:] + [(x, y + h)]
            sc.poly(pts, True, fill, INK, lw)
        elif k in ("OR", "NOR", "XOR", "XNOR"):
            left = bez((x, y + h), (x + 0.22 * w, y + 0.66 * h),
                       (x + 0.22 * w, y + 0.34 * h), (x, y), 16)
            top = bez((x, y), (x + 0.34 * w, y), (x + 0.72 * w, y + 0.12 * h),
                      (x + w, y + h / 2.0), 16)
            bottom = bez((x + w, y + h / 2.0), (x + 0.72 * w, y + 0.88 * h),
                         (x + 0.34 * w, y + h), (x, y + h), 16)
            sc.poly(left + top[1:] + bottom[1:], True, fill, INK, lw)
            if k in ("XOR", "XNOR"):
                a = bez((x - 1.7, y), (x - 1.7 + 0.22 * w, y + 0.66 * h),
                        (x - 1.7 + 0.22 * w, y + 0.34 * h), (x - 1.7, y + h), 16)
                sc.poly(a, False, None, INK, lw)
        if self.bubble:
            cx = x + w + 0.8
            sc.circle(cx, y + h / 2.0, 0.8, (255, 255, 255), INK, lw)

    # ---- pins -----------------------------------------------------------
    def inp(self, i=0):
        """Input anchor (on the left edge)."""
        x, y, h = self.x, self.y, self.h
        if self.n_in == 1:
            return (x, y + h / 2.0)
        return (x, y + h * (0.30 if i == 0 else 0.70))

    def out(self):
        x, y, w, h = self.x, self.y, self.w, self.h
        if self.kind == "NOT":
            return (x + w + 1.6, y + h / 2.0)
        if self.bubble:
            return (x + w + 1.6, y + h / 2.0)
        return (x + w, y + h / 2.0)

    @property
    def cx(self):
        return self.x + self.w / 2.0

    @property
    def cy(self):
        return self.y + self.h / 2.0


# --------------------------------------------------------------------- chip
class Chip:
    """A sub-chip: rounded rectangle with the chip name inside."""

    def __init__(self, sheet, x, y, w, h, name, fill=FILL_CHIP, r=1.5,
                 lw=LW_BOX, sub=None, name_size=None, color=INK):
        self.s = sheet
        self.x, self.y, self.w, self.h = float(x), float(y), float(w), float(h)
        self.name = name
        sc = sheet
        sc.rect(x, y, w, h, fill, NAVY, lw, r=r)
        size = name_size if name_size else 2.9
        while text_width(name, size, False, True) > w - 2.4 and size > 1.7:
            size -= 0.1
        if sub:
            sc.text(x + w / 2.0, y + h / 2.0 - 0.2, name, size, "middle", color, False, True)
            sc.text(x + w / 2.0, y + h / 2.0 + 2.5, sub, size * 0.74, "middle", GRAY)
        else:
            sc.text(x + w / 2.0, y + h / 2.0 + size * 0.35, name, size, "middle", color, False, True)

    # pins: off measured from the top (L/R) or the left (T/B), in mm
    def l(self, off):
        return (self.x, self.y + off)

    def r(self, off):
        return (self.x + self.w, self.y + off)

    def t(self, off):
        return (self.x + off, self.y)

    def b(self, off):
        return (self.x + off, self.y + self.h)

    @property
    def cx(self):
        return self.x + self.w / 2.0

    @property
    def cy(self):
        return self.y + self.h / 2.0


# -------------------------------------------------------------------- sheet
class Sheet:
    def __init__(self, title="", subtitle="", no=1, total=9, w=W, h=H):
        self.sc = Scene(w, h)
        self.w, self.h = w, h
        self.title, self.subtitle, self.no, self.total = title, subtitle, no, total

    # ---------------------------------------------------------- primitives
    def poly(self, pts, closed=False, fill=None, stroke=INK, lw=LW, dash=None):
        self.sc.poly(pts, closed, fill, stroke, lw, dash)

    def rect(self, x, y, w, h, fill=None, stroke=INK, lw=LW_BOX, r=0.0, dash=None):
        self.sc.rect(x, y, w, h, fill, stroke, lw, r, dash)

    def circle(self, cx, cy, r, fill=None, stroke=INK, lw=LW):
        self.sc.circle(cx, cy, r, fill, stroke, lw)

    def text(self, x, y, s, size=2.4, anchor="start", color=INK, mono=False, bold=False):
        self.sc.text(x, y, s, size, anchor, color, mono, bold)

    def line(self, x1, y1, x2, y2, w=LW, color=INK, dash=None):
        self.sc.poly([(x1, y1), (x2, y2)], False, None, color, w, dash)

    # --------------------------------------------------------------- wires
    def wire(self, pts, bus=False, color=None, dash=None, w=None):
        col = color if color is not None else (BUS_COL if bus else SIG)
        ww = w if w is not None else (LW_BUS if bus else LW)
        self.sc.poly(list(pts), False, None, col, ww, dash)

    def hw(self, x1, x2, y, bus=False, color=None, dash=None):
        self.wire([(x1, y), (x2, y)], bus, color, dash)

    def vw(self, x, y1, y2, bus=False, color=None, dash=None):
        self.wire([(x, y1), (x, y2)], bus, color, dash)

    def dot(self, x, y, r=0.62, color=None):
        self.circle(x, y, r, color or INK, None)

    def arrow(self, x1, y1, x2, y2, bus=False, color=None, size=2.0):
        col = color if color is not None else (BUS_COL if bus else SIG)
        self.wire([(x1, y1), (x2, y2)], bus, col)
        self._head(x2, y2, x2 - x1, y2 - y1, col, size)

    def arrow_path(self, pts, bus=False, color=None):
        """Orthogonal wire polyline with a filled arrow head at the end."""
        col = color if color is not None else (BUS_COL if bus else SIG)
        self.wire(pts, bus, col)
        p0, p1 = pts[-2], pts[-1]
        self._head(p1[0], p1[1], p1[0] - p0[0], p1[1] - p0[1], col, 2.0)

    def _head(self, x, y, dx, dy, col, size=2.0):
        import math
        n = math.hypot(dx, dy) or 1.0
        ux, uy = dx / n, dy / n
        px, py = -uy, ux
        b = (x - ux * size, y - uy * size)
        self.poly([(x, y), (b[0] + px * size * 0.42, b[1] + py * size * 0.42),
                   (b[0] - px * size * 0.42, b[1] - py * size * 0.42)],
                  True, col, col, 0.1)

    # --------------------------------------------------------- net labels
    def net(self, x, y, s, anchor="middle", bus=False, size=2.25, gap=0.62,
            color=None, bg=False, bold=None):
        """Net name written immediately above a horizontal wire at (x, y)."""
        col = color or (NAVY if bus else INK)
        if bold is None:
            bold = bus
        yb = y - gap
        if bg:
            wtxt = text_width(s, size, False, bold)
            x0 = x - (0.0 if anchor == "start" else wtxt / 2.0 if anchor == "middle" else wtxt)
            self.rect(x0 - 0.35, yb - size * 0.78, wtxt + 0.7, size * 1.0,
                      (255, 255, 255), None, 0.0)
        self.text(x, yb, s, size, anchor, col, False, bold)

    def netv(self, x, y, s, side="left", size=2.35, bus=False, gap=0.9):
        """Net name written beside a vertical wire at (x, y) (text horizontal)."""
        col = NAVY if bus else INK
        if side == "left":
            self.text(x - gap, y + size * 0.35, s, size, "end", col, False, bus)
        else:
            self.text(x + gap, y + size * 0.35, s, size, "start", col, False, bus)

    def bus_tick(self, x, y, half=1.5):
        self.line(x - half, y + half, x + half, y - half, 0.5, NAVY)

    # ---------------------------------------------------------- components
    def gate(self, kind, x, y, w=10.0, h=9.0, fill=vg.FILL_CHIP, lw=LW_GATE,
             n_in=2, bubble=False):
        return Gate(self, kind, x, y, w, h, fill, lw, n_in, bubble)

    def chip(self, x, y, w, h, name, fill=FILL_CHIP, r=1.5, lw=LW_BOX, sub=None,
             name_size=None):
        return Chip(self, x, y, w, h, name, fill, r, lw, sub, name_size)

    # ------------------------------------------------------------- frames
    def frame(self, x, y, w, h, title="", fill=FRAME_FILL, color=FRAME, size=3.7):
        self.rect(x, y, w, h, fill, color, 0.45, r=2.2)
        if title:
            self.text(x + 3.0, y + size + 1.0, title, size, "start", NAVY, False, True)

    def note(self, x, y, s, size=2.15, color=GRAY, anchor="start"):
        self.text(x, y, s, size, anchor, color)

    # -------------------------------------------------------------- ports
    def port(self, x, y, name, kind="in", length=7.0, bus=False, size=2.7):
        """Top-level port: stub + arrow + bold name above the stub.
        kind 'in'  : stub starts at x, arrow points to x+length
        kind 'out' : stub starts at x-length, arrow points to x
        Returns the wire-side anchor point."""
        if kind == "in":
            x0, x1 = x, x + length
        else:
            x0, x1 = x - length, x
        self.wire([(x0, y), (x1, y)], bus)
        self._head(x1, y, x1 - x0, 0, BUS_COL if bus else SIG, 1.9)
        if kind == "in":
            self.text(x0 + 1.2, y - 1.15, name, size, "start", NAVY, False, True)
        else:
            self.text(x1 - 1.2, y - 1.15, name, size, "end", NAVY, False, True)
        return (x1, y) if kind == "in" else (x0, y)

    # -------------------------------------------------------------- chrome
    def header(self, tag=""):
        self.text(ML, 11.0, self.title, 6.0, "start", NAVY, False, True)
        if self.subtitle:
            self.text(ML, 16.2, self.subtitle, 2.8, "start", GRAY)
        if tag:
            self.text(MR, 11.0, tag, 3.0, "end", GRAY)
        self.text(MR, 16.2, "StockFlow · COMP1036 Project 2", 2.6, "end", GRAY)
        self.line(ML, 18.8, MR, 18.8, 0.4, LGRAY)

    def footer(self, left=""):
        self.line(ML, self.h - 8.0, MR, self.h - 8.0, 0.3, LGRAY)
        self.text(ML, self.h - 4.6, left or "StockFlow architecture - variable names follow StockFlow.hdl",
                  2.3, "start", GRAY)
        self.text(MR, self.h - 4.6, "sheet %d / %d" % (self.no, self.total), 2.3, "end", GRAY)

    def legend(self, x, y, w=182.0, h=37.0):
        """Symbol legend panel."""
        self.rect(x, y, w, h, (250, 252, 255), FRAME, 0.4, r=1.6)
        self.text(x + 2.5, y + 4.0, "symbols", 2.6, "start", NAVY, False, True)
        gy = y + 10.6
        g = self.gate("NOT", x + 4.0, gy - 3.4, 7.0, 6.0, (255, 255, 255), 0.4, 1)
        self.text(x + 15.5, gy + 0.4, "NOT", 2.3, "start", INK)
        g = self.gate("AND", x + 26.0, gy - 3.4, 7.6, 6.0, (255, 255, 255), 0.4)
        self.text(x + 36.5, gy + 0.4, "AND", 2.3, "start", INK)
        g = self.gate("OR", x + 50.0, gy - 3.4, 7.6, 6.0, (255, 255, 255), 0.4)
        self.text(x + 60.5, gy + 0.4, "OR", 2.3, "start", INK)
        g = self.gate("XOR", x + 73.0, gy - 3.4, 7.6, 6.0, (255, 255, 255), 0.4)
        self.text(x + 83.5, gy + 0.4, "XOR", 2.3, "start", INK)
        self.chip(x + 98.0, gy - 3.6, 26.0, 7.2, "sub-chip", FILL_CHIP, 1.0, 0.4,
                  name_size=2.5)
        self.text(x + 128.0, gy + 0.4, "sub-chip (HDL part)", 2.3, "start", INK)
        # second row
        gy2 = y + 20.0
        self.hw(x + 3.0, x + 17.0, gy2 - 0.6, True)
        self.text(x + 19.0, gy2 + 0.2, "16 / 8-bit data bus", 2.3, "start", INK)
        self.hw(x + 3.0, x + 17.0, gy2 + 4.4)
        self.dot(x + 10.0, gy2 + 4.4)
        self.text(x + 19.0, gy2 + 5.2, "1-bit signal (dot = junction)", 2.3, "start", INK)
        self.hw(x + 73.0, x + 83.0, gy2 - 0.6)
        self.text(x + 85.5, gy2 + 0.2, "net name", 2.3, "start", INK)
        self.text(x + 73.0, gy2 - 1.6, "net", 2.2, "start", INK, False, False)
        self.hw(x + 73.0, x + 83.0, gy2 + 4.4, True)
        self.text(x + 73.0, gy2 + 3.2, "busName[16]", 2.2, "start", NAVY, False, True)
