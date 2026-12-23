# 任务 3.5 分步教学：模板继承（Template Inheritance）

> 对应材料：`LB009_DBI.Python_and_Flask.pdf` §3.5（PDF 第 4–5 页）
> 原理补充：`LSDBI_014.Python_and_Flask.pdf` 第 34–35 页（Jinja: Template Inheritance 的定义与最小示例）
> 你当前工作区：3.1–3.4 已做完（`app.py` 用 `render_template`、`static/style.css` 已写内容、`templates/base.html` 有雏形）；**只剩 `hello.html` 还是"独立整页"，没有继承 base**。

---

## 0. 先把"大任务"看清：3.5 到底要你做什么

### 0.1 原文要求（翻译 + 拆解）

> "Next, you'll be introducing the concept of **template inheritance** to your web application. Start by creating a base template named `base.html` in the `templates` folder. This base template should include the essential structure for your web pages:
> - Begin with the `<!DOCTYPE html>` declaration and the root `<html>` element.
> - Include a `<head>` element, within which you should place a `<title>` element. Inside the `<title>`, use `{% block title %}{% endblock %}`. This allows you to set the title of each page individually.
> - Also within the `<head>` element, link the CSS file you created in Section 3.4. Use the `url_for` function to link the CSS file. Flask makes this function available in Jinja templates. For example: `<link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">`
> - Add a `<body>` element that contains a `<div>` element. Inside this `<div>`, include `{% block content %}{% endblock %}`. This set-up allows for individual page content to be defined separately in different templates.
>
> You can also reuse this layout for the greeting. To do so, add `{% extends "base.html" %}` to `hello.html`, put the greeting inside the content block and set the page title in the title block."

| # | 原文要求 | 落到文件 |
|---|---------|---------|
| 1 | 新建 `base.html`：`<!DOCTYPE html>` + `<html>` | `templates/base.html` 第 1–2 行 |
| 2 | `<head>` 里放 `<title>`，`<title>` 内写 `{% block title %}{% endblock %}` | `base.html` 第 6 行 |
| 3 | `<head>` 里用 `url_for` 链接 3.4 做的 CSS | `base.html` 第 7 行 |
| 4 | `<body>` 里放 `<div>`，`<div>` 内写 `{% block content %}{% endblock %}` | `base.html` 第 9–13 行 |
| 5 | 让 `hello.html` 复用这套骨架：`{% extends "base.html" %}`，问候放进 content 块、标题放进 title 块 | `hello.html` 整个文件 |

### 0.2 一句话说清"3.3 和 3.5 的区别"

```
3.3：一个网页 = 一个完整的 HTML 文件（hello.html 自己带着 <!DOCTYPE>、<head>、<body>）
3.5：一个骨架文件（base.html）露出两个"挖空处"（block），
     每个具体页面只写"骨架里没有的那部分"，渲染时被塞进挖空处。
```

`{% extends "base.html" %}` 的作用 = **"我这个页面用 base.html 当外壳"**。
Flask 渲染 `hello.html` 时：先读 base 的整页骨架 → 再用子模板的 `title`/`content` 块**整块替换** base 里同名的空块 → 输出一份完整 HTML。

类比：`base.html` 是一张印好的表格模板，只有两处空白格（`{% block title %}`、`{% block content %}`）；`hello.html` 只负责往这两格里填字。以后做 3.6 的表单页 `message.html`，也只要再填一次同样的两张表——**页头、页脚、CSS 链接一处改、全站生效**，这就是"继承"省下来的重复劳动。

### 0.3 完成标准（3 条硬指标，缺一条就不算完成）

1. 访问 `http://127.0.0.1:5000/hello/Alice`，**背景变成浅蓝 `#c4f1f1`、`h1` 变棕色** —— 这是 `style.css` **第一次真正生效**（3.4 只是写了 CSS，还没有任何页面引用它）；
2. 右键 → 查看网页源代码：只有**一份** `<!DOCTYPE html>`、**一份** `<html>`；`<title>Hello Alice</title>`；`<h1>Hello Alice!</h1>` 在 `<div>` 里面；有 `<link rel="stylesheet" href="/static/style.css">`；
3. `/hello/Zhang` → 标题栏和页面大标题都跟着变；`/` 仍然是 `Hello World!`（3.1 没被改坏）。

### 0.4 先体检：你现在离完成还差哪一步

