# -*- coding: utf-8 -*-
"""把三讲译文与授课框架渲染为 Word 文档。"""

import json
import os
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import (WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT,
                            WD_TAB_LEADER)
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import deck1
import deck2
import deck3
import framework as fw

BODY_EA = "宋体"
HEAD_EA = "微软雅黑"
MONO = "Consolas"
ASCII = "Calibri"

INK = RGBColor(0x1F, 0x23, 0x28)
MUTED = RGBColor(0x6B, 0x72, 0x80)
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
ACCENT_LIGHT = "1F4E79"
CODE_BG = "F5F6F8"
CODE_BG_RUN = "EDF0F4"
NOTE_BG = "F3F6FA"
HEAD_BG = "E4EBF3"
ALT_BG = "F8FAFC"

CONTENT_W = 16.4  # cm


# ---------------------------------------------------------------- 基础工具

def set_font(run, ea=BODY_EA, ascii_f=ASCII, size=None, bold=None,
             color=None, italic=None):
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if italic is not None:
        run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    run.font.name = ascii_f
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), ascii_f)
    rfonts.set(qn("w:hAnsi"), ascii_f)
    rfonts.set(qn("w:eastAsia"), ea)
    rfonts.set(qn("w:cs"), ascii_f)


def shade(el_pr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    el_pr.append(shd)


def p_border(par, sides=("left",), color="1F4E79", size=18, space=8):
    ppr = par._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    for side in sides:
        e = OxmlElement("w:%s" % side)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(size))
        e.set(qn("w:space"), str(space))
        e.set(qn("w:color"), color)
        bdr.append(e)
    ppr.append(bdr)


def p_shade(par, fill):
    shade(par._p.get_or_add_pPr(), fill)


def keep_with_next(par):
    par.paragraph_format.keep_with_next = True


def set_cell_bg(cell, fill):
    shade(cell._tc.get_or_add_tcPr(), fill)


def cell_margins(table, top=60, bottom=60, left=90, right=90):
    tblpr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        e = OxmlElement("w:%s" % side)
        e.set(qn("w:w"), str(val))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblpr.append(mar)


def no_split(row):
    trpr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit")
    trpr.append(e)


def table_borders(table, color="C9D3DF", size=6):
    tblpr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:%s" % side)
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(size))
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), color)
        borders.append(e)
    tblpr.append(borders)


TBLPR_ORDER = [
    "tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize",
    "tblStyleColBandSize", "tblW", "jc", "tblCellSpacing", "tblInd",
    "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook",
    "tblCaption", "tblDescription",
]


def normalize_tblpr(table):
    """去重并按 OOXML 规定顺序排列 tblPr 子元素，否则列宽会被忽略。"""
    tblpr = table._tbl.tblPr
    seen = {}
    for child in list(tblpr):
        tag = child.tag.split("}")[-1]
        if tag in seen:
            tblpr.remove(seen[tag])
        seen[tag] = child
    children = sorted(
        list(tblpr),
        key=lambda e: TBLPR_ORDER.index(e.tag.split("}")[-1])
        if e.tag.split("}")[-1] in TBLPR_ORDER else 99,
    )
    for child in list(tblpr):
        tblpr.remove(child)
    for child in children:
        tblpr.append(child)


def fixed_layout(table, cm_w):
    """强制固定列宽：tblW、tblGrid、每个 tcW 三处同时写入。"""
    tbl = table._tbl
    tblpr = tbl.tblPr
    table.autofit = False

    total = OxmlElement("w:tblW")
    total.set(qn("w:w"), str(int(sum(cm_w) * 567)))
    total.set(qn("w:type"), "dxa")
    tblpr.append(total)

    grid = tbl.find(qn("w:tblGrid"))
    if grid is not None:
        tbl.remove(grid)
    grid = OxmlElement("w:tblGrid")
    for w in cm_w:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(int(w * 567)))
        grid.append(gc)
    tbl.tblPr.addnext(grid)

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            if idx < len(cm_w):
                cell.width = Cm(cm_w[idx])
    normalize_tblpr(table)


