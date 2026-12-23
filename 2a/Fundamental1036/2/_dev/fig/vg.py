# -*- coding: utf-8 -*-
"""vg.py - a tiny dependency-free vector-graphics core.

A Scene is a list of drawing operations in millimetre coordinates with the
origin at the TOP-LEFT corner and y pointing DOWN (screen convention).
Two backends replay the same op list:

  * write_pdf(scene, path)  -> real vector PDF (Helvetica/Courier base-14)
  * write_png(scene, path)  -> raster preview with Pillow (anti-aliased)

Keeping both backends on the same op list means a PNG preview is a faithful
proof of what the PDF will look like.
"""
import math
import os
import zlib

from PIL import Image, ImageDraw, ImageFont

# ----------------------------------------------------------------- fonts
FONT_SANS = r"C:\Windows\Fonts\arial.ttf"
FONT_SANS_B = r"C:\Windows\Fonts\arialbd.ttf"
FONT_MONO = r"C:\Windows\Fonts\consola.ttf"
FONT_MONO_B = r"C:\Windows\Fonts\consolab.ttf"

_FONT_CACHE = {}
_MEASURE_CACHE = {}

# ----------------------------------------------------------------- palette
BLACK = (0, 0, 0)
INK = (26, 32, 40)
NAVY = (31, 78, 121)
BUS = (31, 78, 121)
SIG = (34, 40, 48)
GRAY = (108, 116, 126)
LGRAY = (170, 180, 192)
PALE = (222, 228, 236)
RED = (168, 40, 40)
GREEN = (24, 104, 56)
ORANGE = (150, 84, 20)
PURPLE = (88, 62, 140)

FILL_CHIP = (233, 240, 248)      # ordinary sub-chip
FILL_STORE = (231, 244, 234)     # storage
FILL_CTRL = (253, 240, 226)      # control logic
FILL_ARITH = (241, 236, 250)     # arithmetic
FILL_OUT = (250, 238, 233)       # output stage
FILL_GATE = (255, 255, 255)
FRAME = (176, 190, 206)
FRAME_FILL = (252, 253, 255)


# ----------------------------------------------------------------- helpers
def bez(p0, p1, p2, p3, n=18):
    """Sample a cubic bezier into a polyline."""
    out = []
    for i in range(n + 1):
        t = i / n
        mt = 1.0 - t
        x = (mt ** 3) * p0[0] + 3 * (mt ** 2) * t * p1[0] + 3 * mt * (t ** 2) * p2[0] + (t ** 3) * p3[0]
        y = (mt ** 3) * p0[1] + 3 * (mt ** 2) * t * p1[1] + 3 * mt * (t ** 2) * p2[1] + (t ** 3) * p3[1]
        out.append((x, y))
    return out


def arc_pts(cx, cy, r, a0, a1, n=28):
    """Sample an arc, angles in degrees, y-down screen space."""
    out = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        out.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return out


def round_rect_pts(x, y, w, h, r):
    r = min(r, w / 2.0, h / 2.0)
    if r <= 0:
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    k = 0.5523 * r
    pts = []
    pts += bez((x + r, y), (x + r - k, y), (x + k, y), (x, y + r), 6)
    pts += bez((x, y + h - r), (x, y + h - r + k), (x + r - k, y + h), (x + r, y + h), 6)
    pts += bez((x + w - r, y + h), (x + w - r + k, y + h), (x + w, y + h - r + k), (x + w, y + h - r), 6)
    pts += bez((x + w, y + r), (x + w, y + r - k), (x + w - r + k, y), (x + w - r, y), 6)
    return pts


def _font(mono, bold, px):
    key = (mono, bold, px)
    f = _FONT_CACHE.get(key)
    if f is None:
        path = FONT_MONO_B if (mono and bold) else FONT_MONO if mono else \
               FONT_SANS_B if bold else FONT_SANS
        f = ImageFont.truetype(path, px)
        _FONT_CACHE[key] = f
    return f


