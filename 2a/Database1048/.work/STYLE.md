# COMP1048 DBI 复习文档 · 团队风格与生产规范（STYLE.md）

> 本文件是唯一风格契约。任何起草者动笔前先读完本文件 + 两份样张：
> - `E:\obsidian\innb2a\SQL\Definition\definition.md`（Lead 已完成 L3 一节，作为定义体例基准）
> - `E:\obsidian\innb2a\SQL\Definition\exam.md`（已完成 2024-25 Q2(1)，作为真题答案体例基准）

## 0. 硬性路径

| 角色 | 读什么 | 写什么 |
| --- | --- | --- |
| 讲义原文 PDF | `C:\Users\SLR\Desktop\slr\innb\2a\Database1048\lecture\LSDBI_002–010.pdf` | — |
| 已抽取讲义文本 | `C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work\txt\LSDBI_00X.*.txt`（pdftotext -layout，UTF-8，可用） | — |
| 试卷 PDF | `C:\Users\SLR\Desktop\slr\innb\2a\Database1048\exam\` 下三份 | — |
| 已抽取试卷文本 | 同上 `.work\txt\COMP1048*.txt` | — |
| 图页渲染 | `.work\img\`（`pdftoppm -png -r 100 -f N -l N <pdf> <out>`） | — |
| 草稿 | — | `.work\draft\<你的名字>\*.md` |
| 终稿 | — | 各自负责的 E: 路径（见任务卡） |

`pdftoppm`/`pdftotext` 用 `D:\新建文件夹\miktex\bin\x64\` 下的版本；它们会打 log4cxx 警告，**忽略警告，看输出文件是否生成**。
Python 用 `C:\Users\SLR\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（自带 sqlite3，版本 3.53.1）。

## 1. 范围（已与用户确认，不得自行扩大）

- **只做 L2–L10 九讲**：`LSDBI_002`（Introduction to Databases and Networking）、`003`（Relational Model）、`004`（Relational Algebra）、`005`（Entity Relationship Modelling）、`006`（Draw ER Diagram）、`007`（SQL 1: Create and Drop）、`008`（SQL 2: Insert and Select）、`009`（SQL 3: Alias, Subqueries, Aggregate Functions, Grouping）、`010`（SQL 4: Join, Update, Delete, Transactions）。
- **不做**：`LSDBI_001.Module_Overview`（只在缺口表提一句）、`codd_lecture 3.pdf`（Codd 1970 论文，用户明确不收）、Lab/Quiz 材料、`final test\`（与 `exam\` 字节级重复）。
- **exam.md 正文只收 Q2 / Q3**；三卷 Q1（Web Programming，各 15 分）**全部移入附录**，附录里英文作答 + 可运行代码。
- **definition.md 不收 Web 术语**（HTML/CSS/Flask/DOM/JS 只在 exam.md 附录就地解释）；【补充】附录只收数据库类术语。

## 2. 编号与页码

- 章节标题统一 `## L3 Relational Model` / `### SQL 1: Create and Drop (L7)` 这种「L 编号 + 英文讲名」；正文引用写 `L3 p17`。
- **页码 = 幻灯片页脚印的页码，不是 PDF 物理页。**
  推导方法：把 `.work\txt\*.txt` 按换页符 `\f` 切开，每个 slide 块的**末尾数字**就是页脚页码；PDF 物理页与页脚页有固定偏移（L3 = +3，已核）。不确定时渲染 1 页 → `read_image` 看页脚，反推偏移。
- 条目来源行写 `**【定义】L3 p17**` 或 `**【术语】L2 p12**`，页码必须真实存在（不能编）。

## 3. definition.md 体例（唯一权威 = 现有文件的 L3 一节）

```markdown
### Candidate Key 候选键

**【定义】L3 p17**

> **Definition (Candidate Key).** A set of attributes $K$ is a candidate key for a relation $R$ iff
> - …(**Uniqueness**)
> - …(**Irreducibility**)

- **中文**：…
- **要点**：…
- **考试用法**：…
- **易错**：…
```

规则：
1. `Definition (...)` 框**逐字照录**（含课件拼写/语法瑕疵，保留原样 + `<sub>［sic：课件原文如此；答题写 matches］</sub>` 标注）。
2. 非框术语（【术语】）自己凝练一句英文（可背）+ 中文。
3. 每条必须有 **中文** 行；有考点就写 **考试用法**；有坑就写 **易错**。
4. 密度基准 = L3 一节 21 条/讲；预计 definition.md 终稿 35–45 KB。
5. 【补充】条目集中放该讲末尾 `## 附录 · L3【补充】`，不许混进正文。
6. 每讲开头加一句 `> 一句话：…` 和 `> 卷面直接对应：…`。

## 4. point.md 体例（唯一权威 = 同 vault `innb2a\MaCS\Definition\point.md` 的结构，只借结构不借内容）

每讲三段式：

```markdown
## 知识点
（课件讲了什么；含幻灯片上的小例子；SQL 讲要写语法速查卡片）

## 套路
（这讲对应卷面哪类题：RA 求值 / SQL 输出 / SQL 编写 / ERD 8 分 / DDL 8 分；解题步骤；常见扣分点）

## 格式
（卷面上怎么写才满分：RA 结果表怎么列、ERD 基数怎么标、DDL 里 PK/FK/ON DELETE 写在哪）
```

