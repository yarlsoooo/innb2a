
---

# 附录 · 三卷 Q1（Web Programming，讲义外）

> **为什么在附录**：三卷 Q1 都是 **Web Programming（15 分/卷，三卷合计 45 分 = 总分 30%）**，但 L2–L10 讲义**没有** HTML / CSS / JavaScript / Flask / DOM 的系统章节：L2 只讲到 TCP/IP、DNS、URL、HTTP（p14–p19），没讲标签、表单、样式表、DOM 或 Flask。按团队约定，这块整段移入附录，正文不收；Web 术语**在本文就地解释**，不写进 [[definition]]。
>
> **环境与验证口径**：本机**没有安装 Flask**（`import flask` → `ModuleNotFoundError`）。因此三道 Flask 题：① 全部通过 **`py_compile` 语法校验**；② 用本地**桩模块（stub）**提供 `Flask` 与 `request`，把每个分支**真实执行**（15 条断言；含 2024-25 Q1.4 的 `students.db` 真建库 + SQL 注入尝试）；③ 三个 HTML 文档用 `html.parser` 解析并断言结构（20 条断言）。合计 **35 项检查全部通过**。**没有在真实 Flask 服务器上跑过**（环境无 Flask），如实标注。本文答案里的代码与 `.work\draft\exam\*.py` / `*.html` 逐字一致。
>
> **验证段写法**：Web/理论题没有 SQL，验证 = `py_compile` + 桩执行 + HTML 解析断言（代码题）/ 幻灯片原文与通用口径核对（概念题）。

## 三卷 Q1 题型对照

| 题型 | 2024-25 | 2023-24 | 2022 | 三卷分值 |
| --- | --- | --- | --- | --- |
| 概念题 | Q1.1 客户端语言 `1`；Q1.2 CSS vs HTML `2` | Q1 a) 应用层协议 `1`；b) HTML attributes `2` | Q1 a) 协议 + 状态码 `2`；b) DOM `2` | **10** |
| HTML 文档 | Q1.3 图片 + 链接页 `5` | c) 标题 + 嵌套列表页 `5` | c) 标题 + 有序列表页 `4` | **14** |
| Flask（表单处理） | Q1.4 Flask + `sqlite3` 查选课 `7` | d) 姓名/年龄校验 `7` | d) 路由 + 文本返回 `7` | **21** |
| 合计 | 15 | 15 | 15 | **45** |

> 出题规律：**概念 1 题 + HTML 1 题 + Flask 1 题**，三卷只是把 HTML 页面和 Flask 逻辑换了个场景。Flask 三题都在考「取表单 → 校验 → 返回精确文本」，2024-25 多了 `sqlite3` 查询与防注入。

## A1 · 2024-25 Section A ［15 marks］

### Q1(1) ［1 mark］

**Question.**

Name a client-side programming language that enables dynamic interactions on web pages. ［1 Mark］

**Answer.**

**JavaScript** (also called ECMAScript). It runs in the user's browser (embedded in or loaded by an HTML page), can react to user input/events and can change the page dynamically — for example through the DOM:

```html
<p id="msg">Hello</p>
<button onclick="document.getElementById('msg').textContent = 'Changed!'">Click</button>
```

**得分点**：1 分 = 写出 **JavaScript**（拼写正确；写 ECMAScript 也可）。这是"点名"题，写对语言名即满分。

**中文批注**：背住「Web 三件套」的分工——**HTML = 结构/内容，CSS = 样式/外观，JavaScript = 行为/动态交互**。题干里的 "client-side" 指**在浏览器端执行**，"dynamic interactions" 指能响应用户操作并改页面，两条都指向 JavaScript。别写 Java（是另一门语言）、Python/PHP（服务端）、SQL（数据库语言）；jQuery/React 是**库/框架**，不是语言，问 "language" 时不算。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| `Java` | **0 / 1**（Java ≠ JavaScript，两门不同语言） |
| `Python` / `PHP` / `SQL` | **0 / 1**（不是客户端语言 / 不是语言） |
| `jQuery` / `React` / `Bootstrap`（库或框架） | **0 / 1** |
| `TypeScript` / `ECMAScript` | **1 / 1**（是客户端脚本语言/标准名） |
| `JavaScript` | **1 / 1** |

**验证（无代码可跑；概念题）**：命名题没有可执行对象。判定口径 = 题干两个限定词「client-side」+「dynamic interactions」：浏览器端执行、能改页面行为的语言只有 JavaScript 系。本文其它 HTML 示例（Q1.3）里没有用到 JS，这也是它作为"动态"补充的原因。

**来源**：**讲义外**——L2 p17 只讲 HTTP 请求/响应，HTML/CSS/JS 在 L2–L10 中没有讲义章节；按通用口径作答。

---

### Q1(2) ［2 marks］

**Question.**

In one or two sentences, explain the primary differences between CSS and HTML. Include a simple example to support your answer. ［2 Marks］

**Answer.**

**HTML defines the structure and content of a web page** — it marks up headings, paragraphs, images and links with elements and attributes. **CSS defines the presentation (style) of those elements** — layout, colours, fonts, spacing — and is kept separate from the content so that the same HTML can be displayed differently.

Example — the same heading, first without and then with CSS:

```html
<!-- HTML only: structure + content -->
<h1>Welcome to UNNC</h1>

<!-- the same HTML element, plus an inline CSS declaration that changes its appearance -->
<h1 style="color: #003366; font-family: Arial, sans-serif;">Welcome to UNNC</h1>
```

or with a stylesheet rule in the head:

```html
<head>
    <title>Welcome to UNNC</title>
    <style>
        h1 { color: #003366; font-family: Arial, sans-serif; }
    </style>
</head>
```

**得分点**：2 分 = **1 分** 讲清分工（HTML = **structure/content**，CSS = **presentation/style/appearance**）+ **1 分** 给出成对例子（同一个 HTML 元素，加/不加 CSS 声明；内联 `style` 或 `<style>` 选择器均可）。

