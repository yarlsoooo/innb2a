# -*- coding: utf-8 -*-
"""Build a Chinese translation of Lecture 4 (Linear Independence and Rank)."""

import os
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "第4讲_线性无关与秩_中文翻译.docx")

# ---------------------------------------------------------------- colours
DARK = "1F4E79"
HEADER_BLUE = "1F6FB2"
TEAL = "0E8A7D"
MAGENTA = "C0006A"
BODY_BG = "F2F2F2"
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREY = RGBColor(0x59, 0x59, 0x59)
DARK_RGB = RGBColor(0x1F, 0x4E, 0x79)
BLUE_RGB = RGBColor(0x1F, 0x6F, 0xB2)
TEAL_RGB = RGBColor(0x0E, 0x8A, 0x7D)
MAGENTA_RGB = RGBColor(0xC0, 0x00, 0x6A)
TEXT_RGB = RGBColor(0x1A, 0x1A, 0x1A)

doc = Document()

# ---------------------------------------------------------------- page setup
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(1.9)
sec.bottom_margin = Cm(1.8)
sec.left_margin = Cm(2.2)
sec.right_margin = Cm(2.2)
sec.footer_distance = Cm(0.9)

# ---------------------------------------------------------------- base styles
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(10.5)
normal.font.color.rgb = TEXT_RGB
rpr = normal.element.get_or_add_rPr()
rfonts = rpr.get_or_add_rFonts()
rfonts.set(qn("w:eastAsia"), "宋体")
normal.paragraph_format.line_spacing = 1.25
normal.paragraph_format.space_after = Pt(3)
normal.paragraph_format.space_before = Pt(0)

doc.core_properties.title = "第 4 讲 线性无关与秩（中文翻译）"
doc.core_properties.subject = "COMP1046 Mathematics for Computer Scientists"
doc.core_properties.author = "中文翻译"
doc.core_properties.language = "zh-CN"


# ---------------------------------------------------------------- xml helpers
def set_cell_shading(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_cell_margins(cell, top=70, left=130, bottom=70, right=130):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        node = OxmlElement("w:" + tag)
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        mar.append(node)
    tcPr.append(mar)


def remove_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:" + edge)
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tblPr.append(borders)


def set_table_layout(table, widths_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    for i, w in enumerate(widths_cm):
        table.columns[i].width = Cm(w)
    for row in table.rows:
        for i, cell in enumerate(row.cells):
            cell.width = Cm(widths_cm[i])


def no_split_rows(table):
    for row in table.rows:
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))


def shade_paragraph(p, fill):
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pPr.append(shd)


def bottom_border(p, color=DARK, sz=12):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(sz))
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)


def add_page_field(p):
    for kind, text in (("begin", None), ("instr", " PAGE "), ("end", None)):
        run = p.add_run()
        if kind == "instr":
            instr = OxmlElement("w:instrText")
            instr.set(qn("xml:space"), "preserve")
            instr.text = text
            run._r.append(instr)
        else:
            fld = OxmlElement("w:fldChar")
            fld.set(qn("w:fldCharType"), kind)
            run._r.append(fld)


# ---------------------------------------------------------------- rich text
def style_run(run, font, size, bold, italic, color, east, sub=False, sup=False):
    run.font.name = font
    if size is not None:
        run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rf = rPr.get_or_add_rFonts()
    rf.set(qn("w:eastAsia"), east)
    if sub:
        run.font.subscript = True
    if sup:
        run.font.superscript = True


def rich(p, text, size=None, bold=False, italic=False, color=None,
         font="Calibri", east="宋体"):
    """Add text with $math$, **bold**, _{sub} and ^{sup} markup."""
    buf = []
    in_math = False
    cur_bold = bold

    def emit(sub=None):
        if not buf:
            return
        txt = "".join(buf)
        buf.clear()
        run = p.add_run(txt)
        style_run(run, "Cambria Math" if in_math else font, size,
                  cur_bold, True if in_math else italic, color, east,
                  sub=(sub == "sub"), sup=(sub == "sup"))

    i = 0
    n = len(text)
    while i < n:
        if text.startswith("**", i):
            emit()
            cur_bold = not cur_bold
            i += 2
            continue
        ch = text[i]
        if ch == "$":
            emit()
            in_math = not in_math
            i += 1
            continue
        if ch in "_^" and i + 1 < n and text[i + 1] == "{":
            emit()
            j = text.find("}", i + 2)
            if j == -1:
                raise ValueError("Unclosed sub/superscript in: " + text)
            content = text[i + 2:j]
            run = p.add_run(content)
            style_run(run, "Cambria Math" if in_math else font, size,
                      cur_bold, True if in_math else italic, color, east,
                      sub=(ch == "_"), sup=(ch == "^"))
            i = j + 1
            continue
        if ch == "\n":
            emit()
            p.add_run().add_break()
            i += 1
            continue
        buf.append(ch)
        i += 1
    emit()