| 文件 | 现状 | 3.5 要做什么 |
|------|------|-------------|
| `app.py` | 已经是 `render_template("hello.html", name=name)` | **一行都不用改**（3.5 是纯模板任务） |
| `static/style.css` | 已有 `body{background:#c4f1f1}`、`h1{color:brown}` | 不用改，但要能被 base 引用到 |
| `templates/base.html` | 骨架已写成，但 `<title>` 的 block 里塞了默认文字 `hello` | 结构对，可保留；建议把 block 清空（默认标题由各页面自己给） |
| `templates/hello.html` | **还是独立整页**（`<!DOCTYPE html>` 开头，自带 head/body） | 删掉整页，压成 4 行：`extends` + 两个 block |

实测你现在这份 `hello.html` 渲染出来的 HTML **没有任何 CSS 链接**，`<title>` 是 `hello Alice`——3.5 做完后才会变成下面这样：

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Hello Alice</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <div>
        <h1>Hello Alice!</h1>
    </div>
</body>
</html>
```

---

## 1. 大任务拆成 4 个小任务（总览）

| 编号 | 小任务 | 产出 | 完成标志 | 大约耗时 |
|------|--------|------|---------|---------|
| A | 确认/重写 `base.html` 骨架（5 个必需要素） | `templates/base.html` | 文件里出现 `{% block title %}`、`{% block content %}`、`url_for` | 4 min |
| B | 把 `hello.html` 从"整页"改成"只填块" | `templates/hello.html` | 文件第一行是 `{% extends "base.html" %}` | 3 min |
| C | 浏览器验收（背景色 + 标题 + 源代码） | 观察 | 背景浅蓝、标题栏正确、只有一份 `<html>` | 3 min |
| D | 可选：命令行自测 | `check_35.py` | 打印 `OK: 3.5 通过` | 3 min |

> 顺序不要乱：先保证 base 是"能被继承的合格骨架"（A），再把子页面挂上去（B）。
> 反过来的话，`extends` 一写错就会报 `TemplateNotFound`，你分不清是 base 名字错还是 hello 写错。

---

## 2. 逐个击破

### 小任务 A：写 `base.html`——一个"挖了两个洞"的骨架

**目标**：得到一个**所有页面都通用**的 HTML 外壳，并且里面留好两个可覆盖的 block。

**完整代码**（可直接替换你现在的 `base.html`）：

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <div>
        {% block content %}{% endblock %}
    </div>
</body>
</html>
```

**逐行说明（讲义要求的就是这 5 样，一样都不能少）**：

| 行 | 内容 | 为什么必须 |
|----|------|-----------|
| 1 | `<!DOCTYPE html>` | 声明"这是 HTML5 文档"，必须是文件第一行 |
| 2 | `<html lang="en">` | 根元素；`lang` 帮助浏览器/读屏软件判断语言 |
| 3–5 | `<meta charset="UTF-8">` + viewport | 不写 charset 中文/特殊字符会乱码（3.6 表单会录入中文）；viewport 让手机不缩小显示 |
| 6 | `<title>{% block title %}{% endblock %}</title>` | 标题的**挖空处**。子模板用 `{% block title %}…{% endblock %}` 填进去，`<title>` 标签本身**只在 base 里写一次** |
| 7 | `{% block ... %}` 外的 `<link … url_for(...) …>` | 用 Flask 提供的 `url_for` 生成 CSS 地址。`url_for('static', filename='style.css')` 会输出 `/static/style.css` |
| 9–14 | `<body><div>{% block content %}{% endblock %}</div></body>` | 页面内容的**挖空处**，讲义明确要求多套一层 `<div>` |

**关于 `url_for`（3.5 唯一的新函数，3.6/3.7 还会用到）**：

```
url_for('static', filename='style.css')
         ↑ 端点名：Flask 给 static 文件夹自动注册的端点，就叫 'static'
                     ↑ 关键字参数：相对于 static/ 的文件名，不带 /static/ 前缀
输出结果：/static/style.css
```

- 为什么不直接写 `href="/static/style.css"`？**能显示，但不符合讲义要求**，而且 3.6 的 `/message/` 页面如果用相对路径 `style.css` 会去找 `/message/static/style.css` 而 404。`url_for` 永远从站点根开始生成，换 URL 也不会断。
- `filename` 的值**不要**写成 `'/static/style.css'`，否则会变成 `/static//static/style.css`。

**完成标志**：文件里能同时搜到 `{% block title %}`、`{% block content %}`、`url_for('static', filename='style.css')`。