def text_width(s, size, mono=False, bold=False):
    """Width of a string in millimetres for a given font size in millimetres."""
    key = (s, size, mono, bold)
    w = _MEASURE_CACHE.get(key)
    if w is None:
        px = 300
        f = _font(mono, bold, px)
        w = f.getlength(s) * (size / px)
        _MEASURE_CACHE[key] = w
    return w


# ------------------------------------------------------- text sanitising
# The PDF uses the base-14 fonts with WinAnsiEncoding, so only cp1252
# characters survive; everything else is substituted once, in Scene.text, so
# that the PNG preview and the PDF always show the same string.
SUBST = {
    "\u2192": "->", "\u2190": "<-", "\u21d2": "=>", "\u21d0": "<=",
    "\u2264": "<=", "\u2265": ">=", "\u2013": "-", "\u2212": "-",
    "\u2022": "*", "\u00b1": "+/-", "\u00b5": "u",
}


def sanitize(s):
    out = []
    for ch in s:
        if ord(ch) < 127:
            out.append(ch)
            continue
        try:
            ch.encode("cp1252")
            out.append(ch)
        except UnicodeEncodeError:
            out.append(SUBST.get(ch, "?"))
    return "".join(out)


# ----------------------------------------------------------------- scene
class Scene:
    def __init__(self, w, h):
        self.w = float(w)
        self.h = float(h)
        self.ops = []

    # ---- primitives -----------------------------------------------------
    def poly(self, pts, closed=False, fill=None, stroke=INK, lw=0.33, dash=None):
        if len(pts) < 2:
            return
        self.ops.append(("poly", [(float(p[0]), float(p[1])) for p in pts],
                         closed, fill, stroke, lw, dash))

    def rect(self, x, y, w, h, fill=None, stroke=INK, lw=0.4, r=0.0, dash=None):
        self.poly(round_rect_pts(x, y, w, h, r), True, fill, stroke, lw, dash)

    def circle(self, cx, cy, r, fill=None, stroke=INK, lw=0.33):
        self.poly(arc_pts(cx, cy, r, 0, 360, 36), True, fill, stroke, lw)

    def text(self, x, y, s, size=2.4, anchor="start", color=INK,
             mono=False, bold=False):
        if not s:
            return
        s = sanitize(str(s))
        if anchor == "middle":
            x = x - text_width(s, size, mono, bold) / 2.0
        elif anchor == "end":
            x = x - text_width(s, size, mono, bold)
        self.ops.append(("text", float(x), float(y), s, float(size),
                         "start", color, mono, bold))

    # ---- convenience ----------------------------------------------------
    def line(self, x1, y1, x2, y2, w=0.33, color=INK, dash=None):
        self.poly([(x1, y1), (x2, y2)], False, None, color, w, dash)


# ----------------------------------------------------------------- PDF out
_MM2PT = 72.0 / 25.4


def _c(color):
    return "%.3f %.3f %.3f" % (color[0] / 255.0, color[1] / 255.0, color[2] / 255.0)


def _esc(s):
    out = []
    for ch in s:
        o = ord(ch)
        if ch in "()\\":
            out.append("\\" + ch)
        elif 32 <= o <= 126:
            out.append(ch)
        elif o < 32:
            out.append(" ")
        else:
            # WinAnsiEncoding: write the cp1252 byte as an octal escape
            out.append("\\%03o" % ch.encode("cp1252")[0])
    return "".join(out)


_FONT_IDS = {(False, False): ("F1", "Helvetica"),
             (False, True): ("F2", "Helvetica-Bold"),
             (True, False): ("F3", "Courier"),
             (True, True): ("F4", "Courier-Bold")}


def _path(pts, closed):
    out = ["%.3f %.3f m" % (pts[0][0] * _MM2PT, pts[0][1] * _MM2PT)]
    for p in pts[1:]:
        out.append("%.3f %.3f l" % (p[0] * _MM2PT, p[1] * _MM2PT))
    if closed:
        out.append("h")
    return "\n".join(out)