def _para(container, first=False):
    if first and container.paragraphs:
        return container.paragraphs[0]
    return container.add_paragraph()


def para(container, text="", size=None, align=None, color=None, bold=False,
         italic=False, space_after=None, space_before=None,
         keep_with_next=False):
    p = container.add_paragraph()
    if text:
        rich(p, text, size=size, color=color, bold=bold, italic=italic)
    if align == "center":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == "right":
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if space_before is not None:
        p.paragraph_format.space_before = Pt(space_before)
    if keep_with_next:
        p.paragraph_format.keep_with_next = True
    return p


def add_bullet(container, text, first=False, size=None, color=None):
    p = _para(container, first)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.58)
    pf.first_line_indent = Cm(-0.42)
    pf.space_after = Pt(2)
    pf.space_before = Pt(0)
    run = p.add_run("• ")
    style_run(run, "Calibri", size, False, False, BLUE_RGB, "宋体")
    rich(p, text, size=size, color=color)
    return p


def matrix_lines(rows, aug=None):
    ncols = max(len(r) for r in rows)
    widths = []
    for j in range(ncols):
        widths.append(max(len(str(r[j])) if j < len(r) else 0 for r in rows))
    lines = []
    for r in rows:
        cells = []
        for j in range(ncols):
            if aug is not None and j == aug:
                cells.append("│")
            cells.append(str(r[j]).rjust(widths[j]))
        lines.append("[ " + "  ".join(cells) + " ]")
    return lines


def add_matrix(container, rows, aug=None, first=False, size=9.5):
    p = _para(container, first)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(2)
    pf.space_after = Pt(2)
    pf.line_spacing = Pt(size * 1.28)
    pf.keep_together = True
    for idx, line in enumerate(matrix_lines(rows, aug)):
        if idx > 0:
            p.add_run().add_break()
        run = p.add_run(line)
        style_run(run, "Consolas", size, False, False, TEXT_RGB, "Consolas")
    return p


def add_arrow(container, text, first=False):
    p = _para(container, first)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_together = True
    rich(p, text, size=9.5, color=GREY)
    return p


def add_lines(container, lines, first=False, size=9.5):
    p = _para(container, first)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = Pt(size * 1.28)
    p.paragraph_format.keep_together = True
    for idx, line in enumerate(lines):
        if idx:
            p.add_run().add_break()
        run = p.add_run(line)
        style_run(run, "Consolas", size, False, False, TEXT_RGB, "Consolas")
    return p


def add_eqs(container, eqs, first=False):
    p = _para(container, first)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.keep_together = True
    for idx, eq in enumerate(eqs):
        if idx > 0:
            p.add_run().add_break()
        rich(p, eq)
    return p


def populate(container, items, use_first=False):
    first = use_first
    for item in items:
        kind = item[0]
        if kind == "p":
            p = _para(container, first)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(0)
            rich(p, item[1])
        elif kind == "center":
            p = _para(container, first)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.keep_together = True
            rich(p, item[1])
        elif kind == "bullets":
            for b in item[1]:
                add_bullet(container, b, first=first)
                first = False
            continue
        elif kind == "matrix":
            add_matrix(container, item[1], item[2] if len(item) > 2 else None,
                       first=first)
        elif kind == "arrow":
            add_arrow(container, item[1], first=first)
        elif kind == "eqs":
            add_eqs(container, item[1], first=first)
        elif kind == "lines":
            add_lines(container, item[1], first=first)
        else:
            raise ValueError("Unknown item: " + str(kind))
        first = False


