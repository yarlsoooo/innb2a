# 任务 3.3 分步教学：Hello `<name>`!（使用模板）

> 对应材料：`LB009_DBI.Python_and_Flask.pdf` §3.3（Lab 009，COMP1048）
> 参考背景：`LSDBI_014.Python_and_Flask.pdf`（Jinja / render_template）、`LSDBI_013.HTML_and_CSS.pdf`（HTML 基础）
> 你当前工作区：`app.py` 已完成 3.1、3.2；`templates/hello.html` 已存在但**还没被 Python 用起来**。

---

## 0. 先把"大任务"看清：3.3 到底要你做什么

### 0.1 原文要求（翻译 + 拆解）

> "扩展你的 Web 应用，用**模板**来生成 HTML 内容。要保持 3.2 里 `/hello/<name>` 的现有功能。按以下三步做："

| # | 原文要求 | 落到文件 |
|---|---------|---------|
| 1 | 在 `templates` 文件夹里创建 `hello.html`，把完整问候放在一个**标题**里，用 **Jinja 变量**显示用户名字 | `templates/hello.html` |
| 2 | 从 `flask` 模块导入 `render_template` 函数 | `app.py` 第 1 行 |
| 3 | 修改 `hello_name` 函数，让它用 `render_template`，并把 `name` 变量作为参数传给模板 | `app.py` 的视图函数 |

### 0.2 一句话说清"3.2 和 3.3 的区别"

```
3.2（已做）：return f"Hello {name}!"          → 浏览器收到的是纯文本
3.3（要做）：return render_template(...)      → 浏览器收到的是一个 HTML 文件（里面已经被填好名字）
```

`render_template("hello.html", name=name)` 做的事 = **读模板文件 → 把 `{{ name }}` 替换成真实名字 → 返回这段 HTML 字符串**。
所以它不是"打开一个新页面"，而是"换一种方式产生 return 的内容"。**路由 `/hello/<name>` 一列都不许改。**

### 0.3 完成标准（3 条硬指标，缺一条就不算完成）

1. 访问 `http://127.0.0.1:5000/hello/Alice`，页面显示**大号标题** `Hello Alice!`；
2. 右键 → 查看网页源代码（View Page Source），能看到 `<!DOCTYPE html>`、`<html>`、`<h1>` 这些标签（纯文本是看不到的）；
3. 访问 `http://127.0.0.1:5000/` 仍然是 `Hello World!`（3.1 没被改坏）。

### 0.4 先体检：你现在离完成还差哪一步

你工作区里已经是这样：

```python
# app.py（当前状态）
@app.route("/hello/<string:name>")
def hello_name(name):
    return f"Hello {name}!"        # ← 3.3 唯一要改的就是这一行（加上面一行 import）
```

```html
<!-- templates/hello.html（当前状态：已经写好了，可以直接用） -->
<h1>Hello {{ name }}!</h1>
```

所以 3.3 对你来说只剩两件事：**导入 `render_template`** + **把 return 改成渲染模板**。
但不要跳步——下面按"从零也能写出"的顺序拆，每一步都能单独验证。

---

## 1. 大任务拆成 6 个小任务（总览）

| 编号 | 小任务 | 产出 | 完成标志 | 大约耗时 |
|------|--------|------|---------|---------|
| A | 建模板文件，先写**死**的 HTML | `templates/hello.html` | 文件存在，内容是完整 HTML | 3 min |
| B | 把死名字换成 Jinja 占位符 `{{ name }}` | `hello.html` | 文件里出现 `{{ name }}`（两个花括号） | 2 min |
| C | 在 `app.py` 导入 `render_template` | `app.py` 第 1 行 | 顶部有 `from flask import ..., render_template` | 1 min |
| D | 让 `hello_name` 返回渲染结果 | `app.py` 视图函数 | 函数体里是 `return render_template("hello.html", name=name)` | 2 min |
| E | 浏览器验收（3 个 URL） | 截图/观察 | 标题变大、换名字也变、`/` 没坏 | 3 min |
| F | 可选：命令行自测 | `check_33.py` | 打印 `OK` | 3 min |

> 顺序不要乱：A→B 是"先把模板文件做对"，C→D 是"再让 Python 用上它"，E 是"验收"。
> 一次只改一个文件，出错时才知道是谁的锅。

---

## 2. 逐个击破

### 小任务 A：创建 `templates/hello.html`（先写死内容）

**目标**：先得到一个"语法正确、能独立打开"的 HTML 文件。

**为什么先写死？** 因为模板出错的两种原因完全不同：①文件放错位置（Flask 根本找不到）；②Jinja 语法写错。先写死内容就能把①和②分开排查。

**操作**：

1. 在项目根目录（你的学号目录，例如 `20809607/`）里确认有 `templates` 文件夹；
   **没有就新建**，名字必须是小写复数 `templates`（不是 `template`、不是 `Templates`）。
2. 在 `templates` 里新建 `hello.html`，内容先写死成 Alice：

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hello Alice</title>
</head>
<body>
    <h1>Hello Alice!</h1>