**坑**：
- 文件名必须 `base.html`，与 `{% extends "base.html" %}` 里**一字不差**（大小写、扩展名）。
- 两个 block 的名字建议就叫 `title` 和 `content`（和讲义一致）；名字是自由字符串，但拼错了下面的子模板就覆盖不上，页面标题会"看起来没变"。
- block 里留空是正常的，不是忘了写内容——空 block 就是"等子页面来填"。

---

### 小任务 B：把 `hello.html` 从"整页"改成"只填块"

**目标**：让 `hello.html` 只保留"和别的页面不一样的部分"，骨架交给 base。

**操作**：把 `templates/hello.html` 的**全部内容替换**成下面 7 行：

```html
{% extends "base.html" %}

{% block title %}Hello {{ name }}{% endblock %}

{% block content %}
<h1>Hello {{ name }}!</h1>
{% endblock %}
```

对比一下（这是 3.5 唯一真正的"改写"）：

```html
<!-- 3.3 的 hello.html：一个完整网页，自己带骨架 -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>hello {{ name }}</title>
</head>
<body>
    <h1>Hello {{ name }}!</h1>
</body>
</html>
```

```html
<!-- 3.5 的 hello.html：只说 3 件事：用哪个骨架、标题是什么、内容是什么 -->
{% extends "base.html" %}
{% block title %}Hello {{ name }}{% endblock %}
{% block content %}<h1>Hello {{ name }}!</h1>{% endblock %}
```

**三个必须理解的规则**：

1. **`{% extends %}` 必须是子模板里的第一个 Jinja 标签**，它上面不能出现 HTML 内容（`<!DOCTYPE html>`、`<h1>` 等都不行）。写错了不报错，但继承不生效——页面会出现"一堆骨架叠在一起"或内容凭空消失。
2. **`extends` 之后，写在任何 block 外面的 HTML 都会被丢弃**（Jinja 只把 block 里的内容塞进 base）。这是最容易踩的坑：把问候语留在 `{% block content %}` 外面 → 页面空白，但状态码还是 200，不报错。
3. **子模板里不要再写 `<title>`、`<body>`、`<html>` 这些标签**：`title` block 只填"标题文字"（标签已在 base 里），`content` block 只填"`<div>` 里面装的东西"（`<h1>`）。

**完成标志**：`hello.html` 打开后第一行是 `{% extends "base.html" %}`，全文不到 10 行，并且**没有** `<!DOCTYPE`。

**坑**：
- `{% extends "base.html" %}` 引号是必须的；写成 `{% extends base.html %}` 会报 `TemplateNotFound` 或语法错误。
- `{% endblock %}` 可以写成 `{% endblock content %}`（可读性更好），但不能只写 `{% end %}`。
- 改动后如果页面没变化：先看终端有没有 Traceback；再 `Ctrl+F5` 强刷浏览器（CSS 有缓存）。
- 现在的 `hello.html` 里的 `<title>hello {{name}}</title>` 是全小写 `hello`；3.5 里建议大写 `Hello`，与 `<h1>` 保持一致（不影响得分，但更像作业的样子）。

---

### 小任务 C：验收（关键！不要写完就交）

启动服务（在项目根目录 `20809607/` 的终端里）：

```bash
python app.py
```

按顺序检查：

| 检查 | 期望看到 | 若不符合 → 去看 |
|------|---------|----------------|
| `http://127.0.0.1:5000/hello/Alice` | 页面**背景浅蓝**、`Hello Alice!` 是**棕色大字** | 第 4 节排错表第 1、6 行 |
| 同上，右键 → 查看源代码 | 只有 1 个 `<!DOCTYPE html>`、1 个 `<html>`；`<title>Hello Alice</title>`；`<h1>Hello Alice!</h1>` 在 `<div>` 内 | 第 4 节第 8、9 行 |
| 源代码里搜 `style.css` | 有 `<link rel="stylesheet" href="/static/style.css">` | CSS 没链接上 |
| `http://127.0.0.1:5000/hello/Zhang` | 浏览器标签页标题和页面大标题都变成 `Zhang` | 参数没传进模板 |
| `http://127.0.0.1:5000/` | 仍然是纯文本 `Hello World!` | 3.1 被改坏了 |
| 终端窗口 | 200，无红色 Traceback | 看 Traceback 最后一行 |

**两个一眼就能判断的信号**：
- **背景变浅蓝** → 说明 CSS 通过 base 的 `url_for` 链接生效了（这是 3.5 才第一次出现的现象，做了 3.4 但没做 3.5 时页面是白的）；
- **查看源代码只有一份 `<html>`** → 说明子模板没有偷偷再带一套骨架，继承关系是对的。

---

### 小任务 D（可选）：命令行自测，不点浏览器也能验收