def spacer(points=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = Pt(points)
    return p


def add_box(title, items, color=HEADER_BLUE):
    table = doc.add_table(rows=2, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_layout(table, [16.6])
    remove_table_borders(table)
    no_split_rows(table)
    hdr = table.cell(0, 0)
    body = table.cell(1, 0)
    set_cell_shading(hdr, color)
    set_cell_shading(body, BODY_BG)
    set_cell_margins(hdr, 40, 130, 40, 130)
    set_cell_margins(body, 80, 140, 80, 140)
    hp = hdr.paragraphs[0]
    hp.paragraph_format.space_before = Pt(1)
    hp.paragraph_format.space_after = Pt(1)
    hp.paragraph_format.keep_with_next = True
    r = hp.add_run(title)
    style_run(r, "Calibri", 10.5, True, False, WHITE, "微软雅黑")
    populate(body, items, use_first=True)
    spacer(5)


def add_heading(num, title, divider=False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(16 if not divider else 26)
    pf.space_after = Pt(6)
    pf.keep_with_next = True
    pf.line_spacing = 1.55
    shade_paragraph(p, DARK if divider else HEADER_BLUE)
    if divider:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run("幻灯片 %d　%s" % (num, title))
        style_run(r, "Calibri", 19, True, False, WHITE, "微软雅黑")
    else:
        r = p.add_run("幻灯片 %d　%s" % (num, title))
        style_run(r, "Calibri", 12.5, True, False, WHITE, "微软雅黑")
    return p


def add_grid(cells, cols=3):
    nrows = (len(cells) + cols - 1) // cols
    table = doc.add_table(rows=nrows, cols=cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_layout(table, [16.6 / cols] * cols)
    remove_table_borders(table)
    no_split_rows(table)
    for idx in range(nrows * cols):
        cell = table.cell(idx // cols, idx % cols)
        set_cell_margins(cell, 50, 60, 50, 60)
        if idx >= len(cells):
            continue
        caption, rows = cells[idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        rich(p, caption, size=9.5, color=DARK_RGB, bold=True)
        add_matrix(cell, rows)
    spacer(5)


def add_figures():
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_layout(table, [7.4, 9.2])
    remove_table_borders(table)
    no_split_rows(table)
    c0, c1 = table.cell(0, 0), table.cell(0, 1)
    for c in (c0, c1):
        set_cell_margins(c, 40, 60, 40, 60)
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0.add_run().add_picture(os.path.join(HERE, "assets", "fig5_left.png"), width=Cm(6.2))
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.add_run().add_picture(os.path.join(HERE, "assets", "fig5_right.png"), width=Cm(8.2))
    spacer(3)
    para(doc, "左图：$Span{v, w}$　右图：$Span{u, v, w}$", size=8.5, align="center",
         color=GREY, space_after=4)


# ---------------------------------------------------------------- footer
footer_p = sec.footer.paragraphs[0]
footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = footer_p.add_run("第 4 讲  线性无关与秩 · 中文翻译 · 第 ")
style_run(r, "Calibri", 8.5, False, False, GREY, "宋体")
add_page_field(footer_p)
r = footer_p.add_run(" 页")
style_run(r, "Calibri", 8.5, False, False, GREY, "宋体")

# ================================================================ COVER
cover = doc.add_table(rows=3, cols=1)
cover.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_layout(cover, [16.6])
remove_table_borders(cover)
no_split_rows(cover)
for i in range(3):
    cell = cover.cell(i, 0)
    set_cell_shading(cell, DARK)
    set_cell_margins(cell, 150 if i == 0 else 50, 200, 150 if i == 2 else 50, 200)
sample_texts = [("第 4 讲", 15, False), ("线性无关与秩", 31, True),
                ("COMP1046 · 计算机科学中的数学", 12.5, False)]
for i, (txt, sz, bold) in enumerate(sample_texts):
    p = cover.cell(i, 0).paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(txt)
    style_run(r, "Calibri", sz, bold, False, WHITE, "微软雅黑")

para(doc, "", space_after=16)
para(doc, "Lecture 4 — Linear Independence and Rank", size=10.5, align="center",
     color=GREY, italic=True, space_after=18)
para(doc, "Dr. Ferrante Neri / Dr. Tony Bellotti / Dr. Alan Chong", size=12,
     align="center", space_after=20)
p = para(doc, "中文翻译 · 按幻灯片顺序整理", size=13, align="center", color=BLUE_RGB,
         bold=True, space_after=4)
p.paragraph_format.keep_with_next = True
para(doc, "源文件：Lecture 4.pdf（30 页，含 29 张编号幻灯片）", size=9, align="center",
     color=GREY, space_after=28)
p = para(doc, "翻译说明", size=10, align="center", color=DARK_RGB, bold=True,
         space_after=4)
p.paragraph_format.keep_with_next = True
para(doc, "本译文对应源文件的全部内容，按幻灯片编号顺序编排；公式、矩阵与图示内容均予保留"
          "（部分示意图以矩阵形式重绘）。向量以 $(a, b, c)^{T}$ 表示列向量；"
          "矩阵中的 $*$ 表示任意数，$p$ 表示任意非零主元。",
     size=9.5, align="center", color=GREY, space_after=0)
doc.add_page_break()

# ================================================================ SLIDE 1
add_heading(1, "学习目标")
add_box("到本讲结束时，我们将学习：", [
    ("bullets", ["线性无关", "矩阵的秩"]),
], color=TEAL)
para(doc, "教材第 2.4.1 节和第 2.7 节（Neri 2018）。")
para(doc, "D. Margalit, J. Rabinoff, B. Williams, U. Buchholtz，"
          "Interactive Linear Algebra: UoN Edition（《交互式线性代数：诺丁汉大学版》），"
          "https://ulrikbuchholtz.dk/ila")
para(doc, "Carl D. Meyer，Matrix Analysis and Linear Algebra（《矩阵分析与线性代数》）。")

# ================================================================ SLIDE 2
add_heading(2, "线性无关", divider=True)

# ================================================================ SLIDE 3
add_heading(3, "线性组合与张成空间")
p = para(doc, "回忆之前我们定义了以下概念。")
p.paragraph_format.keep_with_next = True
add_box("定义", [
    ("p", "设 $c_{1}, …, c_{k}$ 为标量，$v_{1}, …, v_{k}$ 为 $ℝ^{n}$ 中的向量。运算"),
    ("center", "$∑_{i=1}^{k} c_{i}v_{i} = c_{1}v_{1} + ⋯ + c_{k}v_{k}$"),
    ("p", "得到一个 $ℝ^{n}$ 中的向量，该向量称为向量 $v_{1}, …, v_{k}$ 的线性组合"
          "（linear combination），其中 $c_{1}, …, c_{k}$ 称为权重（或系数）。"),
], color=HEADER_BLUE)
add_box("定义", [
    ("p", "设 $v_{1}, …, v_{k}$ 为 $ℝ^{n}$ 中的向量。$v_{1}, …, v_{k}$ 的张成空间"
          "（span）是由 $v_{1}, …, v_{k}$ 的所有线性组合构成的集合："),
    ("center", "$Span{v_{1}, …, v_{k}} = {x_{1}v_{1} + ⋯ + x_{k}v_{k} : "
               "x_{1}, …, x_{k} ∈ ℝ}$"),
], color=HEADER_BLUE)

# ================================================================ SLIDE 4
add_heading(4, "线性组合与张成空间")
add_figures()
para(doc, "注：这些图展示的是线性相关（下文将给出精确定义）的向量组。在每种情况下，"
          "注意有一个向量位于其余向量的张成空间中。左图中 $v$ 与 $w$ 共线；"
          "右图中 $u$ 是 $v$ 与 $w$ 的线性组合。")

# ================================================================ SLIDE 5
add_heading(5, "线性无关")
add_box("定义", [
    ("p", "向量组 ${v_{1}, …, v_{k}}$ 称为线性无关的（linearly independent），"
          "如果向量方程"),
    ("center", "$x_{1}v_{1} + ⋯ + x_{k}v_{k} = 0$"),
    ("p", "只有平凡解 $x_{1} = ⋯ = x_{k} = 0$。否则，称向量组 "
          "${v_{1}, …, v_{k}}$ 线性相关（linearly dependent）。"),
], color=HEADER_BLUE)
para(doc, "换言之，${v_{1}, …, v_{k}}$ 线性相关，如果存在不全为零的数 "
          "$x_{1}, …, x_{k}$（即其中至少有一个非零），使得 "
          "$x_{1}v_{1} + ⋯ + x_{k}v_{k} = 0$。")

# ================================================================ SLIDE 6
add_heading(6, "线性无关")
add_bullet(doc, "注意：线性相关与线性无关是应用于向量集合（collection of vectors）的概念。"
                "例如，说“这个矩阵是线性无关的”是没有意义的。")
add_bullet(doc, "不过，正如接下来会看到的，判断一组向量是否线性相关（或线性无关）"
                "可以利用矩阵上的一些运算。")
add_bullet(doc, "这是因为向量方程，即向量的线性组合，可以表示为一个线性方程组。")

# ================================================================ SLIDE 7
add_heading(7, "线性方程组的等价写法")
add_box("例", [
    ("p", "作为向量方程："),
    ("center", "$x(1, 2)^{T} + y(-1, -2)^{T} = (8, 16)^{T}$。"),
    ("p", "作为一个线性方程组："),
    ("eqs", ["$x - y = 8$", "$2x - 2y = 16$"]),
], color=TEAL)

# ================================================================ SLIDE 8
add_heading(8, "线性方程组的等价写法")
add_box("例", [
    ("p", "作为矩阵方程："),
    ("lines", ["[ 1  -1 ] [ x ]   [ 8 ]",
               "[ 2  -2 ] [ y ] = [ 16 ]"]),
    ("p", "作为增广矩阵："),
    ("matrix", [[1, -1, 8], [2, -2, 16]], 2),
], color=TEAL)
add_box("定义", [
    ("p", "形如 $Ax = b$ 的线性方程组，若 $b = 0$ 则称为齐次的（homogeneous）；"
          "若 $b ≠ 0$ 则称为非齐次的（inhomogeneous）。"),
], color=HEADER_BLUE)

# ================================================================ SLIDE 9
add_heading(9, "行化简")
para(doc, "在接下来的几页中，我们简要展示一个“求解”线性方程组的算法如何用来检验线性无关性。")
para(doc, "所采用的方法是通过消元（elimination）：以各种方式组合方程，"
          "从而尽可能多地消去每个方程中的变量（使它们变为零）。")
para(doc, "有三种合法的运算：倍乘（scaling）、替换（replacement）和交换（swap）。")

# ================================================================ SLIDE 10
add_heading(10, "倍乘（Scaling）")
p = para(doc, "将方程两边乘以一个非零数。")
p.paragraph_format.keep_with_next = True
add_box("例", [
    ("p", "方程组："),
    ("eqs", ["$x + 2y + 3z = 6$", "$2x - 3y + 2z = 14$", "$3x + y - z = -2$"]),
    ("p", "第 1 个方程乘以 $-3$，得到："),
    ("eqs", ["$-3x - 6y - 9z = -18$", "$2x - 3y + 2z = 14$", "$3x + y - z = -2$"]),
    ("p", "对应增广矩阵："),
    ("matrix", [[1, 2, 3, 6], [2, -3, 2, 14], [3, 1, -1, -2]], 3),
    ("arrow", "$R_{1} = R_{1} × (-3)$　⟶"),
    ("matrix", [[-3, -6, -9, -18], [2, -3, 2, 14], [3, 1, -1, -2]], 3),
], color=TEAL)

# ================================================================ SLIDE 11
add_heading(11, "替换（Replacement）")
p = para(doc, "将某一行的倍数加到另一行，并用结果替换第二行。")
p.paragraph_format.keep_with_next = True
add_box("例", [
    ("p", "方程组："),
    ("eqs", ["$x + 2y + 3z = 6$", "$2x - 3y + 2z = 14$", "$3x + y - z = -2$"]),
    ("p", "第 2 个 = 第 2 个 $- 2 ×$ 第 1 个："),
    ("eqs", ["$x + 2y + 3z = 6$", "$-7y - 4z = 2$", "$3x + y - z = -2$"]),
    ("p", "对应增广矩阵："),
    ("matrix", [[1, 2, 3, 6], [2, -3, 2, 14], [3, 1, -1, -2]], 3),
    ("arrow", "$R_{2} = R_{2} - 2R_{1}$　⟶"),
    ("matrix", [[1, 2, 3, 6], [0, -7, -4, 2], [3, 1, -1, -2]], 3),
], color=TEAL)

# ================================================================ SLIDE 12
add_heading(12, "交换（Swap）")
p = para(doc, "交换两行。")
p.paragraph_format.keep_with_next = True
add_box("例", [
    ("p", "方程组："),
    ("eqs", ["$x + 2y + 3z = 6$", "$2x - 3y + 2z = 14$", "$3x + y - z = -2$"]),
    ("p", "交换第 3 个与第 1 个方程："),
    ("eqs", ["$3x + y - z = -2$", "$2x - 3y + 2z = 14$", "$x + 2y + 3z = 6$"]),
    ("p", "对应增广矩阵："),
    ("matrix", [[1, 2, 3, 6], [2, -3, 2, 14], [3, 1, -1, -2]], 3),
    ("arrow", "$R_{1} ⟷ R_{3}$　⟶"),
    ("matrix", [[3, 1, -1, -2], [2, -3, 2, 14], [1, 2, 3, 6]], 3),
], color=TEAL)

# ================================================================ SLIDE 13
add_heading(13, "检验线性无关性")
add_box("例", [
    ("p", "集合 ${(1, 1, -2)^{T}, (1, -1, 2)^{T}, (3, 1, 4)^{T}}$ 是否线性无关？"),
    ("p", "回顾向量组线性无关的定义。对本题而言，这等价于问齐次向量方程"),
    ("center", "$x(1, 1, -2)^{T} + y(1, -1, 2)^{T} + z(3, 1, 4)^{T} = (0, 0, 0)^{T}$"),
    ("p", "是否有非平凡解。"),
], color=TEAL)

# ================================================================ SLIDE 14
add_heading(14, "检验线性无关性")
add_box("例", [
    ("p", "我们通过构造矩阵并进行行化简来求解（由于最后一列为零，我们不对其进行增广）："),
    ("matrix", [[1, 1, 3], [1, -1, 1], [-2, 2, 4]], None),
    ("arrow", "行化简　⟶"),
    ("matrix", [[1, 0, 0], [0, 1, 0], [0, 0, 1]], None),
    ("p", "这说明 $x = y = z = 0$，即唯一解是平凡解。因此，该向量组线性无关。"),
], color=TEAL)

# ================================================================ SLIDE 15
add_heading(15, "检验线性相关性")
add_box("例", [
    ("p", "集合 ${(1, 1, 1)^{T}, (1, -1, 2)^{T}, (3, 1, 4)^{T}}$ 是否线性无关？"),
    ("p", "与前面一样，我们通过构造矩阵并进行行化简来求解："),
    ("matrix", [[1, 1, 3], [1, -1, 1], [1, 2, 4]], None),
    ("arrow", "行化简　⟶"),
    ("matrix", [[1, 0, 2], [0, 1, 1], [0, 0, 0]], None),
    ("p", "由此得到 $y + z = 0 ⇒ y = -z$，以及 $x + 2z = 0 ⇒ x = -2z$。"),
], color=TEAL)

# ================================================================ SLIDE 16
add_heading(16, "检验线性相关性")
add_box("例", [
    ("p", "$x = y = z = 0$ 是一个（平凡）解。"),
    ("p", "但还存在其他（非平凡）解，例如 $x = -2, y = -1, z = 1$。"),
    ("p", "验证如下："),
    ("center", "$-2(1, 1, 1)^{T} - (1, -1, 2)^{T} + (3, 1, 4)^{T} = (0, 0, 0)^{T}$。"),
], color=TEAL)

# ================================================================ SLIDE 17
add_heading(17, "矩阵的秩", divider=True)

# ================================================================ SLIDE 18
add_heading(18, "线性无关与矩阵的可逆性")
add_bullet(doc, "前面介绍了一个用于检验向量组是否线性无关的算法，其中包括构造矩阵并进行行化简。")
add_bullet(doc, "在某个例子中，可以观察到行化简后的矩阵看起来是可逆的（非奇异的）。")
add_bullet(doc, "这两者之间是否存在联系？可逆矩阵定理（《交互式线性代数：诺丁汉大学版》）"
                "以及其他文献中关于方阵可逆性的各种等价表述，给出了肯定的回答。")
add_bullet(doc, "下面，我们将从代数角度探究其中的原因。")

# ================================================================ SLIDE 19
add_heading(19, "行阶梯形与主元")
p = para(doc, "在此之前，我们先引入以下概念。")
p.paragraph_format.keep_with_next = True
add_box("定义", [
    ("p", "称矩阵处于行阶梯形（row echelon form），如果："),
    ("bullets", [
        "所有全零行都位于矩阵的底部。",
        "某行第一个非零元素位于其上一行第一个非零元素的右侧。",
        "在某行第一个非零元素的下方，所有元素都为零。",
    ]),
], color=HEADER_BLUE)
para(doc, "注：英语中的“echelon”可以指层级或阶梯。正如接下来会看到的，"
          "行阶梯形具有类似阶梯的外观。")

# ================================================================ SLIDE 20
add_heading(20, "行阶梯形与主元")
add_box("定义", [
    ("p", "主元（pivot）是行阶梯形矩阵中某一行的第一个非零元素。"),
], color=HEADER_BLUE)
p = para(doc, "图示：")
p.paragraph_format.keep_with_next = True
add_box("例", [
    ("matrix", [["p", "*", "*", "*", "*"],
                ["0", "p", "*", "*", "*"],
                ["0", "0", "0", "p", "*"],
                ["0", "0", "0", "0", "0"]], None),
    ("p", "$*$ = 任意数；$p$ = 任意非零数（主元）。"),
], color=TEAL)

# ================================================================ SLIDE 21
add_heading(21, "简化行阶梯形")
add_box("定义", [
    ("p", "称矩阵处于简化行阶梯形（reduced row echelon form），"
          "如果它处于行阶梯形，并且还满足："),
    ("bullets", [
        "每个主元都等于 $1$。",
        "每个主元都是其所在列中唯一的非零元素。",
    ]),
], color=HEADER_BLUE)
add_box("例", [
    ("matrix", [[1, 0, "*", 0, "*"],
                [0, 1, "*", 0, "*"],
                [0, 0, 0, 1, "*"],
                [0, 0, 0, 0, 0]], None),
    ("p", "$*$ = 任意数；$1$ = 主元（原幻灯片中以红色标出）。"),
], color=TEAL)

# ================================================================ SLIDE 22
add_heading(22, "秩")
add_box("定义", [
    ("p", "设 $A$ 为 $m × n$ 矩阵，$E$ 为其经行化简后得到的阶梯形。"
          "$A$ 的秩（rank）定义为"),
    ("center", "$rank(A)$ = 主元个数"),
    ("center", "= $E$ 中非零行的行数。"),
], color=HEADER_BLUE)
add_box("例", [
    ("p", "回顾之前的矩阵 $A$："),
    ("matrix", [[1, 1, 3], [1, -1, 1], [-2, 2, 4]], None),
    ("arrow", "行化简　⟶"),
    ("matrix", [[1, 0, 0], [0, 1, 0], [0, 0, 1]], None),
    ("p", "在此例中，$rank(A) = 3$。"),
], color=TEAL)

# ================================================================ SLIDE 23
add_heading(23, "秩与子式")
add_box("定义", [
    ("p", "$rank(A)$ = $A$ 的最大非零子式的大小。"),
], color=HEADER_BLUE)
add_box("例", [
    ("p", "$rank(A) = 2$，其中"),
    ("matrix", [[1, -1, -2], [-1, 1, 0]], None),
    ("p", "在其某个子矩阵上，行列式非零。例如，取子矩阵"),
    ("matrix", [[-1, -2], [1, 0]], None),
    ("p", "则 $det(B) = 2 ≠ 0$。"),
], color=TEAL)

# ================================================================ SLIDE 24
add_heading(24, "矩阵的秩与可逆性")
p = para(doc, "回顾：可逆（非奇异）方阵的行列式非零。")
p.paragraph_format.keep_with_next = True
add_box("定理（可逆矩阵定理的一部分）", [
    ("p", "设 $A$ 为 $n × n$ 方阵。以下陈述相互等价："),
    ("bullets", [
        "$A$ 可逆。",
        "$det(A) ≠ 0$。",
        "$rank(A) = n$。",
        "$A$ 有 $n$ 个主元。",
        "$A$ 的列向量线性无关。",
    ]),
], color=HEADER_BLUE)

# ================================================================ SLIDE 25
add_heading(25, "秩与线性相关性")
add_box("例", [
    ("p", "考虑以下矩阵 $A$ 及其行阶梯形 $E$："),
    ("matrix", [[1, 2, 0], [2, 1, 2], [3, 3, 2]], None),
    ("arrow", "行化简　⟶"),
    ("matrix", [[1, 0, "4/3"], [0, 1, "-2/3"], [0, 0, 0]], None),
    ("p", "计算 $det(A) = 0$ 是可以做到的（但对大型方阵来说代价高昂）。"
          "不过，很容易验证其行阶梯形满足 $det(E) = 0$："
          "只需沿其全为零的最后一行作拉普拉斯展开。其列向量组线性相关。"),
], color=TEAL)

# ================================================================ SLIDE 26
add_heading(26, "行化简")
add_box("定理", [
    ("p", "每个矩阵都行等价于唯一一个处于简化行阶梯形的矩阵。"),
], color=HEADER_BLUE)
para(doc, "注：该定理意味着，总可以把一个矩阵行化简为（至少）一个简化行阶梯形。")
para(doc, "小知识：行化简算法通常称为高斯消元法（Gaussian elimination），"
          "但该方法的某个变体在 C. F. Gauss 之前就已出现。"
          "早在公元前 1 世纪以前，它就出现在中国典籍《九章算术》中。")
para(doc, "接下来的两张幻灯片将展示该算法的工作方式。")

# ================================================================ SLIDE 27
add_heading(27, "高斯消元法（图示）")
p = para(doc, "以下用 $4 × 4$ 矩阵示意算法，$*$ 表示任意数。")
p.paragraph_format.keep_with_next = True
add_grid([
    ("① 在此处得到 $1$", [["*", "*", "*", "*"], ["*", "*", "*", "*"],
                          ["*", "*", "*", "*"], ["*", "*", "*", "*"]]),
    ("② 向下清零", [[1, "*", "*", "*"], ["*", "*", "*", "*"],
                    ["*", "*", "*", "*"], ["*", "*", "*", "*"]]),
    ("③ 在此处得到 $1$", [[1, "*", "*", "*"], [0, "*", "*", "*"],
                          [0, "*", "*", "*"], [0, "*", "*", "*"]]),
    ("④ 向下清零", [[1, "*", "*", "*"], [0, 1, "*", "*"],
                    [0, "*", "*", "*"], [0, "*", "*", "*"]]),
    ("⑤（这些项可能已经为零）", [[1, "*", "*", "*"], [0, 1, "*", "*"],
                                [0, 0, 0, "*"], [0, 0, 0, "*"]]),
    ("⑥ 在此处得到 $1$", [[1, "*", "*", "*"], [0, 1, "*", "*"],
                          [0, 0, 0, "*"], [0, 0, 0, "*"]]),
], cols=3)

# ================================================================ SLIDE 28
add_heading(28, "高斯消元法（图示）")
p = para(doc, "接着上页：")
p.paragraph_format.keep_with_next = True
add_grid([
    ("向下清零", [[1, "*", "*", "*"], [0, 1, "*", "*"],
                 [0, 0, 0, "*"], [0, 0, 0, "*"]]),
    ("矩阵已处于行阶梯形（REF）", [[1, "*", "*", "*"], [0, 1, "*", "*"],
                                   [0, 0, 0, 1], [0, 0, 0, 0]]),
    ("向上清零", [[1, "*", "*", "*"], [0, 1, "*", "*"],
                  [0, 0, 0, 1], [0, 0, 0, 0]]),
    ("向上清零", [[1, "*", "*", 0], [0, 1, "*", 0],
                  [0, 0, 0, 1], [0, 0, 0, 0]]),
    ("矩阵已处于简化行阶梯形（RREF）", [[1, 0, "*", 0], [0, 1, "*", 0],
                                       [0, 0, 0, 1], [0, 0, 0, 0]]),
], cols=3)

# ================================================================ SLIDE 29
add_heading(29, "总结与下一讲")
add_box("总结", [
    ("bullets", ["线性无关", "矩阵的秩"]),
], color=HEADER_BLUE)
add_box("下一讲", [
    ("p", "我们将学习线性方程组。"),
], color=MAGENTA)

doc.save(OUT)
print("saved:", OUT)
