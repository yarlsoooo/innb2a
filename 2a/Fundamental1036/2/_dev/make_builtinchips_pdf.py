# -*- coding: utf-8 -*-
"""Convert builtInChips说明.md into a styled DOCX (for PDF export)."""
import os
import re
import sys

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD_PATH = os.path.join(ROOT, "builtInChips说明.md")
DOCX_PATH = os.path.join(ROOT, "_dev", "builtInChips说明.docx")

EA_FONT = "微软雅黑"
LATIN_FONT = "Calibri"
CODE_FONT = "Consolas"
ACCENT = RGBColor(0x1F, 0x4E, 0x79)
ACCENT2 = RGBColor(0x2E, 0x74, 0xB5)
TITLE_COLOR = RGBColor(0x1F, 0x38, 0x64)
CODE_COLOR = RGBColor(0xA3, 0x15, 0x15)
GRAY = RGBColor(0x59, 0x59, 0x59)

CJK_RE = re.compile(r"[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]")


# ---------------------------------------------------------------- font helpers
def _rfonts(el, latin: str, ea: str) -> None:
    rpr = el.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rfonts.get(qn(attr)) is not None:
            del rfonts.attrib[qn(attr)]
    rfonts.set(qn("w:ascii"), latin)
    rfonts.set(qn("w:hAnsi"), latin)
    rfonts.set(qn("w:eastAsia"), ea)
    rfonts.set(qn("w:cs"), latin)


def style_fonts(style, size=None, bold=None, color=None, italic=None):
    _rfonts(style.element, LATIN_FONT, EA_FONT)
    if size is not None:
        style.font.size = Pt(size)
    if bold is not None:
        style.font.bold = bold
    if color is not None:
        style.font.color.rgb = color
    if italic is not None:
        style.font.italic = italic


def run_fonts(run, size=None, bold=None, color=None, italic=None,
              latin=LATIN_FONT, ea=EA_FONT):
    _rfonts(run._element, latin, ea)
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color
    if italic is not None:
        run.font.italic = italic


def add_bottom_border(paragraph, color="2E74B5", size=8, space=2):
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), str(space))
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    ppr.append(pbdr)


def shade_cell(cell, hex_fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcpr.append(shd)


def set_table_borders(table, color="BFBFBF", size=4):
    tblpr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(size))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)
        borders.append(el)
    look = tblpr.find(qn("w:tblLook"))
    if look is not None:
        look.addprevious(borders)
    else:
        tblpr.append(borders)


def repeat_header(row):
    trpr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trpr.append(el)


def add_field(paragraph, instr, size=8.5, color=GRAY):
    for kind, text in (("begin", None), ("instr", instr), ("end", None)):
        run = paragraph.add_run()
        run_fonts(run, size=size, color=color)
        if kind == "instr":
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = f" {text} "
        else:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), kind)
        run._r.append(el)


# ------------------------------------------------------------- inline markdown
INLINE_RE = re.compile(r"(\*\*.+?\*\*|`[^`]+`)")


def add_inline(paragraph, text, size=10.5, bold=False, color=None, italic=False):
    for part in INLINE_RE.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            run = paragraph.add_run(part[2:-2])
            run_fonts(run, size=size, bold=True, color=color, italic=italic)
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            run = paragraph.add_run(part[1:-1])
            run_fonts(run, size=size - 1.0, color=CODE_COLOR, italic=False,
                      latin=CODE_FONT, ea=EA_FONT)
        else:
            run = paragraph.add_run(part)
            run_fonts(run, size=size, bold=bold, color=color, italic=italic)


def join_plain(lines):
    out = ""
    for line in lines:
        if not out:
            out = line
        elif CJK_RE.search(out[-1]) or CJK_RE.search(line[0]):
            out += line
        else:
            out += " " + line
    return out


# ------------------------------------------------------------------- document
def configure_styles(doc):
    normal = doc.styles["Normal"]
    style_fonts(normal, size=10.5)
    pf = normal.paragraph_format
    pf.line_spacing = 1.3
    pf.space_before = Pt(0)
    pf.space_after = Pt(4)
    pf.widow_control = True

    title = doc.styles["Title"]
    style_fonts(title, size=21, bold=True, color=TITLE_COLOR)
    title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_before = Pt(0)
    title.paragraph_format.space_after = Pt(4)
    title.paragraph_format.line_spacing = 1.1

    h1 = doc.styles["Heading 1"]
    style_fonts(h1, size=14, bold=True, color=ACCENT)
    h1.paragraph_format.space_before = Pt(16)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.line_spacing = 1.15
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    style_fonts(h2, size=11.5, bold=True, color=ACCENT2)
    h2.paragraph_format.space_before = Pt(10)
    h2.paragraph_format.space_after = Pt(2)
    h2.paragraph_format.line_spacing = 1.15
    h2.paragraph_format.keep_with_next = True

    bullet = doc.styles["List Bullet"]
    style_fonts(bullet, size=10.5)
    bullet.paragraph_format.space_before = Pt(0)
    bullet.paragraph_format.space_after = Pt(1.5)
    bullet.paragraph_format.line_spacing = 1.25

    number = doc.styles["List Number"]
    style_fonts(number, size=10.5)
    number.paragraph_format.space_before = Pt(0)
    number.paragraph_format.space_after = Pt(2)
    number.paragraph_format.line_spacing = 1.25


