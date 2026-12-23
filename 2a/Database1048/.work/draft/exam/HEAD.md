# COMP1048 DBI · Past Paper 精讲（exam.md）

> **终稿 v2.0**：三卷（2024-25 / 2023-24 / 2022）Section B/C 全收，加附录「三卷 Q1（Web Programming，讲义外）」。
> 分工：[[definition]] 背「是什么」，[[point]] 背「怎么用」，本文件是**真题 + 考场写法**（原题 → 英文答案 → 得分点 → 中文批注 → 常见错误 → 实测验证 → 讲义页）。

**卷源（三份 PDF 都在 `exam\`）**

| 卷 | 文件 | 卷头信息 | 总分 |
| --- | --- | --- | --- |
| 2024-25 | `COMP1048_2425_Exam.pdf`（COMP1048-E1） | *A Level 2 Module, Autumn 2024/25 — Databases and Interfaces*，Two hours，Answer ALL questions | 50 |
| 2023-24 | `COMP1048-AE1DBI-Exam-2023-2024.pdf` | *A LEVEL 1 MODULE, Autumn SEMESTER 2023-2024 — Database and Interfaces*，Two Hours | 50 |
| 2022 | `COMP1048-2022_Exam.pdf` | *A LEVEL 1 MODULE, Autumn SEMESTER 2022-2023* | 50 |

**另两卷与本卷的关系**：三卷**结构完全同构**——Q1 Web（15）+ Q2 关系代数/SQL/理论（15，固定 `1+2+3` + `2` + `4` + `3`）+ Q3 ERD/DDL/查询（20，固定 `8+8+4`）。所以本文把三卷对应小题**并排讲解**，一套套路打三卷。
`final test\` 下三份与 `exam\` 下三份**字节级重复**，不另做。

**覆盖口径**：正文只收「所需知识点在 L2–L10 讲义里真讲过」的题。三卷 Q1（Web Programming，15 分/卷，合计 45 分 = 30%）因 HTML/CSS/JS/Flask/DOM 讲义缺失，按约定**整段移入附录**，正文不收；附录里英文作答 + 可运行代码。

**答案语言**：英文作答（考场语言）+ 中文批注（思路 / 得分点 / 易错）。

**符号说明**（与 [[definition]] 一致）：讲义 L4 的 bowtie `▷◁` 统一写 $R \bowtie S$；$\sigma_\alpha(R)$ 下标是**条件**，$\pi_X(R)$ 下标是**属性集**；$\cap$ 与 $\cup$ 都要求 **union-compatible**（属性数相同 + 对应属性同域，L4 p16）。

**验证口径（全文硬约束）**：所有 SQL 都用 `C:\Users\SLR\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（Python 3.12.14，自带 SQLite **3.53.1**）在内存库里**真实执行**，输出原样抄录（`[(…)]` 为 Python repr 的真实结果）。三卷数据集的建库脚本共 **75 条 SQL 全部执行成功、0 失败**；关系代数结果用等价 SQL 交叉验算；Web 附录的 HTML/Flask 代码共 **35 项检查全部通过**（详见附录）。

## 三卷总览

| 卷 | 学期 | Q1 Web | Q2 关系代数 / SQL / 理论（15） | Q3 ER 设计（20） | 合计 |
| --- | --- | --- | --- | --- | --- |
| 2024-25 | Autumn 2024/25 | 15（→ 附录） | RA `6` + SQL 输出 `2` + SQL 编写 `4` + ANSI/SPARC `3` | 奥运 ERD `8` + DDL `8` + Top-3 金牌 `4` | 50 |
| 2023-24 | Autumn 2023-24 | 15（→ 附录） | RA `6` + SQL 输出 `2` + SQL 编写 `4` + 事务 `3` | GRP ERD `8` + DDL `8` + 平均分 `4` | 50 |
| 2022 | Autumn 2022-23 | 15（→ 附录） | RA `6` + SQL 输出 `2` + SQL 编写 `4` + DBMS 优势 `3` | 学术会议 ERD `8` + DDL `8` + 录用论文 `4` | 50 |

三卷共同点（复习性价比最高）：**Q2(1) 关系代数 6 分 + Q3 ERD 8 分 + Q3 DDL 8 分 = 22 分/卷的固定套路**，三卷只换数据集和业务场景。

## 按讲学分值分布