**中文批注**：这 2 分题的分全在「**结构 vs 样式**」两个词上。别写成 "HTML is the design, CSS is the programming"（正好反了，而且 CSS 不是编程语言）；也别只说 "HTML makes the page, CSS makes it pretty"——要出现 structure/content 与 presentation/style 这类术语。例子必须**成对**：只给一条 CSS 规则、没有对应 HTML 元素，会丢那 1 分。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| "HTML is for design, CSS is for programming"（分工说反 + 概念错） | **0 / 2** |
| 只解释不给例子 | **1 / 2** |
| 例子只给 CSS 规则（`h1 { color: red; }`）没有 HTML | **1 / 2** |
| 结构/内容 vs 样式 + 内联样式或 `<style>` 例子 | **2 / 2** |
| 把 JavaScript 混进来当"样式" | **1 / 2** |

**验证（示例代码解析，非执行）**：示例是标准 HTML，两个 `<h1>` 片段与 Q1.3 的完整文档用同一个解析器（`html.parser`）解析均无错误；第二个 `<h1>` 带 `style` 属性（`color` + `font-family`），证明"HTML 元素 + CSS 声明"的成对关系成立。

**来源**：**讲义外**（HTML/CSS 无讲义；L2 p16 的 URL 只涉及资源定位，不涉及样式）。

---

### Q1(3) ［5 marks］

**Question.**

Write the HTML code required to create a webpage with the following specifications:
- The page title should be "Welcome to UNNC".
- The page body should include an image of the UNNC clock tower. Assume the image file is in the same directory as the HTML file and named – "unnc-clock-tower.jpg".
- Provide appropriate alternative text for the image to ensure accessibility.
- When the image is clicked by the user, they should be navigated to: "https://www.nottingham.edu.cn" in their web browser.

Make sure to structure your HTML document correctly, including the necessary tags for both the head and body sections. ［5 Marks］

**Answer.**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Welcome to UNNC</title>
</head>
<body>
    <a href="https://www.nottingham.edu.cn">
        <img src="unnc-clock-tower.jpg"
             alt="The UNNC clock tower">
    </a>
</body>
</html>
```

Requirement → code map:

| 卷面要求 | 代码 | 要点 |
| --- | --- | --- |
| 正确的文档结构（head + body） | `<!DOCTYPE html>` → `<html lang="en">` → `<head>…</head>` + `<body>…</body>` | 5 个骨架标签一个都不能少；`lang` 与 `charset` 是良好习惯 |
| 页面标题 "Welcome to UNNC" | `<title>Welcome to UNNC</title>` **在 head 里** | title 必须在 `<head>`，不在 `<body>` |
| 同目录图片 `unnc-clock-tower.jpg` | `<img src="unnc-clock-tower.jpg">` | 同目录 ⇒ 相对路径，**不要**加 `/` 或盘符；`<img>` 没有结束标签 |
| 可访问性的替代文本 | `alt="The UNNC clock tower"` | alt 必须非空且描述图片内容；空 `alt=""` 只适用于纯装饰图 |
| 点击图片跳转 | `<a href="https://www.nottingham.edu.cn"><img …></a>` | **用 `<a>` 把 `<img>` 包起来**（不是给 img 加 onclick） |

**得分点**：5 分 ≈ **1 分** 文档骨架（DOCTYPE + html/head/body 齐全、闭合正确）+ **1 分** `title` 文本精确且位于 head + **1 分** `img src` 文件名正确（`unnc-clock-tower.jpg`，相对路径）+ **1 分** `alt` 非空且描述合理 + **1 分** 图片被 `<a href="https://www.nottingham.edu.cn">` 包住（点击跳转成立）。

**中文批注**：5 分题的四个要求对应四组得分点，**逐条打勾**就不会漏。三个细节：① `<img>` 是 **void 元素**（自闭合，写 `<img …>` 或 `<img … />` 都可以，不能写 `</img>`）；② `alt` 是**给读屏软件的**，必须是"图片内容的描述"，不是文件名、不是 `title` 属性；③ "点击图片跳转"的规范做法是 `a > img` 嵌套，用 `onclick="window.location=…"` 虽然能跑，但既不是纯 HTML 也不可访问，按题目要求应扣分。④ 文件名区分大小写，写错 `unnc-clock-tower.JPG` 在 Linux 服务器上会 404。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 漏 `<!DOCTYPE html>` 或漏 `<html>/<head>/<body>` 之一 | **4 / 5** |
| `title` 放在 `<body>` 里（或漏 title） | **4 / 5** |
| `<img src="unnc-clock-tower.jpg">` 但**没有 alt** | **4 / 5**（可访问性 1 分丢） |
| 用 `alt=""` 或 `alt="unnc-clock-tower.jpg"`（把文件名当 alt） | **3.5 / 5**（有 alt 但语义错，通常给一半） |
| 图片可点击但写成 `<img onclick="window.location='https://www.nottingham.edu.cn'">` | **4 / 5**（不是 `<a>` 包裹，扣 1） |
| 全部正确（含 `meta charset`） | **5 / 5** |

**验证（html.parser 实测，真解析）**：

| 断言 | 结果 |
| --- | --- |
| `title` 文本 == `Welcome to UNNC` | **PASS** `['Welcome to UNNC']` |
| 恰好 1 个 `<img>` | **PASS** |
| `img src == unnc-clock-tower.jpg` | **PASS** `{'src': 'unnc-clock-tower.jpg', 'alt': 'The UNNC clock tower'}` |
| `img alt` 非空 | **PASS** `'The UNNC clock tower'` |
| `<img>` 被 `<a href="https://www.nottingham.edu.cn">` 包裹 | **PASS** `[{'href': 'https://www.nottingham.edu.cn'}]` |
| 有 head 且有 body | **PASS** |
| 没有多余 h1（题目没要求标题文本） | **PASS** |

**来源**：**讲义外**（HTML 标签/表单无讲义。L2 p16 的 URL 结构与 p17 的 HTTP 只提供背景）。

---

### Q1(4) ［7 marks］

**Question.**

Consider the following HTML form, which university staff can use to check if a specified student is enrolled in a particular module:

```html
<form action="/enrolled" method="post">
  <label for="studentId">Student ID:</label>
  <input type="text" id="studentId" name="sid">
  <label for="moduleCode">Module Code:</label>
  <input type="text" id="moduleCode" name="mcode">
  <input type="submit" value="Check">