def configure_page(doc):
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.1)
    section.bottom_margin = Cm(1.9)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)
    section.header_distance = Cm(1.1)
    section.footer_distance = Cm(1.0)

    header_p = section.header.paragraphs[0]
    header_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = header_p.add_run("builtInChips 标准芯片说明")
    run_fonts(run, size=8, color=RGBColor(0x8C, 0x8C, 0x8C))
    add_bottom_border(header_p, color="D9D9D9", size=4, space=1)

    footer_p = section.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer_p.add_run("第 ")
    run_fonts(run, size=8.5, color=GRAY)
    add_field(footer_p, "PAGE")
    run = footer_p.add_run(" 页")
    run_fonts(run, size=8.5, color=GRAY)


def add_table(doc, rows):
    header, body = rows[0], rows[1:]
    table = doc.add_table(rows=1 + len(body), cols=len(header))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table)

    widths = [Cm(3.4), Cm(12.8)]
    for idx in range(len(header)):
        table.columns[idx].width = widths[idx]
    total = sum(int(w.twips) for w in widths)
    tblw = table._tbl.tblPr.find(qn("w:tblW"))
    if tblw is not None:
        tblw.set(qn("w:w"), str(total))
        tblw.set(qn("w:type"), "dxa")

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            cell.width = widths[idx]

    for idx, text in enumerate(header):
        cell = table.rows[0].cells[idx]
        shade_cell(cell, "1F4E79")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        add_inline(p, text, size=10, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
    repeat_header(table.rows[0])

    for r, row_data in enumerate(body):
        for c, text in enumerate(row_data):
            cell = table.rows[r + 1].cells[c]
            if r % 2 == 1:
                shade_cell(cell, "F2F7FB")
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(2.5)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.2
            if c == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(p, text, size=9.5)
    return table


def build():
    with open(MD_PATH, encoding="utf-8") as fh:
        lines = fh.read().splitlines()

    doc = Document()
    configure_styles(doc)
    configure_page(doc)
    doc.core_properties.title = "builtInChips 标准芯片说明（通俗版）"
    doc.core_properties.subject = "COMP1036 builtInChips 芯片说明"
    doc.core_properties.language = "zh-CN"

    para_buf = []
    i = 0
    table_rows = []

    def flush_para():
        nonlocal para_buf
        if para_buf:
            p = doc.add_paragraph()
            add_inline(p, join_plain(para_buf))
            para_buf = []

    def flush_table():
        nonlocal table_rows
        if table_rows:
            add_table(doc, table_rows)
            doc.add_paragraph().paragraph_format.space_after = Pt(0)
            table_rows = []

    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()

        # table block
        if stripped.startswith("|"):
            flush_para()
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                table_rows.append(cells)
            i += 1
            continue
        flush_table()

        if not stripped:
            flush_para()
            i += 1
            continue

        if stripped == "---":
            flush_para()
            i += 1
            continue

        m = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if m:
            flush_para()
            level, text = len(m.group(1)), m.group(2)
            if level == 1:
                p = doc.add_paragraph(style="Title")
                add_inline(p, text, size=21, bold=True, color=TITLE_COLOR)
                add_bottom_border(p, color="1F4E79", size=12, space=6)
                doc.add_paragraph().paragraph_format.space_after = Pt(0)
            elif level == 2:
                p = doc.add_paragraph(style="Heading 1")
                add_inline(p, text, size=14, bold=True, color=ACCENT)
                add_bottom_border(p, color="9DC3E6", size=6, space=2)
            else:
                p = doc.add_paragraph(style="Heading 2")
                add_inline(p, text, size=11.5, bold=True, color=ACCENT2)
            i += 1
            continue

        if stripped.startswith(">"):
            flush_para()
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(6)
            add_inline(p, stripped.lstrip(">").strip(), size=10, color=GRAY, italic=True)
            i += 1
            continue

        m = re.match(r"^-\s+(.*)$", stripped)
        if m:
            flush_para()
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, m.group(1))
            i += 1
            continue

        m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m:
            flush_para()
            p = doc.add_paragraph(style="List Number")
            add_inline(p, m.group(1))
            i += 1
            continue

        para_buf.append(stripped)
        i += 1

    flush_para()
    flush_table()

    os.makedirs(os.path.dirname(DOCX_PATH), exist_ok=True)
    doc.save(DOCX_PATH)
    print("saved", DOCX_PATH)


if __name__ == "__main__":
    build()