def _page_stream(scene):
    """Content stream; PDF space is y-up, so flip y."""
    H = scene.h
    inv = lambda y: (H - y) * _MM2PT
    out = ["1 J", "1 j"]
    for op in scene.ops:
        if op[0] == "poly":
            _, pts, closed, fill, stroke, lw, dash = op
            pts = [(x, inv(y)) for x, y in pts]
            if dash:
                out.append("[%.2f %.2f] 0 d" % (dash[0] * _MM2PT, dash[1] * _MM2PT))
            painter = None
            if fill is not None and stroke is not None:
                painter = "B"
            elif fill is not None:
                painter = "f"
            else:
                painter = "S"
            if fill is not None:
                out.append(_c(fill) + " rg")
            if stroke is not None and painter != "f":
                out.append(_c(stroke) + " RG")
                out.append("%.3f w" % (lw * _MM2PT))
            out.append(_path(pts, closed))
            out.append(painter)
            if dash:
                out.append("[] 0 d")
        elif op[0] == "text":
            _, x, y, s, size, anchor, color, mono, bold = op
            fid = _FONT_IDS[(mono, bold)][0]
            out.append("BT")
            out.append("/%s %.3f Tf" % (fid, size * _MM2PT))
            out.append(_c(color) + " rg")
            out.append("1 0 0 1 %.3f %.3f Tm" % (x * _MM2PT, inv(y)))
            out.append("(%s) Tj" % _esc(s))
            out.append("ET")
    return "\n".join(out)


def write_pdf(scenes, path, title="", author="", subject="", titles=None):
    """scenes: list of Scene -> multi-page PDF (one page per scene)."""
    objs = []           # list of object bodies (bytes payload between obj/endobj)
    # object numbering: 1 catalog, 2 pages, then per page (page, content), then fonts, then info
    n_pages = len(scenes)
    page_ids = []
    content_ids = []
    base = 3
    for i in range(n_pages):
        page_ids.append(base + 2 * i)
        content_ids.append(base + 2 * i + 1)
    font_base = base + 2 * n_pages
    font_ids = {k: font_base + i for i, k in enumerate(_FONT_IDS)}

    def set_obj(num, body):
        while len(objs) < num:
            objs.append(None)
        objs[num - 1] = body

    kids = " ".join("%d 0 R" % pid for pid in page_ids)
    outline_id = font_base + len(_FONT_IDS)
    item_ids = [outline_id + 1 + i for i in range(n_pages)] if titles else []
    catalog = "<< /Type /Catalog /Pages 2 0 R"
    if titles:
        catalog += " /Outlines %d 0 R /PageMode /UseOutlines" % outline_id
    set_obj(1, (catalog + " >>").encode("latin-1"))
    set_obj(2, ("<< /Type /Pages /Kids [%s] /Count %d >>" % (kids, n_pages)).encode("latin-1"))

    for i, sc in enumerate(scenes):
        stream = _page_stream(sc).encode("latin-1")
        wpt = sc.w * _MM2PT
        hpt = sc.h * _MM2PT
        fonts = " ".join("/%s %d 0 R" % (fid, font_ids[(mono, bold)])
                         for (mono, bold), (fid, _bf) in _FONT_IDS.items())
        page = ("<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.2f %.2f] "
                "/Resources << /Font << %s >> /ProcSet [/PDF /Text] >> "
                "/Contents %d 0 R >>" % (wpt, hpt, fonts, content_ids[i]))
        set_obj(page_ids[i], page.encode("latin-1"))
        body = b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream"
        set_obj(content_ids[i], body)

    for (mono, bold), (fid, bf) in _FONT_IDS.items():
        set_obj(font_ids[(mono, bold)],
                ("<< /Type /Font /Subtype /Type1 /BaseFont /%s /Encoding /WinAnsiEncoding >>" % bf).encode("latin-1"))

    if titles:
        set_obj(outline_id, ("<< /Type /Outlines /First %d 0 R /Last %d 0 R /Count %d >>"
                             % (item_ids[0], item_ids[-1], n_pages)).encode("latin-1"))
        for i, item_title in enumerate(titles):
            link = [
                ("Title", "(%s)" % _esc(item_title)),
                ("Parent", "%d 0 R" % outline_id),
                ("Dest", "[%d 0 R /XYZ 0 %.2f 0]" % (page_ids[i], scenes[i].h * _MM2PT)),
            ]
            if i:
                link.append(("Prev", "%d 0 R" % item_ids[i - 1]))
            if i + 1 < n_pages:
                link.append(("Next", "%d 0 R" % item_ids[i + 1]))
            body = "<< " + " ".join("/%s %s" % (k, v) for k, v in link) + " >>"
            set_obj(item_ids[i], body.encode("latin-1"))

    info = ("<< /Title (%s) /Author (%s) /Subject (%s) /Producer (dsh-fig) >>"
            % (_esc(title), _esc(author), _esc(subject))).encode("latin-1")
    info_id = font_base + len(font_ids) + len(item_ids)
    set_obj(info_id, info)

    buf = bytearray()
    buf += b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"
    offsets = []
    for num, body in enumerate(objs, start=1):
        if body is None:
            body = b"null"
        offsets.append(len(buf))
        buf += ("%d 0 obj\n" % num).encode("latin-1")
        buf += body
        buf += b"\nendobj\n"
    xref_pos = len(buf)
    count = len(objs) + 1
    buf += ("xref\n0 %d\n" % count).encode("latin-1")
    buf += b"0000000000 65535 f \n"
    for off in offsets:
        buf += ("%010d 00000 n \n" % off).encode("latin-1")
    buf += ("trailer\n<< /Size %d /Root 1 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n"
            % (count, info_id, xref_pos)).encode("latin-1")
    with open(path, "wb") as fh:
        fh.write(buf)
    return path