</body>
</html>
```

**完成标志**：在文件资源管理器里双击它，浏览器能打开并显示大号 `Hello Alice!`。

**坑**：
- 文件名是 `hello.html`，**大小写敏感**；`Hello.HTML`、`hello.htm` 都会让 Flask 报 `TemplateNotFound`。
- 不要放进 `static/`。`static` 是给 CSS/图片/JS 的，模板只认 `templates/`。

---

### 小任务 B：把死名字换成 Jinja 占位符

**目标**：让模板"等别人把名字递进来"。

**原理**：`{{ ... }}` 是 Jinja 的"输出表达式"。模板被渲染时，`{{ name }}` 会被替换成传入的变量值。
`name` 这个名字不是魔法，它的来源就是你稍后在 `render_template` 里写的关键字参数名——**两边必须一模一样**。

**操作**：把两处 `Alice` 换成 `{{ name }}`：

```html
<title>Hello {{ name }}</title>
...
<h1>Hello {{ name }}!</h1>
```

**完成标志**：文件里能看到 `{{ name }}`。

**坑**：
- 必须**两个**花括号：`{{ name }}`。写成 `{ name }` 会原样显示 `{ name }`。
- Lab 讲义 PDF 里这一行印成了 `<h1>Hello {{ name }}!<</h1>`（多了一个 `<`），那是排版错误，**别照抄**。
- 此时直接双击打开这个文件，会看到 `Hello {{ name }}!` 原样文字——**这是正常的**，因为浏览器不会执行 Jinja，只有 Flask 会。别慌。

---

### 小任务 C：在 `app.py` 导入 `render_template`

**目标**：让 Python 认识 `render_template` 这个名字。

**操作**：把第一行改成同时导入两个东西：

```python
from flask import Flask, render_template
```

**完成标志**：`app.py` 顶部有 `render_template`。

**为什么**：`render_template` 是 `flask` 模块里的函数。不导入就用，Python 会报
`NameError: name 'render_template' is not defined`（Lab 讲义把这条列进了 Common Issues）。

---

### 小任务 D：修改 `hello_name`，用模板返回内容

**目标**：把 3.2 的 f-string 换成模板渲染。

**操作**：

```python
@app.route("/hello/<string:name>")
def hello_name(name):
    return render_template("hello.html", name=name)
```

读法（三个位置各有含义）：

```
render_template( "hello.html" ,  name=name )
                 ↑ 模板文件名      ↑ 模板变量名 = Python 里的值
                 （只在 templates/ 里找）   （左边是 {{ name }} 里的 name）
```

- `"hello.html"`：**相对 `templates/` 的路径**，不要写成 `"templates/hello.html"`，否则会去找 `templates/templates/hello.html`。
- `name=name`：左边是模板里的变量名，右边是函数参数里的值。只想改显示格式（比如首字母大写）时，可写成 `name=name.capitalize()`，模板不用动。

**完成标志**：`app.py` 里 `/hello/<name>` 对应的函数体只有这一行 return。

**坑**：
- 函数名不能叫 `hello`，会和 `/` 的那个函数重名，报
  `AssertionError: View function mapping is overwriting an existing endpoint function`。你的代码已经是 `hello_name`，没问题。
- 改了 `app.py` 如果没开 `debug=True`，要手动 `Ctrl+C` 再 `python app.py` 重启（你已开 debug，会自动重载）。

---

### 小任务 E：验收（关键！不要写完就交）

启动服务（在项目根目录的终端里）：

```bash
python app.py
```

然后按顺序检查：

| 检查 | 期望看到 | 若不符合 → 去看 |
|------|---------|----------------|
| `http://127.0.0.1:5000/hello/Alice` | 大号标题 `Hello Alice!` | 第 3 节排错表 |
| 同上页面右键 → 查看源代码 | 有 `<!DOCTYPE html>`、`<h1>Hello Alice!</h1>` | 说明还在返回纯文本 |
| `http://127.0.0.1:5000/hello/Zhang` | `Hello Zhang!` | 参数没传到模板 |
| `http://127.0.0.1:5000/` | `Hello World!` | 3.1 被改坏了 |
| 终端窗口 | 200 状态码，没有红色 Traceback | 看 Traceback 最后一行 |

**一个很好用的自检**："标题变大了"说明 HTML 生效了；"名字跟着 URL 变"说明 Jinja 生效了。两件事同时成立，3.3 就完成了。

---

### 小任务 F（可选）：命令行自测，不点浏览器也能验收

在项目根目录新建 `check_33.py`（**不要**放进 templates/static），运行 `python check_33.py`：

```python
from app import app

client = app.test_client()

r = client.get("/hello/Alice")
body = r.get_data(as_text=True)
assert r.status_code == 200, f"状态码应为 200，实际 {r.status_code}"
assert "Hello Alice!" in body, "页面里没有 Hello Alice!"
assert "<h1>" in body and "<html" in body, "返回的不是 HTML——render_template 还没接上"
assert "{{ name }}" not in body, "模板没被渲染，{{ name }} 原样漏出来了"

r = client.get("/")
assert "Hello World!" in r.get_data(as_text=True), "3.1 的首页被改坏了"

print("OK: 3.3 通过")
```