</form>
```

Using Python with Flask and the standard sqlite3 library, write Python code that:
- Retrieves the student ID and module code values posted from the HTML form.
- Checks that both the Student ID and Module Code values have been provided. If not, return the text: "Student ID and Module code must be provided."
- Connects to the "students.db" SQLite database file, which is in the same directory as the python source file.
- Queries the Enrolment table to see if there exists a row containing the combination of the provided student ID and module code.
  - If an entry exists, return the text: "Student is enrolled."
  - If not, return the text: "Student not enrolled."
- Your solution should take steps to reduce the risk of SQL injection attacks.

The Enrolment table consists of three columns: ID, studentID and moduleCode. … ［7 Marks］

**Answer.**

```python
from flask import Flask, request
import sqlite3

app = Flask(__name__)


@app.route('/enrolled', methods=['POST'])
def enrolled():
    sid = request.form.get('sid', '').strip()
    mcode = request.form.get('mcode', '').strip()

    # both values must be provided
    if not sid or not mcode:
        return 'Student ID and Module code must be provided.'

    # students.db lives in the same directory as this source file
    con = sqlite3.connect('students.db')
    try:
        cur = con.execute(
            'SELECT 1 FROM Enrolment WHERE studentID = ? AND moduleCode = ? LIMIT 1',
            (sid, mcode),          # parameterised: no string concatenation, no SQL injection
        )
        found = cur.fetchone() is not None
    finally:
        con.close()

    if found:
        return 'Student is enrolled.'
    return 'Student not enrolled.'


if __name__ == '__main__':
    app.run(debug=True)
```

Requirement → code map:

| 卷面要求 | 代码 | 要点 |
| --- | --- | --- |
| 路由与表单 `action="/enrolled" method="post"` 对应 | `@app.route('/enrolled', methods=['POST'])` | 路径 + 方法都要对 |
| 取表单两个值 | `request.form.get('sid')` / `request.form.get('mcode')` | `name` 是 `sid`/`mcode`（不是 `id`）；`.get(…, '')` 防 KeyError |
| 缺值校验 + 精确文本 | `if not sid or not mcode: return 'Student ID and Module code must be provided.'` | 文本逐字，注意 "code" 的小写 c 与句号 |
| 连接同目录 `students.db` | `sqlite3.connect('students.db')` | 相对路径 = 运行目录；严谨写法见批注 |
| 查 `Enrolment` 是否存在 (studentID, moduleCode) | `SELECT 1 FROM Enrolment WHERE studentID = ? AND moduleCode = ? LIMIT 1` | 两个条件都要；`fetchone() is not None` 判断存在性 |
| 两种返回文本 | `'Student is enrolled.'` / `'Student not enrolled.'` | 逐字，含句号 |
| 防 SQL 注入 | 参数化 `?` + 参数元组 | **不能**用 f-string/`%`/`+` 拼接用户输入 |

**得分点**：7 分 ≈ **1 分** 正确的路由 + `POST` + 函数定义 + 返回字符串 + **1 分** 取到 `sid` 与 `mcode` 两个字段 + **1 分** 缺值校验与精确文本 + **1 分** 连接 `students.db` + **1 分** 正确的 `SELECT … FROM Enrolment WHERE studentID = ? AND moduleCode = ?` + **1 分** 存在/不存在两个返回文本正确 + **1 分** 防注入（参数化查询 / 不使用字符串拼接）。

**中文批注**：这道 7 分题是「照要求逐条打勾」型。三个坑：① **防注入是独立得分点**——用 `"SELECT … WHERE studentID = '" + sid + "'"` 或 f-string 直接 **0 分**，必须用 `?` 占位符 + 参数元组；② `request.form['sid']` 在字段缺失时抛 `BadRequestKeyError`，用 `.get('sid', '')` 更稳；③ 两个返回文本必须**逐字**——`Student is enrolled.`（有句号）、`Student not enrolled.`（有句号、否定在中间）、校验文本里 "Module code" 是小写 c；④ `students.db` 若要求"与源码同目录"，最严谨是 `os.path.join(os.path.dirname(__file__), 'students.db')`（相对路径取决于进程工作目录）；⑤ 用完 `con.close()`（用 `try/finally` 保证异常时也关）。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| SQL 用字符串拼接 / f-string 拼用户输入 | **≤ 3 / 7**（防注入 1 分丢，且实际可被注入） |
| 漏缺值校验（直接查库） | **6 / 7** |
| 只查 `studentID` 一个条件（不查 `moduleCode`） | **5 / 7** |
| 返回文本不精确（如 `"Student enrolled"` 无 is/句号） | **5–6 / 7** |
| 不连数据库（只 `return "Student is enrolled."`） | **≤ 3 / 7** |
| 完整正确（参数化 + 两个条件 + 精确文本） | **7 / 7** |

**验证（`py_compile` + 桩 Flask 真执行 + 真建 `students.db`）**：

| 检查 | 结果 |
| --- | --- |
| `py_compile flask_2425_q1_4.py` | **PASS** |
| `sid=1001, mcode=DBI` → `Student is enrolled.` | **PASS** |
| `sid=1001, mcode=MCS` → `Student not enrolled.` | **PASS** |
| `sid=''` → `Student ID and Module code must be provided.` | **PASS** |
| 两个都空 → 同一条校验文本 | **PASS** |
| 注入尝试 `sid="1001' OR '1'='1"` → `Student not enrolled.`（注入被参数化挡住） | **PASS** |
| SQL 用 `?` 占位符、无 f-string 拼接 | **PASS** |

> 实测做法：用 Python 的 `sqlite3` 建 `students.db`（`Enrolment(ID, studentID, moduleCode)`，含 `('1001','DBI')`），用桩模块替代 `flask` 后调用路由函数。**没有在真实 Flask 服务器上跑过**（环境无 flask），但分支逻辑与 SQL 都是真执行。

**来源**：**讲义外**（Flask 无讲义；L2 p17 的 HTTP POST 只提供"表单用 POST 提交"的背景）。sqlite3 参数化查询是通用口径（Python 标准库文档），不属于 L2–L10。

---

## A2 · 2023-24 Question ONE ［15 marks］

### Q1(a) ［1 mark, 2023-24］

**Question.**

What is the application layer protocol that powers the world wide web and allows for retrieving web pages and other files from web servers? ［1 mark］

**Answer.**

**HTTP — the Hypertext Transfer Protocol.** It is the application-layer protocol that defines how messages are formatted and transmitted between web browsers and web servers, using a request–response model (L2 p17).

**得分点**：1 分 = `HTTP`（写全称 *Hypertext Transfer Protocol* 更稳）。写 HTTPS 也可接受（HTTPS = HTTP over TLS，本质仍是 HTTP）；写 TCP/IP、FTP、DNS 不给分。

**中文批注**：这题是 L2 p17 的原句改写：*"HTTP is the underlying protocol used by the World Wide Web to define how messages are formatted and transmitted between web browsers and servers."* 注意区分：**HTTP = 应用层**协议（这题问的）；**TCP/IP = 传输层/网络层**协议族（L2 p14）；**FTP** 传文件但"powers the world wide web"是 HTTP；**DNS** 做域名解析（L2 p15）。写全称可以防止把 HTTP 写成 "Hypertext Transfer Protocol" 时漏掉 "Hypertext"。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| `TCP/IP` | **0 / 1**（那是传输层/网络层协议族，不是应用层） |
| `FTP` / `DNS` / `SMTP` | **0 / 1** |
| `WWW` / `web` | **0 / 1**（不是协议） |
| `HTTP` 或 `HTTPS` / 全称 | **1 / 1** |

**验证（课件原文核对）**：L2 p17 原文 *"HTTP is the underlying protocol used by the World Wide Web to define how messages are formatted and transmitted between web browsers and servers."*；title 页 p1 与 p19 小结都重复 "HTTP (Hypertext Transfer Protocol) is the fundamental protocol used for communication over the web." 本文答案与原文一致。

**来源**：L2 **p17**（HTTP 定义）、p18（Figure 9 请求/响应周期）、p19（Networking Summary）。

---

### Q1(b) ［2 marks, 2023-24］

**Question.**

What are HTML attributes and how are they used within HTML element tags? Provide an example of an HTML attribute properly used within a specific tag to support your explanation. ［2 marks］

**Answer.**

**HTML attributes are extra name–value pairs written inside the opening tag of an element; they configure that element** — e.g. give it an identifier, a source, a link target or a style. The general form is `name="value"`, and one tag can carry several attributes.

Example:

```html
<a href="https://www.nottingham.edu.cn" target="_blank">UNNC</a>