在项目根目录新建 `check_35.py`（**不要**放进 `templates/` 或 `static/`），运行 `python check_35.py`：

```python
from app import app

client = app.test_client()

r = client.get("/hello/Alice")
body = r.get_data(as_text=True)

assert r.status_code == 200, f"状态码应为 200，实际 {r.status_code}"
assert "<!DOCTYPE html>" in body, "缺少 DOCTYPE——骨架没渲染出来"
assert body.lower().count("<!doctype html>") == 1, "出现多份骨架：子模板可能还留着自己的 HTML"
assert body.count("<html") == 1, "出现多个 <html>：继承写错了"
assert "<title>Hello Alice</title>" in body, "title block 没生效"
assert "<h1>Hello Alice!</h1>" in body, "content block 没生效"
assert "/static/style.css" in body, "CSS 没通过 url_for 链接进 base"
assert "{{" not in body and "{%" not in body, "Jinja 没渲染，原样漏出来了"

r = client.get("/hello/Zhang")
assert "<title>Hello Zhang</title>" in r.get_data(as_text=True), "换名字标题没变"
assert "<h1>Hello Zhang!</h1>" in r.get_data(as_text=True), "换名字内容没变"

r = client.get("/")
assert "Hello World!" in r.get_data(as_text=True), "3.1 的首页被改坏了"

r = client.get("/static/style.css")
assert r.status_code == 200, "style.css 访问不到——static 文件夹或文件名不对"

print("OK: 3.5 通过")
```

它做的事和浏览器一样，只是把"肉眼看"变成"断言检查"。即使以后改坏了，跑一下就知道坏在哪。
（提交时这个文件可以删掉，Gradescope 只要 `app.py`、`templates/`、`static/`。）

> 已在你当前环境实测：按上面代码改完后，`check_35.py` 全部断言通过，`/hello/Alice` 输出为一份完整骨架 + `<div>` 里的 `<h1>`，`/static/style.css` 返回 200。

---

## 3. 完整最终代码（对照检查用）

`app.py`（**3.5 不需要改它**，保持现状即可）：

```python
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return "Hello World!"


@app.route("/hello/<string:name>")
def hello(name):
    return render_template("hello.html", name=name)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

`templates/base.html`：

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <div>
        {% block content %}{% endblock %}
    </div>
</body>
</html>
```

`templates/hello.html`：

```html
{% extends "base.html" %}

{% block title %}Hello {{ name }}{% endblock %}

{% block content %}
<h1>Hello {{ name }}!</h1>
{% endblock %}
```

`static/style.css`（3.4 已完成，3.5 不用动）：

```css
body {
    background-color: #c4f1f1;
    font-family: Arial;
}

h1 {
    color: brown;
}
```

目录结构（3.5 结束时）：

```
20809607/
├── app.py
├── static/
│   └── style.css
└── templates/
    ├── base.html
    └── hello.html
```

---

## 4. 排错速查表（照现象找原因）

| 你看到的现象 / 报错 | 真正原因 | 怎么修 |
|-------------------|---------|--------|
| 页面和 3.3 一模一样：白底、黑字 | `hello.html` 没 `extends`，或 `extends` 写在了 HTML 内容后面 | 让 `{% extends "base.html" %}` 成为文件**第一个**标签 |
| 页面一片空白，但状态码 200 | 内容写在了 block **外面**，被 Jinja 丢弃 | 把所有可见内容放进 `{% block content %}…{% endblock %}` |
| `jinja2.exceptions.TemplateNotFound: base.html` | base 文件名/位置不对，或 `extends` 里写错 | 文件必须在 `templates/base.html`；引号里写 `"base.html"`（不是 `"templates/base.html"`） |
| 页面没有 `<html>` 骨架，只有 `<h1>` | `extends` 没生效（拼成 `extend`、`extends base.html` 缺引号） | 拼写 `{% extends "base.html" %}`，注意双引号 |
| 浏览器标签页标题还是 `hello`（或空白） | 子模板 `title` block 名拼错、或没写 `title` block | 名字必须和 base 完全一致 `title` |
| 页面出现 `{% block content %}` 原文 | 你是**双击 html 文件**在看，或在浏览器打开 `file:///…` | 必须通过 `http://127.0.0.1:5000/hello/Alice` 访问，Jinja 只有 Flask 会执行 |
| 背景色没变，但骨架正常 | ① `<link>` 没写；② `url_for` 端点/文件名写错；③ 浏览器缓存 | 看源代码里 `<link>` 的 `href` 是否为 `/static/style.css`；`Ctrl+F5` 强刷 |
| `werkzeug.routing.exceptions.BuildError: Could not build url for endpoint 'statics'` | `url_for` 第一个参数拼错 | 端点固定叫 `'static'`；确认 `static/` 文件夹存在 |
| 源代码里出现两份 `<!DOCTYPE html>` / 两套 `<head>` | 子模板还保留着完整 HTML 骨架 | 删掉子模板里的 `<!DOCTYPE>`、`<html>`、`<head>`、`<body>` |
| 改了没反应（但终端 200） | 没重启 / 没强刷 | 确认 `debug=True`（会自动重载），否则 `Ctrl+C` 重跑；浏览器 `Ctrl+F5` |