它做的事和浏览器一样，只是把"肉眼看"变成"断言检查"。即使以后改坏了，跑一下就知道坏在哪。
（提交时这个文件可以删掉，Gradescope 只要 `app.py`、`templates/`、`static/`。）

---

## 3. 完整最终代码（对照检查用）

`app.py`：

```python
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def hello():
    return "Hello World!"


@app.route("/hello/<string:name>")
def hello_name(name):
    return render_template("hello.html", name=name)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

`templates/hello.html`：

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hello {{ name }}</title>
</head>
<body>
    <h1>Hello {{ name }}!</h1>
</body>
</html>
```

目录结构（3.3 结束时）：

```
20809607/
├── app.py
└── templates/
    └── hello.html
```

> 说明：`/hello/<string:name>` 和讲义里的 `/hello/<name>` 等价（默认转换器就是 string），你现有的写法不用改。

---

## 4. 排错速查表（照报错找原因）

| 你看到的现象 / 报错 | 真正原因 | 怎么修 |
|-------------------|---------|--------|
| `jinja2.exceptions.TemplateNotFound: hello.html` | Flask 在 `templates/` 里找不到这个文件 | ① 文件是否在项目根目录的 `templates/` 里（不是 `static/`、不是项目根目录）；② 文件夹名是否写成 `templates`；③ 文件名是否 `hello.html`；④ 是不是在根目录下又套了一层 `app/templates/` |
| `NameError: name 'render_template' is not defined` | 忘记导入 | 第一行改成 `from flask import Flask, render_template` |
| 页面原样显示 `Hello {{ name }}!` | 模板根本没被 Jinja 处理（例如 `return "hello.html"`，或直接打开了 static 里的 html） | 确认 return 的是 `render_template(...)` 的调用结果 |
| 页面显示 `Hello !`（名字是空的） | `render_template` 里没传 `name`，或参数名拼错（`Name=`、`username=`） | 保持 `name=name`，模板里用 `{{ name }}` |
| `AssertionError: View function mapping is overwriting an existing endpoint function` | 两个视图函数重名（都叫 `hello`） | 把 `/hello/<name>` 的函数改名 `hello_name` |
| 浏览器显示 404 Not Found | URL 拼错（少斜杠、大小写），或路由改了 | 访问 `/hello/Alice`，注意别访问 `/hello/`（没给 name） |
| 改了代码页面没变 | 服务没重载 | 确认 `debug=True`；否则 `Ctrl+C` 后重跑 `python app.py` |
| `ModuleNotFoundError: No module named 'flask'` | 环境里没装 Flask | 用装过 Flask 的解释器：`python -m pip install flask` |

**排错通用套路**：先看终端 Traceback 的**最后一行**（错误类型+消息），再从下往上找第一个属于**你自己文件**的那一行——问题通常就在那里。

---

## 5. 验收清单（全部打勾才提交）

- [ ] `templates/hello.html` 存在，且是完整 HTML（`<!DOCTYPE html>` 开头）
- [ ] 模板里的名字用 `{{ name }}` 表示，且没有残留写死的 `Alice`
- [ ] `app.py` 顶部导入了 `render_template`
- [ ] `hello_name` 用 `render_template("hello.html", name=name)` 返回
- [ ] `/hello/Alice` → 大号标题 `Hello Alice!`
- [ ] 查看源代码能看到 `<h1>` 标签
- [ ] `/hello/你的名字` → 正确替换
- [ ] `/` → 仍然是 `Hello World!`
- [ ] 终端无 Traceback

### 和 Gradescope 评分点的关系（Lab 009 §4）

评分第 2 条："Templates and stylesheet render the personalised greeting with Jinja, extend a base template in the form page, and load an external CSS file from static through the base template."

- 3.3 只负责其中 **"用 Jinja 渲染个性化问候"** 这一段；
- 剩下的 "extend a base template"（3.5）和 "external CSS from static"（3.4 + 3.5）还没做；
- 所以 3.3 做完，第 2 条大概只能拿部分分——**做完 3.5 才算完整拿下这条**。

---

## 6. 做完 3.3 之后（提前知道下一步会改什么）

- **3.4**：新建 `static/style.css`，写几条基础样式（讲义说这一步只是"引入一点样式"）。
- **3.5**：新建 `templates/base.html`，用 `{% block title %}` / `{% block content %}` 定义骨架；然后 `hello.html` 改成
  `{% extends "base.html" %}` + 把 `<h1>` 放进 content 块。

这就是为什么建议**先把 3.3 单独跑通再往下做**：3.5 会把 `hello.html` 大改一遍，如果 3.3 本身还有错，你会分不清是新错误还是旧错误。

---

## 7. 提交要求（Lab 009 §4 摘要）

- 打包为 `<学号>.zip`，解压后根目录就是 `<学号>/`；
- 必含：`app.py`、`templates/base.html`、`templates/hello.html`、`templates/message.html`、`static/style.css`；
- 截止：**2026-12-07 15:00**（Gradescope，逾期零分）；
- 如果 Gradescope 说压缩包读不了，先自己解压确认里面有 `app.py` 再重新提交。