<img src="unnc-clock-tower.jpg" alt="The UNNC clock tower" width="400">
```

Here `href` tells the browser where the link goes, `target="_blank"` opens it in a new tab, `src` names the image file, `alt` is the accessible alternative text and `width` sets the displayed width.

**得分点**：2 分 = **1 分** 定义（"写在起始标签里的 name–value 对 / 用来配置元素"）+ **1 分** 一个正确使用的例子（属性名 = 值，且该属性确实属于该标签的合法属性，如 `<a href>`、`<img src/alt>`、`<input type>`）。

**中文批注**：① 关键词是 **name–value pairs in the opening tag**——属性不属于闭合标签，也不写在内容里；② 例子必须"**属性 + 标签**"匹配：`href` 属于 `<a>`/`<link>`，`src`/`alt` 属于 `<img>`，`type`/`name`/`id` 属于 `<input>`；写 `<a src="x">` 就是不合法属性，例子分丢；③ 常见属性可以顺手列几个：`id`、`class`、`href`、`src`、`alt`、`type`、`value`、`style`；④ 属性值建议加引号（单双均可），`alt` 要描述图片内容。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只给定义不举例 | **1 / 2** |
| 例子属性与标签不匹配（如 `<img href="…">`） | **1 / 2** |
| 把属性说成"写在 body 里的内容"（概念错） | **0–1 / 2** |
| 定义对 + `<a href="…">` 或 `<img src alt>` 例子 | **2 / 2** |

**验证（html.parser 实测）**：`<a href="https://www.nottingham.edu.cn" target="_blank">` 与 `<img src="unnc-clock-tower.jpg" alt="The UNNC clock tower" width="400">` 均被 `html.parser` 正确解析为带属性的元素（Q1(c) 的完整文档里 `img` 的 `src`/`alt` 属性断言同样 PASS）。

**来源**：**讲义外**（HTML 属性无讲义）。L2 p16–p17 只涉及 URL 结构与 HTTP 消息头，不涉及标签属性。

---

### Q1(c) ［5 marks, 2023-24］

**Question.**

Write the full HTML document structure necessary to represent the webpage shown in the following figure. The text "My CS Modules" is a level-1 heading. There is no need to include any CSS rules in your solution. Note that you should include the page title, as shown in the figure.

> 图（浏览器窗口）：标签页标题 **Computer Science Modules at UNNC**；页面内是 `My CS Modules`（h1），下面是无序列表：Qualifying Year（含 1. DBI 2. PGA）、Part-I（含 1. HCI 2. GRP）、Part-II（含 1. FYP）。

**Answer.**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Computer Science Modules at UNNC</title>
</head>
<body>
    <h1>My CS Modules</h1>
    <ul>
        <li>Qualifying Year
            <ol>
                <li>DBI</li>
                <li>PGA</li>
            </ol>
        </li>
        <li>Part-I
            <ol>
                <li>HCI</li>
                <li>GRP</li>
            </ol>
        </li>
        <li>Part-II
            <ol>
                <li>FYP</li>
            </ol>
        </li>
    </ul>
</body>
</html>
```

