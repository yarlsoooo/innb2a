# -*- coding: utf-8 -*-
"""Build a Chinese translation of COMP1048 LSDBI_014 Python & Flask slides."""
import re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn

W, H = 13.333, 7.5
INK = "23373B"
NAVY = "10263B"
ORANGE = "EB811B"
PAPER = "FAFAFA"
CODEBG = "F1F3F5"
MUTED = "A6AEAF"
LINK = "B23A6B"
SANS = "Microsoft YaHei"
MONO = "Consolas"

C_PLAIN = "23373B"
C_KEY = "1F4E9C"
C_BUILTIN = "0B6E99"
C_COMMENT = "5F8A6E"
C_STRING = "B4562F"
C_NUMBER = "D2691E"
C_TAG = "0B6E99"
C_JINJA = "1F4E9C"

KEYWORDS = {
    "from", "import", "def", "return", "if", "elif", "else", "for", "in",
    "while", "class", "None", "True", "False", "and", "or", "not", "is",
    "pass", "as", "with", "global", "try", "except", "finally", "raise",
    "lambda", "yield", "break", "continue",
}
BUILTINS = {
    "print", "str", "int", "len", "range", "dict", "list", "open", "self",
    "float", "bool", "enumerate", "type", "capitalize", "get", "getlist",
    "items", "capitalize",
}


def OxmlElement(tag):
    return parse_xml("<%s %s/>" % (tag, nsdecls("a")))


def rgb(s):
    return RGBColor.from_string(s)


def set_font(run, size, color, bold=False, mono=False, italic=False):
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = rgb(color)
    f.name = MONO if mono else SANS
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = OxmlElement(tag)
            rPr.append(el)
        el.set("typeface", SANS if tag == "a:ea" else MONO)


def add_tb(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP, wrap=True):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    tf.auto_size = None
    return tf


def strip_style(sp):
    el = sp._element
    st = el.find(qn("p:style"))
    if st is not None:
        el.remove(st)


def add_rect(slide, x, y, w, h, fill, line=None, lw=0.75):
    sp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    strip_style(sp)
    sp.shadow.inherit = False
    sp.fill.solid()
    sp.fill.fore_color.rgb = rgb(fill)
    if line:
        sp.line.color.rgb = rgb(line)
        sp.line.width = Pt(lw)
    else:
        sp.line.fill.background()
    return sp


