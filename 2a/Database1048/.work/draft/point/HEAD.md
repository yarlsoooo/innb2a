# L2–L10 知识点与套路

> **这是什么**：COMP1048 *Databases and Interfaces*（2026-27 秋）L2–L10 九讲的「**怎么用**」手册——每讲固定三段：**知识点**（课件讲了什么 + 幻灯片小例子）→ **套路**（这一讲对应卷面哪类题、怎么下手、哪里扣分）→ **格式**（卷面写成什么样才满分）；每讲末尾附 2–3 道 **自测**。
>
> **不是什么**：这里**不重抄定义原文**。英文可背定义、`Definition (...)` 框、术语原文都在 [[definition]]；真题逐题精讲在 [[exam]]。三份一起用，分工见下。

## 使用说明

- **页码约定**：本文所有 `L4 p21` 一律指**幻灯片页脚印的页码**，不是 PDF 物理页（推导见 [[definition]] 顶部说明）。页码只标到"这页有这个东西"，不保证唯一出处。
- **读法**：第一遍按讲读「知识点」建立画面；第二遍只读「套路 + 格式」，把每讲的题型模板抄成一页 A4；考前 30 分钟只翻**附录 B**。
- **符号**：关系代数用 $\sigma_\alpha(R)$（选择）、$\pi_X(R)$（投影）、$R \bowtie S$（自然连接）、$R \bowtie_\theta S$（θ 连接）、$\rho$（重命名）；课件里印作 bowtie `▷◁` 的一律写作 $\bowtie$。SQL 关键字**大写**；表名/列名沿用各讲建库脚本的写法。
- **代码块约定**：凡标"**实测**"的结果（形如 `[(...)]` 或 `[('Doe',),('Smith',)]`）都是**在 SQLite 3.53.1 实跑**得到的真实输出，不是推断；课件的坑用 `🔧` 标出。
- **不用 callout**：本文一律用普通引用块 `>` 与表格，方便在 Obsidian / 手机端遮答案自测。

## 三份文档怎么分工

| 文档 | 背什么 | 什么场景打开 |
| --- | --- | --- |
| [[definition]] | **是什么**：术语英文原文、`Definition` 框逐字、页码 | 名词解释、写 DDL 前确认约束怎么措辞 |
| **point**（本文） | **怎么用**：步骤、模板、执行顺序、扣分点 | 刷题前 5 分钟、考场下笔前 |
| [[exam]] | **真题**：三卷逐题英文作答 + 得分点 + SQLite 验证 | 考前一周整套模拟 |

复习顺序：**definition → point → exam**；考前最后 30 分钟只看本文附录 B。

## 九讲地图（卷面分值锚点）

| 讲 | 讲义 | 主要卷面位置 | 占分（三卷取最大） |
| --- | --- | --- | --- |
| L2 | Introduction to Databases and Networking | Q2(d) 简答（ANSI/SPARC、DBMS 优势）；Q1(a) 网络常识 | 3 |
| L3 | Relational Model | 支撑 Q3(b) DDL 的 PK/FK；Q2 键判断 | ~4（并入 DDL） |
| L4 | Relational Algebra | **Q2(a) RA 求值 6 分**（三卷固定） | 6 |
| L5 | Entity Relationship Modelling | Q3(a) ERD 8 分 | 8 |
| L6 | Draw ER Diagram | Q3(a) ERD 8 分（画法 + M:M 拆解） | 8 |
| L7 | SQL 1: CREATE and DROP | **Q3(b) DDL 8 分** | 8 |
| L8 | SQL 2: INSERT and SELECT | Q2(b) SQL 输出；Q3(b) 里的 INSERT | 2–8 |
| L9 | SQL 3: Alias / Subqueries / Aggregate / Grouping | Q2(b)(c) SQL 输出与编写；Q3(c) 4 分 | 6 |
| L10 | SQL 4: Join / Update / Delete / Transactions | Q2(b) 输出、Q2(d) 事务 3 分、Q3(c) | 6 |

> 三卷结构完全一致（各 50 分）：**Q1 Web 15 分**（讲义缺失，见 [[exam]] 附录）＋ **Q2 关系代数 / SQL / DBMS 15 分** ＋ **Q3 ERD 8 + DDL 8 + 查询 4 = 20 分**。换句话说：**本文 L4+L7 直接对应 14 分，L5+L6 对应 8 分，L9+L10 对应 6–8 分**，L2/L3 是这 20+ 分的"措辞地基"。

---