**得分点**：5 分 ≈ **1 分** 文档骨架（DOCTYPE + `<html>` + `<head>` + `<body>` 正确嵌套闭合）+ **1 分** `<title>` 文本 == `Computer Science Modules at UNNC`（图里的窗口/标签页标题，**放在 head 里**）+ **1 分** `<h1>My CS Modules</h1>` + **1 分** 外层 **无序**列表 `<ul>` 三个 `<li>`（Qualifying Year / Part-I / Part-II）+ **1 分** 每个 `<li>` 内部嵌 **有序**列表 `<ol>`，条目依次为 DBI/PGA、HCI/GRP、FYP。

**中文批注**：这题的考点是**列表嵌套**：图里"年份"层是**无序**（圆点），"模块"层是**有序**（1. 2.），所以是 `ul > li > ol > li` 两层结构。两个坑：① 嵌套列表必须写在**外层 `<li>` 内部**（`<li>Qualifying Year <ol>…</ol></li>`），不能把年份和模块平铺成 6 个并列 `<li>`；② 图里最上方的 `Computer Science Modules at UNNC` 是**浏览器标签页标题** ⇒ 用 `<title>`，不是 `<h1>`；页面里真正的大标题是 `My CS Modules` ⇒ `<h1>`。题目说不用 CSS，所以别加 `<style>`。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 把 title 和 h1 写反（h1 用 "Computer Science Modules…"） | **3 / 5**（title 与 h1 各 1 分都丢） |
| 两层都用 `<ul>`（编号层不用 `<ol>`） | **4 / 5** |
| 平铺成 6 个并列 `<li>`（不嵌套） | **3 / 5** |
| 漏 `<!DOCTYPE html>` 或漏 `</html>` | **4 / 5** |
| 结构、title、h1、嵌套列表全对 | **5 / 5** |

**验证（html.parser 实测，真解析）**：

| 断言 | 结果 |
| --- | --- |
| `title` == `Computer Science Modules at UNNC` | **PASS** |
| `h1` == `My CS Modules` | **PASS** |
| 恰好 1 个 `<ul>` | **PASS** |
| `<ul>` 下 3 个顶层 `<li>` | **PASS**（3） |
| `Qualifying Year` 内嵌 `<ol>` 条目 == `['DBI','PGA']` | **PASS** |
| `Part-I` 内嵌 `<ol>` 条目 == `['HCI','GRP']` | **PASS** |
| `Part-II` 内嵌 `<ol>` 条目 == `['FYP']` | **PASS** |

**来源**：**讲义外**（HTML 列表/文档结构无讲义）。

---

### Q1(d) ［7 marks, 2023-24］

**Question.**

The following HTML code specifies two inputs for name (text) and age (number), along with a submit button:

```html
<form action="process_form" method="post">
  <label for="name">What is your name?</label>
  <input type="text" id="name" name="user_name">
  <label for="age">What is your age?</label>
  <input type="number" id="age" name="user_age">
  <input type="submit" value="Submit">
</form>
```

Using Flask, write a function that:
- Retrieves the user's name and age input from the form.
- Validates that the age input, converted to an integer, is 18 or over.
- Returns a simple text response based on the following input conditions:
  - If age is under 18, return "You must be over 18!"
  - If name is not empty and age is >=18, return "Hello X", where X is the name
  - If name is empty and age is >= 18, return "Hello there!"
  - If both fields are empty, return "How old are you?"
- Only handle the specified input combinations, no need to consider other cases.
- The return value should be a plain text string, no HTML required. ［7 marks］

**Answer.**

```python
from flask import Flask, request

app = Flask(__name__)


@app.route('/process_form', methods=['POST'])
def process_form():
    name = request.form.get('user_name', '').strip()
    age_raw = request.form.get('user_age', '').strip()

    # both fields empty -> the age cannot be converted, answer the special case first
    if not name and not age_raw:
        return 'How old are you?'

    age = int(age_raw) if age_raw else 0

    if age < 18:
        return 'You must be over 18!'
    if name:
        return 'Hello ' + name
    return 'Hello there!'


if __name__ == '__main__':
    app.run(debug=True)
```

Requirement → code map:

| 卷面要求 | 代码 | 要点 |
| --- | --- | --- |
| 路由对应 `action="process_form"` + `post` | `@app.route('/process_form', methods=['POST'])` | 路径与方法都要对 |
| 取 name 与 age | `request.form.get('user_name', '')` / `.get('user_age', '')` | 表单的 `name` 是 `user_name`/`user_age`（不是 id） |
| age 转整数并判断 ≥18 | `age = int(age_raw) if age_raw else 0`；`if age < 18` | 空 age 不能直接 `int('')`（ValueError） |
| age < 18 → `You must be over 18!` | `if age < 18: return 'You must be over 18!'` | 文本逐字 |
| name 非空且 age ≥18 → `Hello X` | `if name: return 'Hello ' + name` | 注意 `Hello` 后有空格；X 是输入的名字 |
| name 空且 age ≥18 → `Hello there!` | `return 'Hello there!'`（落到最后） | 文本逐字 |
| 两个都空 → `How old are you?` | 放在**最前面**的分支 | **顺序关键**：否则 `int('')` 报错或误判成 <18 |
| 纯文本返回 | 直接 `return '…'`，不用 `render_template` | 不要返回 HTML |