| 讲 | 内容 | 2024-25 | 2023-24 | 2022 | 三卷合计 | 卷面位置 |
| --- | --- | --- | --- | --- | --- | --- |
| L2 | Introduction to Databases and Networking（DBMS、ANSI/SPARC、TCP/IP、URL、HTTP） | 3 | – | 3 | **6** | 2024-25 Q2(4)；2022 Q2(d) |
| L3 | Relational Model（关系、键、完整性） | – | – | – | **0**（隐含） | 隐含在 Q3(b) DDL 的 PK/FK 里 |
| L4 | Relational Algebra（σ π × ⋈ ∪ ∩ − ρ） | 6 | 6 | 6 | **18** | 三卷 Q2(1)/Q2(a) 的 `1+2+3` |
| L5 + L6 | ER Modelling + Draw ER Diagram | 8 | 8 | 8 | **24** | 三卷 Q3(1)/Q3(a) 的 8 分 ERD |
| L7 | SQL 1: Create and Drop（DDL / PK / FK / 参照完整性） | 8 | 8 | 8 | **24** | 三卷 Q3(2)/Q3(b) 的 8 分 DDL |
| L8 | SQL 2: Insert and Select（SELECT / WHERE / DISTINCT / ORDER BY） | 0（前置） | 0（前置） | 0（前置） | **0**（前置） | 作为 L9 题的前置知识 |
| L9 | SQL 3（别名 / 子查询 / 聚合 / GROUP BY / HAVING / LIMIT） | 10 | 10 | 10 | **30** | 三卷 Q2(2)(3)、Q2(b)(c)、Q3(c) |
| L10 | SQL 4（JOIN / UPDATE / DELETE / 事务） | 0（JOIN 并入 L9 题） | 3 | – | **3** | 2023-24 Q2(d) 事务；NATURAL/INNER JOIN 用于 Q2(2)(3) |
| — | Q1 Web Programming（**讲义外**） | 15 | 15 | 15 | **45** | 全部在附录 |

> 150 分总盘：Web 45（30%）> L9 30（20%）> L5+L6 / L7 各 24（16%+16%）> L4 18（12%）> L2+L10 9（6%）。
> 结论：**Q1 附录值得单独练**（30%），正文部分 **ERD + DDL（32 分）+ 关系代数（18 分）+ 聚合查询（30 分）= 80 分** 是稳拿区。

## 跨卷同型题索引（先看这张，再看各卷）

| # | 同型题 | 2024-25 | 2023-24 | 2022 | 一句话套路 |
| --- | --- | --- | --- | --- | --- |
| 1 | RA 单条件 `σ`／合法性 1 分 | Q2(1)(a)：π 下标塞了条件 ⇒ **表达式无效** | Q2(a)(i)：`price` 不是 Purchase 的属性 ⇒ **无效**（应为 `pCost`） | Q2(a)(i)：合法 σ，直接算 | **先核 schema 再动手**；三卷的 1 分题都在考「表达式合法吗」 |
| 2 | `π( R ⋈ σ( S ) )` 2 分 | Q2(1)(b) | Q2(a)(ii) | Q2(a)(ii) | 写中间表：σ 结果 → ⋈ 结果 → π 结果 |
| 3 | 两个 π 结果做 `∪`／`∩` 3 分 | Q2(1)(c) `∩` ⇒ 空集 | Q2(a)(iii) `∪` ⇒ {John, Tom} | Q2(a)(iii) `∪` ⇒ {Mike, Tom} | **union-compatible** 一句话能换第 3 分 |
| 4 | SQL 输出 2 分 | Q2(2)：NATURAL JOIN + GROUP BY + MAX + ORDER BY | Q2(b)：`NOT IN` 子查询 + DISTINCT | Q2(b)：`NOT IN` + ORDER BY | 先手算子查询的集合，再筛 |
| 5 | SQL 编写 4 分 | Q2(3)：`SUM(quantity*price)` 收入合计 | Q2(c)：每客户花钱最多的品牌（分组后取最大） | Q2(c)：每人平均分 + 极差 | `GROUP BY` → 聚合 → `HAVING`/子查询筛 |
| 6 | 理论 3 分 | Q2(4)：ANSI/SPARC 三层 | Q2(d)：事务 / ACID | Q2(d)：DBMS 相对自建存储的优势 | 分点写，**每分一个关键词** |
| 7 | ERD 8 分 | Q3(1)：奥运 | Q3(a)：GRP 模块 | Q3(a)：学术会议 | 名词→实体、动词→联系、**M:M 拆连接实体**、核 PK/基数 |
| 8 | DDL 8 分 | Q3(2)：奥运库 | Q3(b)：GRP 库 | Q3(b)：会议库 | `CREATE TABLE` + `PRIMARY KEY` + `FOREIGN KEY … REFERENCES` + `ON DELETE/UPDATE` |
| 9 | Q3(c) 4 分 | Q3(3)：金牌数 Top-3（ORDER BY + LIMIT） | Q3(c)：团队平均分 ≥ 70 | Q3(c)：所有评审都 positive 的论文 | 聚合 + `HAVING`／**全称条件用 `NOT EXISTS`** |
| 10 | Q1 Web 15 分 | 附录 A1 | 附录 A2 | 附录 A3 | HTML 结构 / Flask 取表单 / 参数化查询 |