def make_table(doc, widths, head=None, rows=None, font=8.8, head_font=8.8,
               zebra=True, align_center=False, borders=True):
    ncols = len(widths)
    nrows = (1 if head else 0) + len(rows or [])
    table = doc.add_table(rows=max(nrows, 1), cols=ncols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    if borders:
        table_borders(table)
    cell_margins(table)

    total = sum(widths)
    cm_w = [(w / total) * CONTENT_W for w in widths]

    for row in table.rows:
        no_split(row)
    fixed_layout(table, cm_w)

    r0 = 0
    if head:
        hdr = table.rows[0]
        trpr = hdr._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader")
        trpr.append(th)
        for idx, text in enumerate(head):
            cell = hdr.cells[idx]
            set_cell_bg(cell, HEAD_BG)
            par = cell.paragraphs[0]
            par.paragraph_format.space_before = Pt(1)
            par.paragraph_format.space_after = Pt(1)
            if align_center:
                par.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = par.add_run(text)
            set_font(run, ea=HEAD_EA, size=head_font, bold=True, color=ACCENT)
        r0 = 1

    for i, rowdata in enumerate(rows or []):
        row = table.rows[r0 + i]
        if zebra and i % 2 == 1:
            for cell in row.cells:
                set_cell_bg(cell, ALT_BG)
        for idx, text in enumerate(rowdata):
            cell = row.cells[idx]
            first = True
            for line in str(text).split("\n"):
                par = cell.paragraphs[0] if first else cell.add_paragraph()
                first = False
                par.paragraph_format.space_before = Pt(0)
                par.paragraph_format.space_after = Pt(0)
                par.paragraph_format.line_spacing = 1.08
                if align_center and idx > 0:
                    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = par.add_run(line)
                set_font(run, size=font)
    return table


def spacer(doc, pts=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("")
    set_font(r, size=pts)
    return p


def add_field(par, instr):
    r = par.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r._r.append(fld_begin)
    r._r.append(it)
    r._r.append(fld_end)
    set_font(r, size=9, color=MUTED)


# ---------------------------------------------------------------- 文档骨架

def setup_styles(doc):
    st = doc.styles["Normal"]
    st.font.name = ASCII
    st.font.size = Pt(10.5)
    st.font.color.rgb = INK
    rpr = st.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), BODY_EA)
    st.paragraph_format.line_spacing = 1.35
    st.paragraph_format.space_after = Pt(4)

    for name, size, color, before, after in (
        ("Heading 1", 19, ACCENT, 6, 10),
        ("Heading 2", 13.5, ACCENT, 14, 6),
        ("Heading 3", 11.5, INK, 10, 3),
    ):
        h = doc.styles[name]
        h.font.name = ASCII
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = color
        hr = h.element.get_or_add_rPr()
        hrfonts = hr.find(qn("w:rFonts"))
        if hrfonts is None:
            hrfonts = OxmlElement("w:rFonts")
            hr.append(hrfonts)
        hrfonts.set(qn("w:eastAsia"), HEAD_EA)
        hrfonts.set(qn("w:ascii"), HEAD_EA)
        hrfonts.set(qn("w:hAnsi"), HEAD_EA)
        h.paragraph_format.space_before = Pt(before)
        h.paragraph_format.space_after = Pt(after)
        h.paragraph_format.keep_with_next = True


def setup_page(doc):
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.left_margin = Cm(2.3)
    sec.right_margin = Cm(2.3)
    sec.top_margin = Cm(2.2)
    sec.bottom_margin = Cm(2.0)

    footer = sec.footer
    fp = footer.paragraphs[0]
    fp.text = ""
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("COMP1038 Programming and Algorithms · Lecture 2 中文译稿与授课框架　　")
    set_font(r, size=8.5, color=MUTED)
    add_field(fp, "PAGE")


# ---------------------------------------------------------------- 块渲染