**得分点**：7 分 ≈ **1 分** 路由/方法/函数 + **1 分** 取两个字段 + **1 分** 转为整数 + **1 分** `age < 18` 分支文本 + **2 分** 两个 age ≥ 18 分支（name 非空 → `Hello X`；name 空 → `Hello there!`）+ **1 分** 两字段都空 → `How old are you?`（且顺序正确，不引发 `int('')` 异常）。

**中文批注**：这道题的**唯一难点是分支顺序**：卷面要求"两个都空 → `How old are you?`"，但空字符串 `int('')` 会抛 `ValueError`，而且如果先判 `age < 18`，空 age 会被当成 0 而误返回 `You must be over 18!`。所以**先判"双空"**，再转整数、再比较。第二点：`Hello X` 里 X 是输入的名字、`Hello` 后有一个空格，`Hello there!` 是 name 空时的固定文本——三处文本都要逐字（感叹号/问号）。第三点：卷面说 "Only handle the specified input combinations"，所以**不用**处理 age 非数字的输入，但用 `.get(…, '')` 防止字段缺失仍是好习惯。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 先 `int(request.form['user_age'])` 再分支（双空时 `ValueError` → 500） | **4 / 7**（双空那 1 分 + 顺序分丢，可能连带 age 分支） |
| 先判 `age < 18`，双空被算成 0 ⇒ 返回 `You must be over 18!` | **5 / 7**（双空分支错） |
| `Hello X` 写成 `"Hello" + name`（缺空格）或 `f"Hello {name}!"`（多感叹号） | **6 / 7** |
| 用 `request.form['user_name']`（字段缺失时 KeyError） | **6 / 7** |
| 只有 `age >= 18` 一个分支（不区分 name 空/非空） | **4 / 7** |
| 七个要求全中 | **7 / 7** |

**验证（`py_compile` + 桩 Flask 真执行，5 条分支断言）**：

| 输入 | 期望 | 实测 |
| --- | --- | --- |
| `name='Ann', age='20'` | `Hello Ann` | **PASS** |
| `name='', age='20'` | `Hello there!` | **PASS** |
| `name='Ann', age='17'` | `You must be over 18!` | **PASS** |
| `name='Ann', age='18'`（边界） | `Hello Ann` | **PASS** |
| `name='', age=''` | `How old are you?` | **PASS** |

> 实测做法：`py_compile flask_2324_q1_d.py` → PASS；用桩模块提供 `Flask`/`request`，真实调用 `process_form()` 得到上表结果。**没有在真实 Flask 服务器上跑过**（环境无 flask）。

**来源**：**讲义外**（Flask 无讲义）。

---

## A3 · 2022 Question ONE ［15 marks］

### Q1(a) ［2 marks, 2022］

**Question.**

Name one protocol a web browser and web server can use to communicate with each other. Which response status code(s) might the web server return? ［2 marks］

**Answer.**

**Protocol: HTTP (Hypertext Transfer Protocol)** — optionally **HTTPS** (HTTP over TLS) or **FTP**; HTTP is the standard request–response protocol between browsers and web servers (L2 p17).

**Response status codes** (sent in the HTTP response header, L2 p17) — typical examples:

| code | meaning | when |
| --- | --- | --- |
| **200 OK** | request succeeded | the page/file exists and is returned |
| **301 Moved Permanently** / 302 Found | redirect | the resource has moved |
| **403 Forbidden** | server understood but refuses | no permission |
| **404 Not Found** | resource does not exist | wrong URL |
| **500 Internal Server Error** | server-side failure | server crashed / bug |

**得分点**：2 分 = **1 分** 协议（HTTP/HTTPS 均可）+ **1 分** 至少两个状态码及其含义（200、404 最常见；只写数字不写含义给半分）。

**中文批注**：L2 p17 只给了 "status codes" 这个词（*"The header contains metadata like request method, URLs, status codes"*），**没有逐个列出状态码**——所以状态码这 1 分是**通用口径**，答 200/404 最稳。别把状态码写成请求方法（GET/POST 是方法，不是状态码）。协议写 HTTPS 也满分（HTTPS 就是加密的 HTTP）。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 协议对，但状态码只写 "200" 没有含义 | **1.5 / 2** |
| 把 GET/POST 当状态码 | **1 / 2** |
| 协议写 TCP/IP 或 DNS | **1 / 2**（状态码分仍可能拿到） |
| HTTP + 200/404（含含义） | **2 / 2** |
| 只写 "HTTP" 不答状态码 | **1 / 2** |

**验证（课件原文核对 + 通用口径）**：L2 p17 原文提到 *"request method, URLs, status codes"*，p18 的 Figure 9 画了请求/响应周期；状态码具体取值（200/301/403/404/500）属 Web 通用知识，讲义未逐条讲解，已在答案中标注为通用口径。

**来源**：L2 **p17**（HTTP 请求/响应、header 含 status codes）、p18（Figure 9 请求–响应周期）；状态码取值 = 讲义外通用口径。

---

### Q1(b) ［2 marks, 2022］

**Question.**

What is the Document Object Model (DOM)? How does a web browser use the DOM to render a web page? ［2 marks］

**Answer.**

**The DOM is a tree-structured, object-based representation of an HTML (or XML) document.** When the browser parses the HTML, it builds a tree of **nodes** — the document node, element nodes (e.g. `html`, `body`, `h1`), text nodes and attribute nodes — and exposes each node as an object with properties and methods that scripts can read and modify.

**The browser uses this tree to render the page**: it walks the DOM tree, applies the CSS rules to each element, computes the layout (position/size) and paints the pixels on screen. Because the DOM is live, JavaScript can change it at runtime (add/remove nodes, change attributes/text), and the browser re-renders the affected part — this is what makes dynamic pages possible.

Example: for

```html
<body>
    <h1>My CS Modules</h1>
    <p>DBI, PGA</p>
</body>
```

the DOM is `document → html → body → h1 / p`, and `document.querySelector('h1').textContent = 'New title'` updates the rendered page.