# ----------------------------------------------------------------- PNG out
def write_png(scene, path, dpi=110, ss=2, crop=None):
    """Raster preview. crop = (x, y, w, h) in mm."""
    if crop:
        cx, cy, cw, ch = crop
    else:
        cx, cy, cw, ch = 0.0, 0.0, scene.w, scene.h
    scale = dpi / 25.4 * ss
    W = max(2, int(round(cw * scale)))
    H = max(2, int(round(ch * scale)))
    img = Image.new("RGB", (W, H), (255, 255, 255))
    dr = ImageDraw.Draw(img)

    def X(x):
        return (x - cx) * scale

    def Y(y):
        return (y - cy) * scale

    for op in scene.ops:
        if op[0] == "poly":
            _, pts, closed, fill, stroke, lw, dash = op
            sp = [(X(x), Y(y)) for x, y in pts]
            if fill is not None:
                dr.polygon(sp, fill=fill)
            if stroke is not None:
                wpx = max(1, int(round(lw * scale)))
                if dash:
                    ondash, offdash = dash[0] * scale, dash[1] * scale
                    for i in range(len(sp) - 1):
                        if closed and i == len(sp) - 2:
                            pass
                        _dash_line(dr, sp[i], sp[i + 1], ondash, offdash, stroke, wpx)
                    if closed:
                        _dash_line(dr, sp[-1], sp[0], ondash, offdash, stroke, wpx)
                else:
                    seqp = sp + [sp[0]] if closed else sp
                    dr.line(seqp, fill=stroke, width=wpx, joint="curve")
        elif op[0] == "text":
            _, x, y, s, size, anchor, color, mono, bold = op
            px = max(4, int(round(size * scale)))
            fnt = _font(mono, bold, px)
            anc = {"start": "ls", "middle": "ms", "end": "rs"}[anchor]
            dr.text((X(x), Y(y)), s, font=fnt, fill=color, anchor=anc)
    if ss > 1:
        img = img.resize((max(2, W // ss), max(2, H // ss)), Image.LANCZOS)
    img.save(path)
    return path


def _dash_line(dr, p0, p1, on, off, color, wpx):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    length = math.hypot(dx, dy)
    if length < 1e-9:
        return
    ux, uy = dx / length, dy / length
    t = 0.0
    while t < length:
        t2 = min(length, t + on)
        dr.line([(p0[0] + ux * t, p0[1] + uy * t), (p0[0] + ux * t2, p0[1] + uy * t2)],
                fill=color, width=wpx)
        t = t2 + off