def r_para(doc, text, size=10.5, bold=False, color=None, align="justify",
           space_after=4, indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    if indent:
        p.paragraph_format.left_indent = Cm(indent)
    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "justify":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    set_font(r, size=size, bold=bold, color=color)
    return p


def r_code(doc, text, small=False):
    size = 8.2 if small else 8.8
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(9 if small else 2)
    pf.space_after = Pt(6)
    pf.left_indent = Cm(0.35)
    pf.right_indent = Cm(0.2)
    pf.line_spacing = 1.05
    pf.keep_together = True
    p_shade(p, CODE_BG_RUN if small else CODE_BG)
    if small:
        p_border(p, sides=("left", "top"), color="AFC0D1", size=6, space=4)
    else:
        p_border(p, sides=("left",), color="9FB3C8", size=18, space=6)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        run = p.add_run(line)
        set_font(run, ea="Consolas", ascii_f=MONO, size=size,
                 color=RGBColor(0x22, 0x28, 0x30))
        if i < len(lines) - 1:
            run.add_break()


def r_note(doc, text):
    text = text.strip()
    for prefix in ("提示：", "提示　", "规则：", "记住："):
        if text.startswith(prefix):
            text = text[len(prefix):]
            break
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(3)
    pf.space_after = Pt(7)
    pf.left_indent = Cm(0.2)
    pf.line_spacing = 1.25
    p_shade(p, NOTE_BG)
    p_border(p, sides=("left",), color=ACCENT_LIGHT, size=18, space=8)
    r = p.add_run("提示　")
    set_font(r, ea=HEAD_EA, size=9, bold=True, color=ACCENT)
    r2 = p.add_run(text)
    set_font(r2, size=9.5, color=RGBColor(0x33, 0x3B, 0x46))


def r_bullets(doc, items, size=10.2):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.left_indent = Cm(0.75)
        r = p.add_run(item)
        set_font(r, size=size)


def r_ol(doc, items, size=10.2):
    for i, item in enumerate(items, 1):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.first_line_indent = Cm(-0.55)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run("%d） " % i)
        set_font(r, ea=HEAD_EA, size=size, bold=True, color=ACCENT)
        r2 = p.add_run(item)
        set_font(r2, size=size)


def r_num(doc, pairs):
    table = doc.add_table(rows=len(pairs), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_margins(table, top=50, bottom=50)
    for i, (head, text) in enumerate(pairs):
        row = table.rows[i]
        no_split(row)
        c0, c1 = row.cells
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r0 = p0.add_run(str(i + 1))
        set_font(r0, ea=HEAD_EA, size=11.5, bold=True, color=ACCENT)
        p1 = c1.paragraphs[0]
        rr = p1.add_run(head)
        set_font(rr, ea=HEAD_EA, size=10, bold=True)
        rr2 = p1.add_run("　" + text)
        set_font(rr2, size=9.8, color=MUTED)
    fixed_layout(table, [1.1, CONTENT_W - 1.1])
    spacer(doc, 3)


def r_three(doc, items):
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_borders(table, color="D6DEE8")
    cell_margins(table, top=80, bottom=80, left=110, right=110)
    for i, (head, text) in enumerate(items):
        cell = table.rows[0].cells[i]
        set_cell_bg(cell, "FAFBFD")
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(head)
        set_font(r, ea=HEAD_EA, size=9.6, bold=True, color=ACCENT)
        for line in str(text).split("\n"):
            p2 = cell.add_paragraph()
            p2.paragraph_format.space_after = Pt(0)
            p2.paragraph_format.line_spacing = 1.15
            r2 = p2.add_run(line)
            set_font(r2, size=9.2)
    fixed_layout(table, [CONTENT_W / 3.0] * 3)
    spacer(doc, 4)


def r_two(doc, w, left, right):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_borders(table, color="D6DEE8")
    cell_margins(table, top=80, bottom=80, left=110, right=110)
    for i, side in enumerate((left, right)):
        cell = table.rows[0].cells[i]
        set_cell_bg(cell, "FAFBFD")
        first = True
        for head, text in side:
            p = cell.paragraphs[0] if first else cell.add_paragraph()
            if not first:
                p.paragraph_format.space_before = Pt(4)
            first = False
            p.paragraph_format.space_after = Pt(1)
            r = p.add_run(head)
            set_font(r, ea=HEAD_EA, size=9.4, bold=True, color=ACCENT)
            for line in str(text).split("\n"):
                p2 = cell.add_paragraph()
                p2.paragraph_format.space_after = Pt(0)
                p2.paragraph_format.line_spacing = 1.2
                r2 = p2.add_run(line)
                set_font(r2, size=9.2)
    fixed_layout(table, [CONTENT_W * w[0] / 100.0, CONTENT_W * w[1] / 100.0])
    spacer(doc, 4)


def r_roadmap(doc, steps):
    table = doc.add_table(rows=2, cols=len(steps))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_borders(table, color="C9D3DF")
    cell_margins(table, top=50, bottom=50)
    for i, (num, name) in enumerate(steps):
        c0 = table.rows[0].cells[i]
        c1 = table.rows[1].cells[i]
        set_cell_bg(c0, "EDF2F8")
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r0 = p0.add_run(num)
        set_font(r0, ea=HEAD_EA, size=12, bold=True, color=ACCENT)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = p1.add_run(name)
        set_font(r1, size=9)
    fixed_layout(table, [CONTENT_W / len(steps)] * len(steps))
    spacer(doc, 4)


def r_kw(doc, words):
    table = doc.add_table(rows=4, cols=8)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_borders(table, color="E1E7EF")
    cell_margins(table, top=40, bottom=40)
    for idx, word in enumerate(words):
        r, c = divmod(idx, 8)
        cell = table.rows[r].cells[c]
        set_cell_bg(cell, "FAFBFD")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(word)
        set_font(run, ea="Consolas", ascii_f=MONO, size=8.4)
    fixed_layout(table, [CONTENT_W / 8.0] * 8)
    spacer(doc, 4)


def r_steps(doc, steps, result):
    table = doc.add_table(rows=len(steps), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_margins(table, top=40, bottom=40)
    for i, (num, text) in enumerate(steps):
        row = table.rows[i]
        no_split(row)
        c0, c1 = row.cells
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r0 = p0.add_run(num)
        set_font(r0, ea=HEAD_EA, size=9.5, bold=True, color=ACCENT)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(text)
        set_font(r1, ea="Consolas", ascii_f=MONO, size=9)
    fixed_layout(table, [1.1, CONTENT_W - 1.1])
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run("结果：")
    set_font(r, ea=HEAD_EA, size=9.5, bold=True, color=ACCENT)
    r2 = p.add_run(result)
    set_font(r2, ea="Consolas", ascii_f=MONO, size=9.5, bold=True)


def r_flow(doc, parts):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    for part in parts:
        arrow = part == "→"
        r = p.add_run(("  " if arrow else "") + part + ("  " if arrow else ""))
        set_font(r,
                 ea="Consolas" if not arrow else BODY_EA,
                 ascii_f=MONO if not arrow else ASCII,
                 size=9.5 if not arrow else 11,
                 bold=not arrow,
                 color=ACCENT if not arrow else MUTED)


def r_quote(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(10)
    p_shade(p, "EDF2F8")
    r = p.add_run(text)
    set_font(r, ea=HEAD_EA, size=12.5, bold=True, color=ACCENT)


def render_blocks(doc, blocks):
    for b in blocks:
        k = b["k"]
        if k == "p":
            r_para(doc, b["t"], size=10.5)
        elif k == "note":
            r_note(doc, b["t"])
        elif k == "bullets":
            r_bullets(doc, b["t"])
        elif k == "ol":
            r_ol(doc, b["t"])
        elif k == "num":
            r_num(doc, b["t"])
        elif k == "three":
            r_three(doc, b["t"])
        elif k == "two":
            r_two(doc, b["w"], b["left"], b["right"])
        elif k == "table":
            make_table(doc, b["w"], head=b["head"], rows=b["rows"])
            spacer(doc, 5)
        elif k == "code":
            r_code(doc, b["t"])
        elif k == "code_small":
            r_code(doc, b["t"], small=True)
        elif k == "src":
            p = r_para(doc, b["t"], size=8, color=MUTED)
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        elif k == "roadmap":
            r_roadmap(doc, b["t"])
        elif k == "kw":
            r_kw(doc, b["t"])
        elif k == "steps":
            r_steps(doc, b["t"], b["result"])
        elif k == "flow":
            r_flow(doc, b["t"])
        elif k == "quote":
            r_quote(doc, b["t"])
        else:
            raise ValueError("unknown block kind: %s" % k)


# ---------------------------------------------------------------- 封面与目录

def build_cover(doc):
    for _ in range(4):
        spacer(doc, 14)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("COMP1038　Programming and Algorithms")
    set_font(r, ea=HEAD_EA, size=10.5, color=MUTED)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("Lecture 2")
    set_font(r, ea=HEAD_EA, size=40, bold=True, color=ACCENT)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run("中文译稿与授课框架")
    set_font(r, ea=HEAD_EA, size=26, bold=True, color=INK)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(26)
    p_border(p, sides=("bottom",), color=ACCENT_LIGHT, size=12, space=1)

    make_table(
        doc,
        [14, 62, 14],
        rows=[
            ["L02-1", "编写 C 程序", "24 页"],
            ["L02-2", "数据类型、变量与运算符", "41 页"],
            ["L02-3", "控制语句：循环", "30 页"],
        ],
        font=10.5,
        zebra=False,
        borders=False,
    )

    spacer(doc, 18)

    make_table(
        doc,
        [22, 78],
        rows=[
            ["课程", "COMP1038 Programming and Algorithms（2026 秋季）"],
            ["主讲", "Nazia Anwar"],
            ["内容", "三份课件全文逐页中译 + 第一至四部分的授课框架设计"],
            ["适用", "备课、双语授课、课程组交接、学生课后复习"],
        ],
        font=9.5,
        head_font=9.5,
        zebra=False,
    )


def load_toc_pages():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "toc_pages.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return {}


TOC_ENTRIES = [
    "说明　关于这份文档",
    "第一部分　授课框架",
    "　　一、课程与本讲的定位",
    "　　二、三次课的逻辑主线",
    "　　三、教学目标与能力矩阵",
    "　　四、课时分配总表",
    "　　五、L02-1《编写 C 程序》授课流程（90 分钟）",
    "　　六、L02-2《数据类型、变量与运算符》授课流程（90 分钟）",
    "　　七、L02-3《控制语句：循环》授课流程（90 分钟）",
    "　　八、教学重点与难点",
    "　　九、课堂演示代码清单",
    "　　十、课堂提问脚本",
    "　　十一、学生常见错误预警",
    "　　十二、练习、作业与评价",
    "　　十三、时间弹性方案",
    "　　十四、与后续内容的衔接",
    "　　十五、课前准备清单",
    "第二部分　L02-1《编写 C 程序》全文中译",
    "第三部分　L02-2《数据类型、变量与运算符》全文中译",
    "第四部分　L02-3《控制语句：循环》全文中译",
    "附录 A　术语对照表",
    "附录 B　课堂练习参考答案",
]


def build_toc(doc):
    doc.add_heading("目录", level=1)
    pages = load_toc_pages()
    for text in TOC_ENTRIES:
        nested = text.startswith("　")
        major = not nested and not text.startswith(("说明", "附录"))
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4 if nested else 6)
        p.paragraph_format.space_before = Pt(0 if nested else 4)
        p.paragraph_format.left_indent = Cm(1.0 if nested else 0)
        p.paragraph_format.tab_stops.add_tab_stop(
            Cm(CONTENT_W), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        r = p.add_run(text)
        set_font(r, ea=HEAD_EA, size=10 if nested else 10.5,
                 bold=major, color=ACCENT if major else INK)
        page = pages.get(text)
        if page:
            r2 = p.add_run("\t%d" % page)
            set_font(r2, size=9.5, color=MUTED)


def build_intro(doc):
    doc.add_heading("说明　关于这份文档", level=1)
    r_para(doc, "这份文档包含两部分内容。第一部分是 Lecture 2 的授课框架：三讲如何分工、每 90 分钟怎么分配、重点难点在哪里、学生会在哪里出错、怎么检查他们是否真的学会了。第二部分是三份课件的逐页中文译稿，按原幻灯片顺序编排，每页标注页码，标题下的小字保留英文原题，便于与投影页面一一对照。")
    r_para(doc, "翻译原则有三条：代码一律保持原样，只把注释译为中文，因为学生要照着敲的就是这些标识符；术语首次出现时给出中英对照，之后统一使用中文（见附录 A）；课堂上的“提示”与“规则”等口语化内容按中文教学语境改写，而不是逐词直译。")
    r_para(doc, "原文中少量幻灯片以表格或图形承载信息，译稿用表格复现，行列关系与原页一致；进度页（Where we are）在译稿中统一渲染为“本讲路线图”，重复出现的位置保留，以便讲课时按页推进。")
    r_note(doc, "本译稿用于教学准备，不替代原课件。若需在课堂上直接投屏，请使用原始 PDF；本文件适合作为讲稿、备课记录与课程组交接材料。")


# ---------------------------------------------------------------- 讲义分册

def build_deck(doc, deck, part_title):
    doc.add_page_break()
    doc.add_heading(part_title, level=1)

    r_para(doc, "原题：%s　｜　%d 页" % (deck["en"], deck["total"]), size=9, color=MUTED)
    spacer(doc, 4)

    make_table(
        doc,
        [16, 84],
        rows=[
            ["讲次", "%s　%s" % (deck["code"], deck["cn"])],
            ["页数", "%d 页（含标题页）" % deck["total"]],
            ["主讲", deck["lecturer"]],
            ["课程", deck["course"]],
        ],
        font=9,
        zebra=False,
    )
    spacer(doc, 6)

    r_note(doc, "以下逐页对应原幻灯片。页码为原 PDF 页码；“幻灯片 N” 后为译名，小字为英文原标题。")

    for slide in deck["slides"]:
        p = doc.add_paragraph()
        p.style = doc.styles["Heading 3"]
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run("幻灯片 %d" % slide["n"])
        set_font(r, ea=HEAD_EA, size=9, bold=True, color=MUTED)
        r2 = p.add_run("　｜　" + slide["cn"])
        set_font(r2, ea=HEAD_EA, size=11.5, bold=True, color=INK)
        keep_with_next(p)

        p2 = doc.add_paragraph()
        p2.paragraph_format.space_after = Pt(4)
        r3 = p2.add_run(slide["en"])
        set_font(r3, size=8, italic=True, color=MUTED)
        keep_with_next(p2)

        render_blocks(doc, slide["blocks"])


def build_appendix(doc):
    doc.add_page_break()
    doc.add_heading("附录 A　术语对照表", level=1)
    r_para(doc, "全文术语以此表为准。教学中建议首次出现时读英文、写中文，之后固定使用一种，避免学生面对两套词汇。", size=10)
    terms = [
        ("source code", "源代码", "扩展名为 .c 的文本文件"),
        ("compile / link", "编译 / 链接", "gcc 把源文件变成可执行文件的两个阶段"),
        ("executable", "可执行文件", "Windows 为 .exe，Linux 无扩展名"),
        ("header file", "头文件", "#include 引入的 .h 文件"),
        ("library", "库", "提供函数的成品代码集合"),
        ("function", "函数", "完成某项任务的代码块"),
        ("return type", "返回类型", "函数结束时间调用者交回的值类型"),
        ("argument / parameter", "实参 / 形参", "调用时传入的值与函数定义中的占位变量"),
        ("variable", "变量", "有名字的存储位置"),
        ("declare / initialise", "声明 / 初始化", "告知类型与名字；赋初值"),
        ("data type", "数据类型", "决定取值范围与精度"),
        ("overflow", "溢出", "超出类型范围后回绕"),
        ("wrap around", "回绕", "无符号数溢出后的具体行为"),
        ("type conversion", "类型转换", "如 (float)sum / count 中的强制转换"),
        ("operator precedence", "运算符优先级", "决定表达式的结合顺序"),
        ("side effect", "副作用", "表达式求值过程中修改了变量的值"),
        ("short-circuit evaluation", "短路求值", "&& 左侧为假时不再求右侧"),
        ("selection statement", "选择语句", "if / switch"),
        ("iteration / loop", "迭代 / 循环", "重复执行一段代码"),
        ("sentinel value", "哨兵值", "用于终止循环的特殊输入"),
        ("counter / flag", "计数器 / 标志变量", "控制循环的两种常见变量"),
        ("buffer", "缓冲区", "scanf 先读取的暂存区"),
        ("escape sequence", "转义序列", "以反斜杠开头的控制字符"),
        ("conversion specifier", "转换说明符", "%d %f %c 等"),
        ("precision / width", "精度 / 宽度", "小数位数；输出占的总字符数"),
        ("bounds", "边界", "数组下标的合法范围"),
        ("compile error", "编译错误", "语法问题，无法生成可执行文件"),
        ("run-time error", "运行时错误", "编译通过但运行时失败"),
        ("undefined behaviour", "未定义行为", "标准不作规定的行为，结果不可预测"),
        ("prompt", "提示符", "程序等待输入时显示的提示文字"),
    ]
    make_table(doc, [34, 24, 42], head=["英文", "中文", "说明"], rows=[list(t) for t in terms], font=8.6)

    spacer(doc, 10)
    doc.add_heading("附录 B　课堂练习参考答案", level=1)
    r_para(doc, "给出答案的同时给出一句话理由，课堂上先让学生解释，再公布。", size=10)

    doc.add_heading("B.1　L02-1 幻灯片 23：预测输出", level=2)
    make_table(doc, [30, 24, 46], head=["题目", "答案", "理由"], rows=[
        ["printf(\"%d\", 'A');", "65", "字符以整数编码存储；%d 按整数解释同一串二进制位"],
        ["if (a = 1) ... else ...", "总走 if 分支，且 a 变为 1", "= 是赋值，赋值结果 1 为真；这是缺陷不是比较"],
        ["int b = 1.25; double c = 1.25; c + b", "2.25", "b 只保留整数部分 1，1 + 1.25 = 2.25"],
    ], font=8.8)

    doc.add_heading("B.2　L02-2 幻灯片 40：预测输出", level=2)
    make_table(doc, [46, 18, 36], head=["题目", "答案", "理由"], rows=[
        ["printf(\"%d\", 7 / 2 + 7 % 2);", "4", "整数除法 7/2 = 3，取余 7%2 = 1，3 + 1 = 4"],
        ["int x = 5; int y = x++ + 2;", "x = 6，y = 7", "后置自增先用 5 参与运算，再把 x 加到 6"],
        ["unsigned char c = 255; c = c + 1;", "0", "无符号 8 位溢出后回绕到 0"],
        ["int r = 10 - 2 * 3 + 12 / 4;", "7", "先乘除后加减：10 - 6 + 3 = 7"],
    ], font=8.8)

    doc.add_heading("B.3　L02-3 幻灯片 29：预测输出", level=2)
    make_table(doc, [50, 20, 30], head=["题目", "答案", "理由"], rows=[
        ["for (i = 0; i < 3; i++) printf(\"%d \", i);", "0 1 2", "条件 i < 3，i 取 0、1、2"],
        ["for (i = 3; i < 6; i++) printf(\"%d \", i);", "3 4 5", "初值 3，条件 i < 6"],
        ["for (i = 1; i < 9; i++) { if (i % 3 == 0) break; }", "i = 3", "i 到 3 时第一次被 3 整除，立即跳出，未执行 i++"],
        ["int n = 0; do { n++; } while (n < 0);", "n = 1", "do-while 先执行一次，n 变 1，条件 1 < 0 为假，退出"],
    ], font=8.8)

    doc.add_heading("B.4　L02-3 幻灯片 28：复利表核对", level=2)
    make_table(doc, [16, 28, 56], head=["年份", "金额", "备注"], rows=[
        ["1", "1050.00", "1000 × 1.05"],
        ["2", "1102.50", "利息继续留存"],
        ["3", "1157.63", "注意四舍五入到分"],
        ["4", "1215.51", ""],
        ["5", "1276.28", ""],
        ["10", "1628.89", "与课件一致，可作为批改基准"],
    ], font=8.8)
    r_note(doc, "批改要点：允许学生用 principal * pow(1 + rate, year) 逐年重算，也允许累乘 amount *= 1.05；两者结果在保留两位小数后应一致。若出现 1628.90，检查是否提前四舍五入。")


def main():
    doc = Document()
    setup_styles(doc)
    setup_page(doc)

    build_cover(doc)
    doc.add_page_break()
    build_toc(doc)
    doc.add_page_break()
    build_intro(doc)

    doc.add_page_break()
    doc.add_heading("第一部分　授课框架", level=1)
    r_para(doc, "本部分回答四个问题：三讲讲什么、每 90 分钟怎么排、难点在哪里、怎么知道学生学会了。所有页码均指原 PDF 页码。", size=10)
    for section in (fw.INTRO, fw.ROADMAP, fw.OBJECTIVES, fw.TIME_TABLE,
                    fw.PLAN1, fw.PLAN2, fw.PLAN3, fw.DIFFICULTY, fw.DEMO,
                    fw.QUESTION, fw.MISTAKE, fw.ASSESS, fw.FLEX, fw.NEXT, fw.PREP):
        doc.add_heading(section["title"], level=2)
        render_blocks(doc, section["blocks"])

    build_deck(doc, deck1.DECK, "第二部分　L02-1《编写 C 程序》全文中译")
    build_deck(doc, deck2.DECK, "第三部分　L02-2《数据类型、变量与运算符》全文中译")
    build_deck(doc, deck3.DECK, "第四部分　L02-3《控制语句：循环》全文中译")

    build_appendix(doc)

    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "COMP1038_L02_中文译稿与授课框架.docx")
    doc.save(out)
    print("saved:", out)


if __name__ == "__main__":
    main()