**得分点**：2 分 = **1 分** DOM 定义（HTML 文档的**树状对象模型**；元素/文本都是节点，脚本可读写）+ **1 分** 浏览器如何用它渲染（解析 HTML → 构建 DOM 树 → 结合 CSS 计算布局 → 绘制；JS 改动 DOM 会触发重新渲染）。

**中文批注**：① DOM 的关键词是 **tree**（树）、**nodes/objects**（节点/对象）、**the browser builds it when parsing HTML**；② "render" 的动作链要写出来：构建 DOM → 应用 CSS → 布局 → 绘制，缺"用 DOM 渲染"这半问会丢 1 分；③ DOM 不是 HTML 源码本身，也不是 CSS——它是浏览器内存里的**对象树**；④ 举一句 JS 操作 DOM 的例子（`document.getElementById`）能让"动态"那半问更清楚。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只说 "DOM 是 HTML 的对象" 不解释树/节点，不说渲染 | **0.5–1 / 2** |
| 把 DOM 说成 CSS 或 JavaScript 库 | **0 / 2** |
| 定义对但完全不答"browser 如何用它渲染" | **1 / 2** |
| 定义 + 构建/渲染流程（或 JS 操作例子） | **2 / 2** |

**验证（概念题，无代码可跑）**：本文 Q1(c) 的 HTML 文档就是 DOM 树的源输入——`html.parser` 解析后得到层级结构（`html > head/body`，`body > h1/ul`），与 DOM 的节点树同构；答案中的 DOM 路径 `document → html → body → h1 / p` 与解析结果一致。

**来源**：**讲义外**（DOM 无讲义。L2 p16–p17 的 URL/HTTP 只提供背景）。

---

### Q1(c) ［4 marks, 2022］

**Question.**

Write the HTML necessary to represent the following webpage. The text "My Favourite Sports" is a level-1 heading. There is no need to include any CSS rules in your solution.

> 图（浏览器窗口）：标签页标题 **My Favourite Sports**；页面内 `My Favourite Sports`（h1），下面是有序列表：1. Football 2. Badminton 3. Formula 1。

**Answer.**

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>My Favourite Sports</title>
</head>
<body>
    <h1>My Favourite Sports</h1>
    <ol>
        <li>Football</li>
        <li>Badminton</li>
        <li>Formula 1</li>
    </ol>
</body>
</html>
```

**得分点**：4 分 ≈ **1 分** 文档骨架（DOCTYPE/html/head/body 完整）+ **1 分** `<title>` 文本 `My Favourite Sports`（图里的窗口标题）+ **1 分** `<h1>My Favourite Sports</h1>` + **1 分** **有序**列表 `<ol>` 三个条目 Football / Badminton / Formula 1（顺序一致）。

**中文批注**：这题和 2023-24 的 Q1(c) 是同一类，但**简单一层**：图里是编号列表（1. 2. 3.）⇒ 用 `<ol>`；如果是圆点则用 `<ul>`。两个坑：① 图里顶部窗口文字是 `<title>`，页面内大标题才是 `<h1>`，两个文本恰好相同，但**标签不同**，都要写；② 列表项顺序按图抄（Football → Badminton → Formula 1），`<ol>` 会显示 1./2./3.。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 用 `<ul>` 而不是 `<ol>`（丢了编号） | **3 / 4** |
| 只写 `<h1>` 不写 `<title>`（或反之） | **3 / 4** |
| 列表项顺序错 / 拼错 "Badminton" | **3 / 4** |
| 漏 `<!DOCTYPE html>` 或 `</html>` | **3 / 4** |
| 骨架 + title + h1 + ol 全对 | **4 / 4** |

**验证（html.parser 实测，真解析）**：

| 断言 | 结果 |
| --- | --- |
| `title` == `My Favourite Sports` | **PASS** |
| `h1` == `My Favourite Sports` | **PASS** |
| `<ol>` 条目 == `['Football', 'Badminton', 'Formula 1']` | **PASS** |

**来源**：**讲义外**（HTML 列表无讲义）。

---

### Q1(d) ［7 marks, 2022］

**Question.**

The following HTML fragment contains a simple form:

```html
<!DOCTYPE html>
<html lang="en">
<head><title>Add a New Team</title></head>
<body>
      <form action="add_new_team" method="post">
            <label for="tn"> What is your team's name? </label>
            <input type="text" name="team_name" id='tn'>
            <input type="submit" value="Submit">
      </form>
</body>
</html>
```

Using the Flask Web Application Framework in Python, write a function with the correct routing that returns the user's input (the team's name) preceded by "Your team's name is:". If the user doesn't fill in a team name, your solution should say, "You must give a team name!". Your solution should return the correct output as plain text (there is no need to return HTML).
For example:
- If the user enters the team's name "Nottingham", your solution should return: "Your team's name is: Nottingham".
- If the user does not enter a team name, your solution should return: "You must give a team name!" ［7 marks］

**Answer.**

```python
from flask import Flask, request

app = Flask(__name__)


@app.route('/add_new_team', methods=['POST'])
def add_new_team():
    team_name = request.form.get('team_name', '').strip()

    if not team_name:
        return 'You must give a team name!'
    return "Your team's name is: " + team_name


if __name__ == '__main__':
    app.run(debug=True)
```

Requirement → code map:

| 卷面要求 | 代码 | 要点 |
| --- | --- | --- |
| 正确路由（`action="add_new_team"`、`method="post"`） | `@app.route('/add_new_team', methods=['POST'])` | 路径带前导 `/`；只用 POST |
| 取表单值 | `request.form.get('team_name', '')` | 字段名是 `team_name`（不是 `id='tn'`） |
| 空值 → `You must give a team name!` | `if not team_name: return 'You must give a team name!'` | 文本逐字（感叹号）；`.strip()` 让纯空格也算空 |
| 有值 → `Your team's name is: X` | `return "Your team's name is: " + team_name` | 前缀后有**空格**；`team's` 有**撇号** |
| 纯文本返回 | 直接 `return '…'` | 不用 `render_template` |