## 三卷映射表（小题 → 分值 → 知识点 → 讲与页）

### 2024-25 卷

| 小题 | 分值 | 知识点 | 讲与页 |
| --- | --- | --- | --- |
| Q2(1)(a) | 1 | π 与 σ 的分工；表达式合法性判断 | L4 p8（σ）、p12（π） |
| Q2(1)(b) | 2 | $\sigma\to\bowtie\to\pi$ 求值链 | L4 p8、p21、p12 |
| Q2(1)(c) | 3 | 两次自然连接 + 投影后求交；union-compatible | L4 p18、p21、p16、p8、p12 |
| Q2(2) | 2 | NATURAL JOIN 链 + GROUP BY + MAX + ORDER BY DESC | L10 p20–p21、L9 p28、p22、L8 p16 |
| Q2(3) | 4 | INNER JOIN + `SUM(quantity*price)` + GROUP BY | L10 p13、L9 p22、p28 |
| Q2(4) | 3 | ANSI/SPARC 三层架构 | L2 **p12–p13** |
| Q3(1) | 8 | ERD：实体/属性/基数，M:M 拆成两条 1:M | L5 p9–p18、L6 p4、p28、p37 |
| Q3(2) | 8 | DDL：PK / FK / 参照完整性 / 假设清单 | L7 p8、p14、p23–p28、p32 |
| Q3(3) | 4 | GROUP BY + COUNT + ORDER BY DESC + LIMIT | L9 p22、p28、p21、L8 p16 |

### 2023-24 卷

| 小题 | 分值 | 知识点 | 讲与页 |
| --- | --- | --- | --- |
| Q2(a)(i) | 1 | σ；**属性名合法性**（`price` ≠ Purchase 的属性） | L4 p8、L3 p5 |
| Q2(a)(ii) | 2 | $\sigma\to\bowtie\to\pi$（同上卷同型） | L4 p8、p21、p12 |
| Q2(a)(iii) | 3 | 两次 ⋈ + π 后求**并**；union-compatible | L4 p15、p16、p21、p8、p12 |
| Q2(b) | 2 | `NOT IN` 子查询 + DISTINCT | L9 p11–p13、L8 p15 |
| Q2(c) | 4 | GROUP BY + SUM + HAVING + 相关子查询（每组取最大） | L9 p22、p28、p30、p8 |
| Q2(d) | 3 | 事务定义、ACID、使用场景 | L10 **p36–p38** |
| Q3(a) | 8 | ERD：1:M、1:1、M:M 拆解（评估关系） | L5 p15–p18、L6 p26–p33、p37 |
| Q3(b) | 8 | DDL：PK / FK / ON DELETE / CHECK | L7 p14、p23–p28、p32 |
| Q3(c) | 4 | JOIN + GROUP BY + HAVING AVG | L9 p22、p28、p30–p31 |

### 2022 卷

| 小题 | 分值 | 知识点 | 讲与页 |
| --- | --- | --- | --- |
| Q2(a)(i) | 1 | σ 单条件（合法题） | L4 p8 |
| Q2(a)(ii) | 2 | $\sigma\to\bowtie\to\pi$（同上） | L4 p8、p21、p12 |
| Q2(a)(iii) | 3 | 两次 ⋈ + π 后求并；union-compatible | L4 p15、p16、p21、p8、p12 |
| Q2(b) | 2 | `NOT IN` 子查询 + 自然连接 + ORDER BY | L9 p13、L10 p20、L8 p16 |
| Q2(c) | 4 | AVG + `MAX-MIN` 极差 + GROUP BY | L9 p22、p25、p28 |
| Q2(d) | 3 | DBMS 相对自建存储的优势（文件存储的 7 个问题） | L2 p6–p11 |
| Q3(a) | 8 | ERD：M:M（作者-论文、评审-论文）、1:1（评审-意见） | L5 p18、L6 p26–p29、p33、p37 |
| Q3(b) | 8 | DDL：复合 FK、UNIQUE、CHECK | L7 p14、p23–p28、p32 |
| Q3(c) | 4 | 全称条件「所有评审 positive」→ NOT EXISTS / HAVING | L9 p15、p30–p31 |