**排错通用套路**：先看终端 Traceback 的**最后一行**（错误类型+消息），再从下往上找第一个属于**你自己文件**的那一行——问题通常就在那里。

---

## 5. 验收清单（全部打勾才提交）

- [ ] `templates/base.html` 存在，第一行是 `<!DOCTYPE html>`
- [ ] `base.html` 的 `<title>` 里是 `{% block title %}{% endblock %}`
- [ ] `base.html` 的 `<head>` 里有 `url_for('static', filename='style.css')` 的 `<link>`
- [ ] `base.html` 的 `<body>` 里有 `<div>`，`<div>` 里是 `{% block content %}{% endblock %}`
- [ ] `templates/hello.html` 第一行是 `{% extends "base.html" %}`，且**没有** `<!DOCTYPE`、`<html>`、`<body>`
- [ ] `hello.html` 用 `{% block title %}Hello {{ name }}{% endblock %}` 设置标题
- [ ] `hello.html` 用 `{% block content %}<h1>Hello {{ name }}!</h1>{% endblock %}` 放内容
- [ ] `/hello/Alice` 背景浅蓝、大标题棕色，标签页标题 `Hello Alice`
- [ ] 查看源代码只有一份 `<!DOCTYPE html>`、一份 `<html>`、一个 CSS `<link>`
- [ ] `/hello/你的名字` 标题和内容同步变化
- [ ] `/` 仍然是 `Hello World!`
- [ ] 终端无 Traceback

### 和 Gradescope 评分点的关系（Lab 009 §4）

评分第 2 条："Templates and stylesheet render the personalised greeting with Jinja, **extend a base template** in the form page, and **load an external CSS file from static through the base template**."

- 3.5 负责其中两段：**继承 base 模板** + **通过 base 用 `url_for` 加载 external CSS**；
- 3.3 负责的"Jinja 渲染个性化问候"在 3.5 之后仍然有效（`hello.html` 换了写法，`{{ name }}` 照旧）；
- 这条评分点还差 **"extend a base template in the form page"** —— 那是 3.6/3.7 的 `message.html` 也要 `{% extends "base.html" %}`，所以 **base.html 必须在 3.5 就写干净**，3.6 只是再填一次块。

---

## 6. 做完 3.5 之后（提前知道下一步会改什么）

- **3.6**：新建 `templates/message.html`，它同样从 `{% extends "base.html" %}` 开始；content 块里放一个 `<form action="/message/" method="POST">`，含 `username` / `email` / `message` 三个字段和提交按钮。此时只有 GET 展示表单，`action` 指向的 `/message/` 还没处理 POST。
- **3.7**：在 `app.py` 加 `@app.route("/message/", methods=["GET", "POST"])` 的 `message` 视图，GET 渲染空表单、POST 用 `request.form.get(...)` 取三个值再渲染带数据的页面。**从 3.7 起页面在 `/message/` 路径下**，这正是必须用 `url_for` 而不是相对路径链接 CSS 的原因。
- **3.8（加分题，无分）**：在 base 里加 `{% with messages = get_flashed_messages() %}` 一段显示 flash 提示。

> 建议：3.5 单独跑通、`check_35.py` 打印 OK 之后，再开始 3.6。3.6 会在 `message.html` 里大量复用 base，如果 base 本身有错，你会分不清是新错误还是旧错误。

---

## 7. 提交要求（Lab 009 §4 摘要）

- 打包为 `<学号>.zip`（例如 `20809607.zip`），解压后根目录就是 `20809607/`；
- 必含：`app.py`、`templates/base.html`、`templates/hello.html`、`templates/message.html`（3.7 做完才有）、`static/style.css`；
- 截止：**2026-12-07 15:00**（Gradescope，逾期零分）；
- 若 Gradescope 说压缩包读不了，先自己解压确认里面有 `app.py` 再重新提交。