**得分点**：7 分 ≈ **1 分** 路由 + 方法（`/add_new_team`、POST）+ **1 分** 取到 `team_name` + **1 分** 空值判断 + **1 分** 空值文本逐字 + **1 分** 非空分支的前缀文本逐字（`Your team's name is: `）+ **1 分** 拼接出用户输入 + **1 分** 返回纯文本（无 HTML）。

**中文批注**：① **路由必须和表单 action 对上**：`action="add_new_team"`（无前导斜杠）在浏览器里会解析为相对路径，Flask 里写 `@app.route('/add_new_team')` 即可；提交方式 `post` ⇒ `methods=['POST']`；② 字符串里的撇号 `team's` 要小心：用双引号包字符串 `"Your team's name is: "` 最省事，或 `'Your team\'s name is: '`；③ 前缀后有一个**空格**（`is: Nottingham`），少写空格答案就不一致；④ `.strip()` 处理"只输入空格"的情况，纯空格也应算没填；⑤ 返回纯文本，不需要 `render_template`，也不需要 HTML 标签。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 路由写 `/add_new_team` 但漏 `methods=['POST']`（默认只 GET → 405） | **5 / 7**（路由分丢，逻辑分给） |
| 路由写成 `/addnewteam` 或 `/`（与 action 不匹配） | **2 / 7** |
| 返回 `"Your team's name is:" + name`（冒号后少空格） | **6 / 7** |
| 用单引号又没转义：`'Your team's name is: '` ⇒ Python 语法错 | **3 / 7**（代码跑不起来，但思路分可能给） |
| 空值时返回 `"You must give a team name"`（少感叹号） | **6 / 7** |
| 路由 + 取字段 + 两个精确文本 + 纯文本返回 | **7 / 7** |

**验证（`py_compile` + 桩 Flask 真执行，3 条分支断言）**：

| 输入 | 期望 | 实测 |
| --- | --- | --- |
| `team_name='Nottingham'` | `Your team's name is: Nottingham` | **PASS** |
| `team_name=''` | `You must give a team name!` | **PASS** |
| `team_name='   '`（纯空格） | `You must give a team name!`（`.strip()` 生效） | **PASS** |

> 实测做法：`py_compile flask_2022_q1_d.py` → PASS；桩模块提供 `Flask`/`request` 后真实调用路由函数。**没有在真实 Flask 服务器上跑过**（环境无 flask）。

**来源**：**讲义外**（Flask 无讲义；L2 p17 的 HTTP POST 只提供"表单用 POST 提交"的背景）。

---

## Web 术语速查（就地解释，不进 [[definition]]）

| 术语 | 一句话解释 | 卷面例子 / 记法 |
| --- | --- | --- |
| **HTML**（HyperText Markup Language） | 用标签描述网页**结构/内容**的标记语言 | `<h1>`、`<p>`、`<img>`、`<ul>/<ol>/<li>` |
| **CSS**（Cascading Style Sheets） | 描述元素**外观/布局**的样式语言，与内容分离 | `h1 { color: red; }`、内联 `style="…"` |
| **JavaScript** | 浏览器端执行的**脚本语言**，负责动态交互 | `document.getElementById(…)`、`onclick` |
| **DOM**（Document Object Model） | 浏览器解析 HTML 后建立的**树状对象模型**（元素/文本都是节点） | `document → html → body → h1` |
| **HTML 元素 / 标签** | 元素 = 起始标签 + 内容 + 结束标签；空元素（void）无结束标签 | `<p>…</p>`；`<img>`、`<br>` 是 void |
| **属性 attribute** | 起始标签里的 `name="value"` 对，用来配置元素 | `href`、`src`、`alt`、`id`、`class`、`type` |
| **HTTP** | 浏览器与服务器之间的**应用层请求–响应协议** | `GET` / `POST`；状态码 200 / 404 |
| **状态码** | 服务器在响应 header 里返回的处理结果 | `200 OK`、`404 Not Found`、`500 Internal Server Error` |
| **URL** | 资源在网上的地址：协议 + 域名 + 路径 + 可选参数 | `https://www.nottingham.edu.cn` |
| **form / 表单** | 把用户输入提交给服务器的 HTML 结构 | `<form action="…" method="post">` |
| **`label for` / `input id`** | `for` 与 `id` 相同 ⇒ 点标签也能聚焦对应输入框（可访问性） | `<label for="tn">` ↔ `<input id="tn">` |
| **`input` 类型** | `text`、`number`、`submit` 等决定输入控件的行为 | `<input type="number" name="user_age">` |
| **`alt`** | `<img>` 的**替代文本**，供读屏/图片加载失败时使用 | `alt="The UNNC clock tower"` |
| **Flask** | Python 的轻量 Web 框架：用 `@app.route` 把 URL 映射到函数 | `@app.route('/enrolled', methods=['POST'])` |
| **`request.form`** | Flask 里访问 POST 表单数据的字典（`.get(name, default)` 防 KeyError） | `request.form.get('sid', '')` |
| **路由 routing** | URL 路径 + HTTP 方法 → 处理函数的映射 | `@app.route('/add_new_team', methods=['POST'])` |
| **参数化查询** | 用 `?` 占位符 + 参数元组传值，**防 SQL 注入** | `con.execute('… WHERE studentID = ?', (sid,))` |
| **sqlite3（Python 标准库）** | 用 `sqlite3.connect('文件.db')` 打开数据库，`execute` + `fetchone/fetchall` | `cur.fetchone() is not None` 判断存在性 |

> 三卷 Q1 的 45 分全在这个表里：HTML（14）+ 概念（10）+ Flask（21）。**HTML 结构题**背骨架 + 逐条打勾；**Flask 题**背「取表单 → 校验 → 精确文本」+ 参数化查询；**概念题**背三句话（HTML/CSS/JS 分工、HTTP、DOM 树）。