文件级结构：
1. 顶部：`# L2–L10 知识点与套路` + 使用说明 + 一句话分工（definition 背"是什么"，point 背"怎么用"，exam 是真题）。
2. L2–L10 各一章。
3. `## 附录 A · 课件缺口汇总`（表格：类型/位置/内容）——必含：4 处 Web 讲义缺失、规范化只在 `LSDBI_001 p8` 提到却无讲义、SQLite 外键默认不生效、课件错别字（如 `relaitonal`、`matche`、`Univeristy`）。
4. `## 附录 B · 考前 30 分钟速览`（bullet 密集、只看不背）。
5. `## 附录 C · 与 [[definition]] 的对照`（哪些条目在 definition，哪些只在本文件）。
6. 每讲末尾 `### 自测`：2–3 道题 + `> **解答**：…`（答案用 `>` 引用块，便于遮住）。
7. 篇幅随内容需要（预计 80–110 KB），不注水。

## 5. exam.md 体例（唯一权威 = 现有 exam.md 的 Q2(1)）

每题固定七段：

1. `**Question.**` 原题英文（保留原分值标注，如 `［1 + 2 + 3 = 6 marks］`）
2. `**Answer.**` 英文分步作答，**必须给中间关系表**（σ 结果 → ⋈ 结果 → π 结果）
3. `**得分点**：` 中文，逐分说明
4. `**中文批注**：` 中文，讲思路与坑
5. `**常见错误答案**` 表格：`| 考生若写成 | 能拿几分 |`（至少 3 行，含扣分结果）
6. `**验证（SQLite 3.53.1）**：` 真实执行的 SQL + 真实输出（`[(...)]`），**不许编**
7. `**来源**：` 讲义页，如 `L4 p8（selection 定义）、p12（projection 定义）`

文件级结构：
1. 顶部：卷源、另两卷、覆盖口径、答案语言、符号说明。
2. `## 三卷总览` + `## 按讲学分值分布`（表格）。
3. `## 三卷映射表`（小题 → 分值 → 知识点 → 讲与页），三卷各一张。
4. 每卷开头：`## 建库脚本`（DDL + 示例数据 + `PRAGMA foreign_keys = ON;`，标注卷面未给 PK/FK 需自行假设）。
5. 按卷组织：`# 2024-25 · Section B` → 逐题；`# 2024-25 · Section C` → 逐题；再 2023-24、2022。**"跨卷同型题索引"放最前面**（哪些题三卷同型）。
6. `## 附录 · 三卷 Q1（讲义外）`：三卷 Web 题全收，英文作答；Flask 题给**可运行代码**（含 sqlite3 参数化查询防注入）；HTML 题给完整文档；CSS/JS/DOM/属性类题给简明定义 + 小例子。Web 术语就地解释，不回链 definition.md。

ERD 题（每题 8 分）额外要求：
- Mermaid `erDiagram` 代码块（Obsidian 原生渲染）+ **实体/联系/基数文字表** + **假设清单**（题目要求 "list all assumptions"）+ 对应 `CREATE TABLE` DDL（8 分）。
- Mermaid 语法示例（避免报错）：`erDiagram` / `CUSTOMER ||--o{ ORDER : places`（`||--o{` 表示 1:M）。

## 6. 语言与排版

- 中文讲解 + 英文术语/英文可背定义；`exam.md` 答案正文 **英文**，其余中文。
- 数学用 `$...$` / `$$...$$`；关系代数用 $\sigma_\alpha(R)$、$\pi_X(R)$、$R \bowtie S$；讲义 bowtie `▷◁` 统一写 `\bowtie`。
- **不用 Obsidian callout**（不写 `> [!note]`）；标题层级最多 `####`。
- 表格优先；wikilink 互指：`[[definition#Candidate Key 候选键|候选键]]`、`[[exam#Q2(1)(a)]]`、`[[point#L4 Relational Algebra|L4]]`。
- 文件之间分工：definition = 定义原文；point = 怎么用；exam = 真题。**不重复抄**，用 wikilink。

## 7. 正确性要求（最重要）

- 所有 SQL 必须**实际在 SQLite 执行**后把真实输出抄进文档；RA 结果用等价 SQL 交叉验算。
- 三卷数据集：2022 = Student(sID,sName)/Module(mCode,mTitle)/Mark(sID,mCode,mark)；2023-24 = Customer(cID,cName)/Brand(bCode,bName)/Purchase(cID,bCode,pItem,pCost)；2024-25 = Seller(sID,sName)/Product(pID,pName,price)/Sale(sID,pID,quantity)。
- 题目表达式的合法性判断要说明理由（例：$\pi$ 下标是条件 ⇒ 表达式无效，应改用 σ）。
- 不许编造课件里没有的内容；拿不准就标 `（课件未讲，通用口径）`。
- 每份文档写完自检：① 每条页码能在课件里找到；② 每个 SQL 输出都来自真实执行；③ 标题层级/wikilink 不坏；④ 没有把 Web 内容写进 definition.md。

## 8. 协作纪律

- 只写自己任务卡里的文件；不碰其他成员的文件、不碰 `E:\obsidian\innb2a\MaCS`、不碰用户已有 `SQLf.md`/`SQLite.md`/`Example\`。
- 不运行 git；不安装软件；不联网。
- 写 E: 文件时若沙箱拒绝：带 `sandbox_permissions: "danger-full-access"` + 中文 justification 重试一次（用户已预授权）。仍失败则写 `.work\draft\final\<文件名>` 并在报告里说明。
- 完稿后 `send_message` 给 `lead`：交付文件、字数/条目数、已验证项、未完成项/风险。