def new_slide(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = s.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = rgb(PAPER)
    return s


def set_bullet(p, level, size):
    pPr = p._p.get_or_add_pPr()
    marL = {0: 0.32, 1: 0.86, 2: 1.40}[level]
    indent = {0: -0.22, 1: -0.20, 2: -0.20}[level]
    pPr.set("marL", str(int(Inches(marL))))
    pPr.set("indent", str(int(Inches(indent))))
    buClr = OxmlElement("a:buClr")
    clr = OxmlElement("a:srgbClr")
    clr.set("val", "4A6468")
    buClr.append(clr)
    buSz = OxmlElement("a:buSzPct")
    buSz.set("val", "72000" if level == 0 else "62000")
    buFont = OxmlElement("a:buFont")
    buFont.set("typeface", "Arial")
    buChar = OxmlElement("a:buChar")
    buChar.set("char", "\u2022")
    for el in (buClr, buSz, buFont, buChar):
        pPr.append(el)


def set_bu_none(p):
    pPr = p._p.get_or_add_pPr()
    pPr.set("marL", "0")
    pPr.set("indent", "0")
    pPr.append(OxmlElement("a:buNone"))


INLINE_RE = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`|\[([^\]]+)\]\(([^)]+)\)")


def add_inline(p, text, size, base_color=INK):
    pos = 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            r = p.add_run()
            r.text = text[pos:m.start()]
            set_font(r, size, base_color)
        if m.group(1) is not None:
            r = p.add_run()
            r.text = m.group(1)
            set_font(r, size, base_color, bold=True)
        elif m.group(2) is not None:
            r = p.add_run()
            r.text = m.group(2)
            set_font(r, max(size - 1.5, 9), C_BUILTIN, mono=True)
        else:
            r = p.add_run()
            r.text = m.group(3)
            set_font(r, size, LINK)
            r.font.underline = False
            if m.group(4):
                r.hyperlink.address = m.group(4)
        pos = m.end()
    if pos < len(text):
        r = p.add_run()
        r.text = text[pos:]
        set_font(r, size, base_color)


PY_TOK = re.compile(
    r'("[^"\n]*"|\'[^\'\n]*\')'
    r"|(\b\d+(?:\.\d+)?\b)"
    r"|(@[A-Za-z_][\w.]*)"
    r"|([A-Za-z_]\w*)"
    r"|(\s+)"
    r"|(.)",
    re.S,
)

HTML_TOK = re.compile(
    r"(<!--.*?-->)"
    r"|(\{%.*?%\}|\{\{.*?\}\})"
    r"|(<[^>]*>)"
    r"|(\"[^\"]*\"|'[^']*')"
    r"|(\s+)"
    r"|(.)",
    re.S,
)


def tokenize(text, lang):
    out = []
    if lang == "html":
        for m in HTML_TOK.finditer(text):
            if m.group(1):
                out.append((m.group(1), C_COMMENT, False))
            elif m.group(2):
                out.append((m.group(2), C_JINJA, False))
            elif m.group(3):
                out.append((m.group(3), C_TAG, False))
            elif m.group(4):
                out.append((m.group(4), C_STRING, False))
            else:
                out.append((m.group(0), C_PLAIN, False))
        return out
    for m in PY_TOK.finditer(text):
        if m.group(1):
            out.append((m.group(1), C_STRING, False))
        elif m.group(2):
            out.append((m.group(2), C_NUMBER, False))
        elif m.group(3):
            out.append((m.group(3), C_KEY, True))
        elif m.group(4):
            w = m.group(4)
            if w in KEYWORDS:
                out.append((w, C_KEY, True))
            elif w in BUILTINS:
                out.append((w, C_BUILTIN, False))
            else:
                out.append((w, C_PLAIN, False))
        else:
            out.append((m.group(0), C_PLAIN, False))
    return out


def split_comment(line):
    q = None
    for i, ch in enumerate(line):
        if q:
            if ch == q:
                q = None
        elif ch in "\"'":
            q = ch
        elif ch == "#":
            return line[:i], line[i:]
    return line, ""


def render_bullets(slide, blk):
    size = blk.get("size", 16)
    tf = add_tb(slide, blk["x"], blk["y"], blk["w"],
                blk.get("h", H - blk["y"] - 0.42))
    first = True
    for lvl, text in blk["items"]:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.line_spacing = blk.get("ls", 1.30)
        p.space_before = Pt(blk.get("sb", 0))
        p.space_after = Pt(blk.get("sa", 7))
        if lvl >= 0:
            set_bullet(p, lvl, size)
        else:
            set_bu_none(p)
        add_inline(p, text, size)


def render_text(slide, blk):
    tf = add_tb(slide, blk["x"], blk["y"], blk["w"], blk.get("h", 0.4))
    p = tf.paragraphs[0]
    p.line_spacing = 1.15
    add_inline(p, blk["text"], blk.get("size", 15))


def render_label(slide, blk):
    tf = add_tb(slide, blk["x"], blk["y"], blk["w"], 0.32)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = blk["text"]
    set_font(r, blk.get("size", 13), INK, bold=blk.get("bold", False))


def render_code(slide, blk):
    lines = blk["lines"]
    size = blk.get("size", 12)
    lang = blk.get("lang", "py")
    pad = blk.get("pad", 0.15)
    lh = size * 1.34 / 72.0
    h = blk.get("h") or (len(lines) * lh + 2 * pad)
    add_rect(slide, blk["x"], blk["y"], blk["w"], h, CODEBG)
    tf = add_tb(slide, blk["x"] + 0.13, blk["y"] + pad - 0.03,
                blk["w"] - 0.26, h - 2 * pad + 0.06, wrap=False)
    pairs = [split_comment(l) for l in lines]
    col = 0
    for code, com in pairs:
        if com:
            col = max(col, len(code.rstrip()) + 2)
    for i, (code, com) in enumerate(pairs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = Pt(size * 1.34)
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        set_bu_none(p)
        code_r = code if (not com or not code.strip()) else code.rstrip()
        if com and code_r.strip():
            code_r = code_r + " " * max(2, col - len(code_r))
        for txt, color, bold in tokenize(code_r, lang):
            r = p.add_run()
            r.text = txt
            set_font(r, size, color, bold=bold, mono=True)
        if com:
            r = p.add_run()
            r.text = com
            set_font(r, size, C_COMMENT, mono=True)


def draw_title(slide, spec):
    tf = add_tb(slide, 0.78, 2.28, 11.6, 0.9)
    p = tf.paragraphs[0]
    add_inline(p, "**" + spec["title"] + "**", 40)
    for r in p.runs:
        set_font(r, 40, NAVY, bold=True)
    tf = add_tb(slide, 0.78, 3.12, 11.6, 0.45)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = spec["subtitle"]
    set_font(r, 19, INK)
    add_rect(slide, 0.78, 3.78, 11.75, 0.035, ORANGE)
    tf = add_tb(slide, 0.78, 4.42, 11.6, 0.4)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = spec["authors"]
    set_font(r, 14, INK)


def draw_section(slide, spec):
    tf = add_tb(slide, 3.70, 2.98, 9.0, 0.6)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = spec["title"]
    set_font(r, 30, NAVY)
    add_rect(slide, 3.72, 3.66, 0.62, 0.04, ORANGE)
    add_rect(slide, 4.34, 3.678, 5.35, 0.014, "D8DDE0")


def page_num(slide, n):
    tf = add_tb(slide, 11.75, 7.00, 1.2, 0.32)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    r = p.add_run()
    r.text = str(n)
    set_font(r, 10, MUTED)


def arrow(slide, x1, y1, x2, y2, dashed=False):
    from pptx.enum.shapes import MSO_CONNECTOR
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                    Inches(x2), Inches(y2))
    strip_style(ln)
    ln.line.color.rgb = rgb("8E96B3")
    ln.line.width = Pt(1.0)
    lnPr = ln.line._get_or_add_ln()
    tail = OxmlElement("a:tailEnd")
    tail.set("type", "triangle")
    tail.set("w", "med")
    tail.set("len", "med")
    lnPr.append(tail)
    if dashed:
        dash = OxmlElement("a:prstDash")
        dash.set("val", "dash")
        lnPr.insert(0, dash)


def draw_diagram(slide):
    bx = [1.35, 5.15, 8.95]
    bw, bh = 2.35, 0.62
    top_y, bot_y = 1.85, 5.75
    labels = ["客户端", "服务器", "数据库"]
    for i in range(3):
        for y in (top_y, bot_y):
            sp = add_rect(slide, bx[i], y, bw, bh, "E4E7F7", "AEB4CC", 0.75)
            tf = sp.text_frame
            tf.word_wrap = True
            tf.margin_left = 0
            tf.margin_right = 0
            tf.margin_top = 0
            tf.margin_bottom = 0
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run()
            r.text = labels[i]
            set_font(r, 12, INK)
    cx = [bx[i] + bw / 2 for i in range(3)]
    for i in range(3):
        from pptx.enum.shapes import MSO_CONNECTOR
        ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(cx[i]),
                                        Inches(top_y + bh), Inches(cx[i]),
                                        Inches(bot_y))
        strip_style(ln)
        ln.line.color.rgb = rgb("C3C9DA")
        ln.line.width = Pt(0.75)

    def hlabel(x1, x2, y, text, dashed=False, above=True):
        arrow(slide, x1, y, x2, y, dashed)
        mid = (x1 + x2) / 2
        tw = 1.6
        tf = add_tb(slide, mid - tw / 2, y - 0.36 if above else y + 0.04, tw, 0.32)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = text
        set_font(r, 10.5, INK)

    hlabel(cx[0], cx[1], 2.95, "HTTP 请求")
    hlabel(cx[1], cx[2], 3.62, "SQL 查询")
    hlabel(cx[2], cx[1], 4.18, "结果", dashed=True)
    hlabel(cx[1], cx[0], 4.95, "HTTP 响应", dashed=True)


# --------------------------------------------------------------------------
# Code samples
# --------------------------------------------------------------------------
CODE_VARS = r'''
x = 1                   # 整数
y = 2.8                 # 浮点数
z = True                # 布尔值
n = None                # 空值（无值）
name = "John"           # 字符串
# 列表（可变）
fruits = ["apple", "banana", "cherry"]
# 元组（不可变）
numbers = (1, 2, 3)
# 字典
population = {
    "UK": 66.65,
    "China": 1439.73
}
'''.strip("\n").split("\n")

CODE_COND = r'''
x = 2
if x < 0:
    print("x is negative")
elif x == 0:
    print("x is zero")
else:
    print("x is positive")
'''.strip("\n").split("\n")

CODE_FOR = r'''
fruits = ["apple", "banana", "cherry"]

for x in fruits:
    print(x)
'''.strip("\n").split("\n")

CODE_WHILE = r'''
x = 0
while x < 6:
    print(x)
    # x = x + 1 的简写
    x += 1
'''.strip("\n").split("\n")

CODE_FUNC = r'''
def square(x):
    return x * x

def say_hello(name):
    print("Hello " + name)

print(square(4))
say_hello("John")
'''.strip("\n").split("\n")

CODE_IMPORT = r'''
import math
from math import sqrt
# 这里我们使用了 math 模块中的
# 平方根函数

# 我们使用模块名来访问函数（math.sqrt）
print(math.sqrt(4))

# 而这里我们可以直接使用函数名，
# 因为我们已经显式地导入了它
print(sqrt(4))
'''.strip("\n").split("\n")

CODE_HELLO = r'''
from flask import Flask        # 导入 Flask 类
app = Flask(__name__)          # 创建 Flask 类的实例

@app.route("/")                # 将 hello() 函数绑定到 / URL
def hello():                   # 定义 hello() 函数
    return "Hello World!"      # 返回字符串 "Hello World!"

if __name__ == "__main__":     # 应用程序的主入口
    app.run(port=5000,         # 在 5000 端口运行应用
                 debug=True)   # 启用调试
'''.strip("\n").split("\n")

CODE_ROUTE = r'''
@app.route("/hello")
def hello():
    return "Hello World!"
'''.strip("\n").split("\n")

CODE_URLVAR = r'''
from flask import Flask
app = Flask(__name__)

@app.route("/hello/<name>")
def hello(name):
    if name == "John":
        return "Hello John!"
    else:
        return "Hello Stranger!"

@app.route("/square/<int:x>")
def square(x):
    return str(x * x)
'''.strip("\n").split("\n")

CODE_METHOD_EX = r'''
# 在使用 request 对象之前，需要先导入它
from flask import Flask, request

# __name__ 是一个特殊变量，表示模块的名称
app = Flask(__name__)

# 该路由将同时响应 GET 和 POST 请求
@app.route("/hello", methods=["GET", "POST"])
def hello():
    # 判断请求方法
    if request.method == "GET":
        return "Hello GET!"
    elif request.method == "POST":
        # 处理 POST 请求——例如表单提交
        return "Hello POST!"
'''.strip("\n").split("\n")

CODE_FORM_HTML = r'''
<form
     action="/hello"
     method="POST"
>
<input
     type="text"
     name="uName"
     placeholder="Enter your name"
/>
<input
     type="submit"
     value="Submit"
/>
</form>
'''.strip("\n").split("\n")

CODE_FORM_PY = r'''
from flask import Flask, request
app = Flask(__name__)

@app.route("/hello", methods=["POST"])
def hello():
    # 从表单中获取 uName
    uname = request.form.get("uName")
    return "Hello " + uname + "!"
'''.strip("\n").split("\n")

CODE_REDIR = r'''
# 注意：需要导入 redirect 和 abort 函数
from flask import Flask, redirect, url_for, abort
app = Flask(__name__)

@app.route("/hello/")
def hello():
    return "Hello World!"

# 重定向到 hello() 函数
@app.route("/redirect/")
def redirect_to_hello():
    return redirect(url_for("hello"))

# 以 404 错误中止
@app.route("/abort/")
def abort_404():
    abort(404)
'''.strip("\n").split("\n")

CODE_TMPL_PY = r'''
from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route("/hello/<name>")
def hello(name):
    # 将名字的首字母大写
    cname = name.capitalize()
    # 将名字传给模板
    return render_template(
         "hello.html", name=cname)
'''.strip("\n").split("\n")

CODE_TMPL_HTML = r'''
<!DOCTYPE html>
<html>
    <head>
          <title>Hello {{ name }}</title>
    </head>
    <body>
          <h1>Hello {{ name }}!</h1>
    </body>
</html>
'''.strip("\n").split("\n")

CODE_IF = r'''
<!-- 如果 name 已定义 -->
{% if name %}
    {% if name == "John" %}
        <p>Hello John!</p>
    {% elif name == "Jane" %}
        <p>Hello Jane!</p>
    {% else %}
       <p>Hello {{ name }}!</p>
    {% endif %}
{% else %}
    <!-- name 未定义 -->
    <p>Hello Stranger!</p>
{% endif %}
'''.strip("\n").split("\n")

CODE_FOR_LIST = r'''
<ul>
{% for name in names %}
    <li>{{ name }}</li>
{% endfor %}
</ul>
'''.strip("\n").split("\n")

CODE_FOR_DICT = r'''
<ul>
{% for name, age in people.items() %}
    <li>
        {{ name }} is {{ age }} years old
    </li>
{% endfor %}
</ul>
'''.strip("\n").split("\n")

CODE_BASE = r'''
<!DOCTYPE html>
<html>
<head>
    <title>
    {% block title %}
    {% endblock %}
    </title>
</head>
<body>
    {% block content %}
    {% endblock %}
</body>
</html>
'''.strip("\n").split("\n")

CODE_CHILD = r'''
{% extends "base.html" %}

{% block title %}
    Hello!
{% endblock %}

{% block content %}
    <p>
        Welcome to my website!
    </p>
{% endblock %}
'''.strip("\n").split("\n")

CODE_FLASH_SETUP = r'''
from flask import Flask, flash, redirect, url_for, render_template, request
app = Flask(__name__)
app.secret_key = 'your_secret_key'        # 替换为你自己的密钥
'''.strip("\n").split("\n")

CODE_FLASH_SEND = r'''
from flask import Flask, flash, redirect, url_for, render_template
app = Flask(__name__)
app.secret_key = 'i-love-dbi'
@app.route('/')
def index():
    flash("Welcome to the site!")          # 发送一条消息
    return redirect(url_for('display'))    # 重定向到显示页面
@app.route('/display')
def display(): return render_template('display.html')
if __name__ == '__main__':
    app.run(debug=True)
'''.strip("\n").split("\n")

CODE_FLASH_SHOW = r'''
<!DOCTYPE html>
<html>
<head> <title>Flash Message Example</title> </head>
<body>
    {% with messages = get_flashed_messages() %}
        {% if messages %}
         <ul>{% for message in messages %}
            <li>{{ message }}</li>
        {% endfor %}</ul>
        {% endif %}
    {% endwith %}
</body>
</html>
'''.strip("\n").split("\n")

CODE_TREE = r'''
├── app.py                      # 主应用程序文件
├── static                      # 静态文件（CSS、JavaScript、图片）
│     └── style.css
├── templates                   # Jinja/HTML 模板
│     ├── base.html             # 基础模板
│     ├── hello.html            # 继承自 base.html 的子模板
│     └── display.html          # 另一个子模板
'''.strip("\n").split("\n")

SLIDES = [
    {"kind": "title", "title": "Python 与 Flask",
     "subtitle": "COMP1048：数据库与接口（2026–2027）",
     "authors": "Matthew Pike 与 Yanwen Mao", "num": 1},

    {"kind": "section", "title": "概述"},

    {"kind": "content", "title": "本节课内容", "num": 2, "blocks": [
        {"t": "bullets", "x": 0.85, "y": 1.35, "w": 11.6, "items": [
            (0, "快速介绍 Python 编程语言。"),
            (1, "我们将把 **Python** 当作工具来使用，而不是本模块的重点。"),
            (0, "概述 Flask Web 框架，具体包括："),
            (1, "如何创建路由（Routes）。"),
            (1, "如何从 Web 表单获取用户输入。"),
            (0, "使用 Jinja 创建 HTML 模板："),
            (1, "创建模板并向模板绑定数据。"),
            (1, "模板继承。"),
        ]}]},

    {"kind": "section", "title": "Web 应用"},

    {"kind": "content", "title": "回顾：客户端—服务器模型", "num": 3,
     "blocks": [{"t": "diagram"}]},

    {"kind": "content", "title": "Web 应用", "num": 4, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.5, "w": 11.9, "items": [
            (0, "Web 应用是一种运行在 Web 服务器上的软件，负责处理客户端（Web 浏览器）的请求。"),
            (0, "Web 应用经常为每个用户生成定制的网页，所用数据取自数据库。"),
            (0, "它们有助于创建动态网页，这些网页能够："),
            (1, "提供个性化的用户体验。"),
            (1, "具备用户身份验证能力。"),
            (1, "处理用户提交的数据（如表单）。"),
            (1, "将数据持久化存储在数据库中。"),
            (1, "与其他 Web 服务（如 API、电子邮件系统等）集成。"),
        ]}]},

    {"kind": "content", "title": "Web 应用框架（WAF）", "num": 5, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.35, "w": 11.9, "items": [
            (0, "Web 应用框架（WAF）是一种旨在支持和简化 Web 应用开发的软件框架，通常提供："),
            (1, "URL 路由"),
            (1, "请求处理"),
            (1, "HTML 模板"),
            (1, "数据库交互"),
            (1, "用户身份验证"),
            (1, "错误管理"),
            (1, "活动日志记录"),
            (0, "一些广泛使用的 WAF 包括："),
            (1, "[Django](https://www.djangoproject.com/)（Python）：[https://www.djangoproject.com/](https://www.djangoproject.com/)"),
            (1, "[Ruby on Rails](https://rubyonrails.org/)（Ruby）：[https://rubyonrails.org/](https://rubyonrails.org/)"),
            (1, "[Laravel](https://laravel.com/)（PHP）：[https://laravel.com/](https://laravel.com/)"),
        ]}]},

    {"kind": "content", "title": "轻量级 WAF：Flask", "num": 6, "blocks": [
        {"t": "text", "x": 0.75, "y": 1.62, "w": 11.9, "size": 15,
         "text": "Flask 是一个用 **Python** 编写的轻量级 WAF，专为简单性和快速部署而设计。"},
        {"t": "label", "x": 0.75, "y": 2.45, "w": 4.0, "text": "优点", "size": 14, "bold": True},
        {"t": "bullets", "x": 0.75, "y": 2.85, "w": 5.3, "size": 15, "items": [
            (0, "极简，容易上手。"),
            (0, "文档完善。"),
            (0, "内置服务器和调试器。"),
            (0, "借助 Jinja 提供强大的模板功能。"),
        ]},
        {"t": "label", "x": 6.85, "y": 2.45, "w": 4.0, "text": "缺点", "size": 14, "bold": True},
        {"t": "bullets", "x": 6.85, "y": 2.85, "w": 5.6, "size": 15, "items": [
            (0, "隐藏的复杂之处可能使调试更困难。"),
            (0, "功能不如其他一些 WAF 完整。"),
        ]}]},

    {"kind": "section", "title": "Python"},

    {"kind": "content", "title": "Python 概述", "num": 7, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.45, "w": 11.9, "items": [
            (0, "Python 是一种广泛使用的通用编程语言。"),
            (0, "它是一种高级语言，以可读性强、易于编写以及拥有全面的标准库而著称。"),
            (0, "作为解释型语言，Python 代码在执行前无需编译。"),
            (0, "它免费、开源，并兼容所有主流操作系统。"),
            (0, "Python 有两个主要分支：Python 2 和 Python 3。"),
            (1, "Python 2 已达到生命周期终点，不再受支持；Python 3 是当前版本，仍在积极维护。"),
            (1, "本模块只使用 Python 3。"),
        ]}]},

    {"kind": "content", "title": "Python：变量与数据类型", "num": 8, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.4, "w": 5.3, "size": 15, "items": [
            (0, "Python 有五种标准数据类型："),
            (1, "数字（Numbers）"),
            (1, "字符串（Strings）"),
            (1, "列表（Lists）"),
            (1, "元组（Tuples）"),
            (1, "字典（Dictionaries）"),
            (0, "Python 是动态类型语言，即变量的类型在运行时才确定。"),
        ]},
        {"t": "code", "x": 6.35, "y": 1.5, "w": 6.35, "size": 11, "lines": CODE_VARS}]},

    {"kind": "content", "title": "Python：条件语句", "num": 9, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.6, "w": 5.4, "size": 15, "items": [
            (0, "Python 使用 **if**、**elif** 和 **else** 进行条件判断。"),
            (0, "代码块通过缩进而非花括号来划分。"),
            (0, "Python 没有 switch 语句。"),
        ]},
        {"t": "code", "x": 6.35, "y": 1.55, "w": 6.3, "size": 12, "lines": CODE_COND}]},

    {"kind": "content", "title": "Python：循环", "num": 10, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.5, "w": 5.2, "size": 15, "items": [
            (0, "Python 使用 **for** 和 **while** 实现循环。"),
            (0, "使用缩进（而非花括号）来定义代码块。"),
            (0, "我们可以用 for 循环遍历列表。"),
        ]},
        {"t": "label", "x": 6.05, "y": 1.42, "w": 6.5, "text": "示例：for 循环"},
        {"t": "code", "x": 6.05, "y": 1.76, "w": 6.5, "size": 12, "lines": CODE_FOR},
        {"t": "label", "x": 6.05, "y": 3.66, "w": 6.5, "text": "示例：while 循环"},
        {"t": "code", "x": 6.05, "y": 4.0, "w": 6.5, "size": 12, "lines": CODE_WHILE}]},

    {"kind": "content", "title": "Python：函数", "num": 11, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.45, "w": 5.4, "size": 15, "items": [
            (0, "Python 使用 **def** 声明函数，后跟函数名和圆括号。"),
            (0, "参数在圆括号内指定。"),
            (0, "冒号（:）引出函数的代码块，代码块必须缩进。"),
            (0, "函数以 return 语句结束并返回一个值；如果没有 return，则返回 **None**。"),
            (1, "**None** 是 Python 的一个特殊值，表示“无值”。"),
        ]},
        {"t": "code", "x": 6.35, "y": 1.55, "w": 6.3, "size": 12, "lines": CODE_FUNC}]},

    {"kind": "content", "title": "Python：导入模块", "num": 12, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.45, "w": 5.35, "size": 15, "items": [
            (0, "**模块**（module）是包含定义和语句的 Python 文件。"),
            (0, "使用 **import** 语句将模块引入程序。"),
            (0, "可以使用 **from** 导入模块中的特定函数。"),
            (0, "Python 内容丰富的标准库提供了大量功能，可增强我们的程序。"),
        ]},
        {"t": "code", "x": 6.3, "y": 1.5, "w": 6.4, "size": 11.5, "lines": CODE_IMPORT}]},

    {"kind": "content", "title": "我们将如何使用 Python", "num": 13, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.5, "w": 11.9, "items": [
            (0, "Python 将作为工具，而不是本模块的核心主题。"),
            (0, "我们将使用 Python 来："),
            (1, "开发 Web 应用。"),
            (1, "与数据库交互。"),
            (0, "深入学习 Python 并不是本模块的目标："),
            (1, "必要的 Python 知识将在学习过程中逐步掌握。"),
            (1, "重点将放在 Web 应用和数据库概念上。"),
            (1, "你的 Python 技能不会被直接考核；但实验课和课程作业都会用到 Python。"),
        ]}]},

    {"kind": "section", "title": "Flask"},

    {"kind": "content", "title": "Flask：Hello World", "num": 14, "blocks": [
        {"t": "code", "x": 0.55, "y": 1.55, "w": 12.2, "size": 12.5, "lines": CODE_HELLO}]},

    {"kind": "content", "title": "Flask：路由", "num": 15, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.45, "w": 5.2, "size": 15, "items": [
            (0, "在 Flask 中，**路由**把 URL 与一个函数关联起来；每当访问该 URL 时就会执行对应的函数。"),
            (0, "**route()** 装饰器用于把函数链接到特定的 URL。"),
            (1, "示例：**hello()** 函数被链接到 **/hello** URL："),
        ]},
        {"t": "code", "x": 6.15, "y": 1.5, "w": 6.5, "size": 12, "lines": CODE_ROUTE},
        {"t": "bullets", "x": 6.15, "y": 2.95, "w": 6.5, "size": 13.5, "items": [
            (0, "`@app.route(\"/hello\")` 指定一条直接路由，只响应确切的 URL **/hello**。"),
            (0, "`@app.route(\"/hello/\")` 是一条隐式路由，会同时匹配 **/hello** 和 **/hello/** 两个 URL。"),
        ]}]},

    {"kind": "content", "title": "Flask：URL 中的变量段", "num": 16, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.45, "w": 5.15, "size": 15, "items": [
            (0, "使用尖括号（**<variable>**）在 URL 中定义变量段。"),
            (0, "URL 中的变量会作为参数传给函数，参数名与函数的参数名一致。"),
            (0, "使用转换器指定变量类型："),
            (1, "**string**（默认）。"),
            (1, "**int**：接受正整数。"),
            (1, "**float**：接受正浮点数。"),
        ]},
        {"t": "code", "x": 6.0, "y": 1.45, "w": 6.7, "size": 11.5, "lines": CODE_URLVAR}]},

    {"kind": "content", "title": "Flask：指定路由方法", "num": 17, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.4, "w": 11.9, "size": 15, "items": [
            (0, "默认情况下，路由会响应 **GET** 请求。"),
            (0, "我们可以通过 methods 参数指定路由将响应的 HTTP 方法："),
            (1, "`@app.route(\"/hello\", methods=[\"GET\", \"POST\"])`"),
            (2, "该路由将同时响应 GET 和 POST 请求。"),
            (1, "`@app.route(\"/hello\", methods=[\"POST\"])`"),
            (2, "该路由只响应 POST 请求。"),
            (2, "如果发起 GET 请求，将返回 **405 Method Not Allowed** 错误。"),
            (0, "当我们需要同时响应 GET 和 POST 请求时，可以使用 **request** 对象判断实际使用的是哪种方法："),
            (1, "`from flask import request`"),
            (1, "`if request.method == \"GET\":`"),
            (1, "`if request.method == \"POST\":`"),
        ]}]},

    {"kind": "content", "title": "Flask：路由方法示例", "num": 18, "blocks": [
        {"t": "code", "x": 0.55, "y": 1.5, "w": 12.2, "size": 12.5, "lines": CODE_METHOD_EX}]},

    {"kind": "content", "title": "Flask：处理表单数据", "num": 19, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.4, "w": 11.9, "size": 15.5, "items": [
            (0, "**数据提交**：表单数据根据表单的 action 和 method 属性发送到服务器。"),
            (0, "**Flask 的 request 对象**："),
            (1, "`request.form`：访问通过 POST 发送的数据（表单提交，数据在请求体中发送）。"),
            (1, "`request.args`：访问通过 GET 发送的查询字符串数据（数据在 URL 中发送）。"),
            (0, "**访问数据**："),
            (1, "POST 使用 `request.form.get(\"field_name\")`，GET 使用 `request.args.get(\"field_name\")`。"),
            (1, "对于多个值（例如复选框），使用 `request.form.getlist(\"field_name\")`。"),
        ]}]},

    {"kind": "content", "title": "Flask：表单示例", "num": 20, "blocks": [
        {"t": "label", "x": 0.55, "y": 1.38, "w": 5.8, "text": "HTML 表单"},
        {"t": "code", "x": 0.55, "y": 1.72, "w": 5.95, "size": 11.5, "lang": "html",
         "lines": CODE_FORM_HTML},
        {"t": "label", "x": 6.9, "y": 1.38, "w": 5.8, "text": "Flask（Python）"},
        {"t": "code", "x": 6.9, "y": 1.72, "w": 5.85, "size": 11.5, "lines": CODE_FORM_PY}]},

    {"kind": "content", "title": "Flask：url_for() 函数", "num": 21, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.45, "w": 11.9, "size": 15.5, "items": [
            (0, "使用 url_for() 为特定函数生成 URL："),
            (1, "`url_for(\"hello\")` 返回 hello() 函数对应的路由。"),
            (0, "**优点**："),
            (1, "使模板具有动态性，路由变化时无需修改 HTML。"),
            (0, "**示例**："),
            (1, "`<form action=\"{{ url_for('hello') }}\" method=\"POST\">`"),
            (1, "`<a href=\"{{ url_for('hello', name='John') }}\">Hello John!</a>`"),
            (0, "使用以下方式访问静态文件（如 CSS、JS、图片）："),
            (1, "`url_for(\"static\", filename=\"style.css\")`"),
        ]}]},

    {"kind": "content", "title": "Flask：重定向与错误处理", "num": 22, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.4, "w": 11.9, "size": 14.5, "items": [
            (0, "**在页面之间导航：**"),
            (1, "我们经常需要把用户导航到不同页面，尤其是在表单提交等操作之后。"),
            (1, "Flask 的 **redirect()** 函数可实现这一功能："),
            (2, "使用 `from flask import redirect` 导入。"),
            (2, "使用 `return redirect(url_for(\"hello\"))` 重定向到其他端点，其中 **\"hello\"** 是端点名称。"),
            (0, "**处理错误：**"),
            (1, "处理错误至关重要，尤其是在访问不存在的页面等场景中。"),
            (1, "Flask 为此提供了 **abort()** 函数："),
            (2, "使用 `from flask import abort` 导入。"),
            (2, "调用 `abort(404)` 发送 404 Not Found 错误，或针对不同的错误使用其他合适的 HTTP 状态码。"),
        ]}]},

    {"kind": "content", "title": "Flask：重定向与中止示例", "num": 23, "blocks": [
        {"t": "code", "x": 0.55, "y": 1.45, "w": 12.2, "size": 12, "lines": CODE_REDIR}]},

    {"kind": "section", "title": "使用模板生成动态内容"},

    {"kind": "content", "title": "Flask：使用 Jinja 进行 HTML 模板化", "num": 24, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.4, "w": 11.9, "size": 14.5, "items": [
            (0, "**Jinja 模板引擎：**"),
            (1, "Flask 使用 Jinja 模板引擎进行动态 HTML 渲染。"),
            (2, "[https://jinja.palletsprojects.com/](https://jinja.palletsprojects.com/)"),
            (0, "**模板的优点：**"),
            (1, "简化代码复用，提高可维护性。"),
            (1, "支持动态传递数据，构建可交互、响应式的网页。"),
            (0, "**存储与渲染模板：**"),
            (1, "模板存放在 templates 文件夹中。"),
            (1, "使用 render_template() 渲染模板（通过 `from flask import render_template` 导入）。"),
            (1, "将数据作为参数传给 render_template()，以实现动态内容。"),
        ]}]},

    {"kind": "content", "title": "Flask：模板示例", "num": 25, "blocks": [
        {"t": "label", "x": 0.55, "y": 1.38, "w": 5.8, "text": "Flask（Python）"},
        {"t": "code", "x": 0.55, "y": 1.72, "w": 5.95, "size": 11, "lines": CODE_TMPL_PY},
        {"t": "label", "x": 6.9, "y": 1.38, "w": 6.0, "text": "HTML 模板（hello.html）"},
        {"t": "code", "x": 6.9, "y": 1.72, "w": 5.85, "size": 11, "lang": "html",
         "lines": CODE_TMPL_HTML}]},

    {"kind": "content", "title": "Jinja：主要特性", "num": 26, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.32, "w": 11.9, "size": 13.5, "items": [
            (0, "**沙箱化执行：**"),
            (1, "确保代码在安全、沙箱化的环境中运行，降低安全风险。"),
            (0, "**模板继承：**"),
            (1, "便于复用和扩展 HTML 模板。"),
            (1, "使用 `{% extends \"base.html\" %}` 从 base.html 这样的基础模板继承。"),
            (0, "**调试：**"),
            (1, "提供清晰的错误报告，包含具体的行号和出错的代码行。"),
            (0, "**友好的语法：**"),
            (1, "Jinja 的语法直观，与 Python 相似："),
            (2, "`{ variable }` 用于显示变量的值。"),
            (2, "`{% if condition %} ... {% endif %}` 用于条件语句。"),
            (2, "`{% for item in list %} ... {% endfor %}` 用于遍历列表。"),
            (2, "`{% block content %} ... {% endblock %}` 用于定义可在子模板中覆盖的内容块。"),
            (2, "`{% with var = value %} ... {% endwith %}` 用于在模板中定义变量。"),
        ]}]},

    {"kind": "content", "title": "Jinja：控制结构——if 语句", "num": 27, "blocks": [
        {"t": "bullets", "x": 0.55, "y": 1.4, "w": 5.35, "size": 13.5, "items": [
            (0, "**条件内容显示：**"),
            (1, "Jinja 模板中的 if 语句允许根据特定条件进行条件渲染。"),
            (1, "这对于根据变量值显示不同内容特别有用。"),
            (0, "**示例：为不同的名字显示不同的消息：**"),
            (1, "下面展示如何使用 if 语句，根据变量 name 的值显示相应的消息。"),
            (0, "**检查变量是否已定义：**"),
            (1, "if 语句还可用于检查变量是否已定义——这有助于根据变量是否定义来显示不同内容。"),
        ]},
        {"t": "code", "x": 6.15, "y": 1.42, "w": 6.55, "size": 11, "lang": "html",
         "lines": CODE_IF}]},

    {"kind": "content", "title": "Jinja：控制结构——for 循环", "num": 28, "blocks": [
        {"t": "label", "x": 0.55, "y": 1.32, "w": 5.8, "text": "遍历列表：", "size": 14, "bold": True},
        {"t": "bullets", "x": 0.8, "y": 1.75, "w": 5.6, "size": 13, "items": [
            (0, "Jinja 中的 for 循环可以在模板中遍历列表。"),
            (0, "适合显示重复出现的元素，例如一组名字。"),
        ]},
        {"t": "code", "x": 0.55, "y": 3.05, "w": 5.75, "size": 11, "lang": "html",
         "lines": CODE_FOR_LIST},
        {"t": "label", "x": 6.9, "y": 1.32, "w": 5.8, "text": "遍历字典：", "size": 14, "bold": True},
        {"t": "bullets", "x": 7.15, "y": 1.75, "w": 5.5, "size": 13, "items": [
            (0, "for 循环也可以遍历字典。"),
            (0, "例如，将名字与其年龄一起显示。"),
        ]},
        {"t": "code", "x": 6.9, "y": 3.05, "w": 5.8, "size": 11, "lang": "html",
         "lines": CODE_FOR_DICT}]},

    {"kind": "content", "title": "Jinja：模板继承", "num": 29, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.5, "w": 11.9, "items": [
            (0, "我们可以使用 **extends** 标签从另一个模板继承。"),
            (0, "我们可以使用 **block** 标签定义可在子模板中覆盖的内容块。"),
            (0, "模板继承促进代码复用，并使模板更易于维护。"),
            (0, "通常："),
            (1, "我们会定义一个基础模板，包含网站的公共元素（如页眉、页脚、导航栏）。"),
            (1, "然后定义继承基础模板的子模板，并覆盖该页面特有的内容块。"),
            (1, "最后使用 render_template() 函数渲染子模板。"),
        ]}]},

    {"kind": "content", "title": "Jinja：模板继承示例", "num": 30, "blocks": [
        {"t": "label", "x": 0.55, "y": 1.38, "w": 5.8, "text": "基础模板（base.html）"},
        {"t": "code", "x": 0.55, "y": 1.72, "w": 5.95, "size": 10.5, "lang": "html",
         "lines": CODE_BASE},
        {"t": "label", "x": 6.9, "y": 1.38, "w": 6.0, "text": "子模板（hello.html）"},
        {"t": "code", "x": 6.9, "y": 1.72, "w": 5.85, "size": 10.5, "lang": "html",
         "lines": CODE_CHILD}]},

    {"kind": "content", "title": "Flask + Jinja：使用 flash() 传递消息", "num": 31, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.32, "w": 11.9, "size": 13, "items": [
            (0, "**使用 flash() 发送消息：**"),
            (1, "Flask 中的 flash() 函数用于向用户发送临时消息，通常用于提示某项操作的结果（如成功、失败或错误）。"),
            (1, "这些消息通常在某项操作或用户交互之后，在路由函数中设置。"),
            (0, "**使用 get_flashed_messages() 获取消息：**"),
            (1, "要访问这些闪现消息，请使用 get_flashed_messages() 函数。"),
            (1, "通常会在基础模板中执行此操作，以便在各个页面上显示消息。"),
            (0, "**配置 flash()：**"),
            (1, "必须为 Flask 应用配置密钥（secret key），才能安全地使用 flash()。"),
            (1, "密钥的具体取值无关紧要，但它应当是一个安全、随机的字符串。"),
        ]},
        {"t": "code", "x": 0.55, "y": 4.95, "w": 12.2, "size": 10.5, "lines": CODE_FLASH_SETUP}]},

    {"kind": "content", "title": "Flask + Jinja：发送与获取消息示例（1/2）", "num": 32, "blocks": [
        {"t": "text", "x": 0.55, "y": 1.38, "w": 11.9, "size": 14,
         "text": "使用 flash() 函数发送消息："},
        {"t": "code", "x": 0.55, "y": 1.72, "w": 12.2, "size": 11, "lines": CODE_FLASH_SEND}]},

    {"kind": "content", "title": "Flask + Jinja：发送与获取消息示例（2/2）", "num": 33, "blocks": [
        {"t": "text", "x": 0.55, "y": 1.38, "w": 11.9, "size": 14,
         "text": "使用 get_flashed_messages() 函数显示消息："},
        {"t": "code", "x": 0.55, "y": 1.72, "w": 12.2, "size": 11, "lang": "html",
         "lines": CODE_FLASH_SHOW}]},

    {"kind": "content", "title": "典型的 Flask 应用结构", "num": 34, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.35, "w": 11.9, "size": 14.5, "items": [
            (0, "本节课我们介绍了许多 Flask 概念，下面来看看它们在一个典型的 Flask 应用中是如何组合在一起的。"),
            (0, "下面是一个典型的 Flask 应用结构："),
        ]},
        {"t": "code", "x": 0.55, "y": 2.35, "w": 12.2, "size": 11.5, "lines": CODE_TREE}]},

    {"kind": "content", "title": "资源", "num": 35, "blocks": [
        {"t": "bullets", "x": 0.75, "y": 1.45, "w": 11.9, "size": 14.5, "items": [
            (0, "[Flask 文档](https://flask.palletsprojects.com) — Flask 的官方文档"),
            (1, "[https://flask.palletsprojects.com](https://flask.palletsprojects.com)"),
            (0, "[Jinja 文档](https://jinja.palletsprojects.com) — Jinja 的官方文档"),
            (1, "[https://jinja.palletsprojects.com](https://jinja.palletsprojects.com)"),
            (0, "[Python 文档](https://docs.python.org/3/) — Python 的官方文档"),
            (1, "[https://docs.python.org/3/](https://docs.python.org/3/)"),
            (0, "[Flask Mega-Tutorial](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world) — 一份全面的 Flask 教程"),
            (1, "[https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world)"),
            (1, "这是一份非常全面的 Flask 教程，涵盖了许多本模块不会涉及的主题。"),
        ]}]},
]


def build(path):
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    try:
        from pptx.opc.constants import RELATIONSHIP_TYPE as RT
        tp = prs.slide_masters[0].part.part_related_by(RT.THEME)
        xml = tp.blob.decode("utf-8")
        xml = xml.replace('<a:hlink><a:srgbClr val="0000FF"/></a:hlink>',
                          '<a:hlink><a:srgbClr val="B23A6B"/></a:hlink>')
        xml = xml.replace('<a:folHlink><a:srgbClr val="800080"/></a:folHlink>',
                          '<a:folHlink><a:srgbClr val="B23A6B"/></a:folHlink>')
        tp._blob = xml.encode("utf-8")
    except Exception as exc:
        print("theme patch skipped:", exc)
    cp = prs.core_properties
    cp.title = "Python 与 Flask（COMP1048 讲义中文翻译）"
    cp.author = "Matthew Pike, Yanwen Mao / 中译"
    cp.subject = "COMP1048: Databases and Interfaces (2026-2027)"
    for spec in SLIDES:
        s = new_slide(prs)
        if spec["kind"] == "title":
            draw_title(s, spec)
            page_num(s, spec["num"])
            continue
        if spec["kind"] == "section":
            draw_section(s, spec)
            continue
        add_rect(s, 0, 0, W, 0.95, INK)
        tf = add_tb(s, 0.42, 0.05, 12.45, 0.85, anchor=MSO_ANCHOR.MIDDLE)
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = spec["title"]
        set_font(r, 24, "FFFFFF")
        for blk in spec["blocks"]:
            t = blk["t"]
            if t == "bullets":
                render_bullets(s, blk)
            elif t == "code":
                render_code(s, blk)
            elif t == "text":
                render_text(s, blk)
            elif t == "label":
                render_label(s, blk)
            elif t == "diagram":
                draw_diagram(s)
        if spec.get("num"):
            page_num(s, spec["num"])
    prs.save(path)
    print("saved", path, "slides:", len(prs.slides))


if __name__ == "__main__":
    build(r"C:\Users\SLR\Documents\deepseek-harness\default-workspace\translate\Python与Flask_中译版.pptx")
