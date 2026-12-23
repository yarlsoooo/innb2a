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

---

## 建库脚本（2024-25 卷：Seller / Product / Sale）

> 卷面只给三张表的数据，**没给主键/外键声明**；下面按 L3 的「每个关系必须有主键 + 外键指向父关系的候选键」补全，并显式打开 SQLite 外键检查（L7 讲的坑）。

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE Seller (
    sID   INTEGER PRIMARY KEY,
    sName TEXT NOT NULL
);

CREATE TABLE Product (
    pID   INTEGER PRIMARY KEY,
    pName TEXT NOT NULL,
    price INTEGER NOT NULL
);

CREATE TABLE Sale (
    sID      INTEGER NOT NULL,
    pID      INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    PRIMARY KEY (sID, pID),
    FOREIGN KEY (sID) REFERENCES Seller(sID)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (pID) REFERENCES Product(pID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

INSERT INTO Seller  VALUES (1,'Alan'),(2,'Bob'),(3,'Carl');
INSERT INTO Product VALUES (1,'Desk',100),(2,'Eraser',5),(3,'Folder',10);
INSERT INTO Sale    VALUES (1,1,10),(1,3,100),(2,2,1000),(2,3,10000),
                            (3,1,1),(3,2,2),(3,3,5);
```

**卷面数据（原样）**

*Seller*

| sID | sName |
| --- | --- |
| 1 | Alan |
| 2 | Bob |
| 3 | Carl |

*Product*

| pID | pName | price |
| --- | --- | --- |
| 1 | Desk | 100 |
| 2 | Eraser | 5 |
| 3 | Folder | 10 |

*Sale*

| sID | pID | quantity |
| --- | --- | --- |
| 1 | 1 | 10 |
| 1 | 3 | 100 |
| 2 | 2 | 1000 |
| 2 | 3 | 10000 |
| 3 | 1 | 1 |
| 3 | 2 | 2 |
| 3 | 3 | 5 |

> **本卷数据干净**：Seller/Product/Sale 三表数据与 PK/FK 假设一致，无需修补（另两卷有卷面数据瑕疵，见各自建库脚本）。下面正文的每条 SQL 都在这个库上实测。

---

# 2024-25 · Section B ［15 marks］

## Q2(1) ［1 + 2 + 3 = 6 marks］

**Question.**

Write down the results of the following relational algebra expressions. If an expression is not valid, please explain the reason why.

a) $\pi_{\,sID = 1 \ \text{and}\ quantity > 100}(Sale)$ ［1 Mark］
b) $\pi_{sName}(Seller \bowtie \sigma_{quantity > 1000}(Sale))$ ［2 Marks］
c) $\pi_{sName}(Seller \bowtie \sigma_{quantity < 200 \ \text{and}\ pID=3}(Sale)) \ \cap\ \pi_{sName}(Seller \bowtie \sigma_{quantity > 100 \ \text{and}\ pID = 2}(Sale))$ ［3 Marks］

---

### Q2(1)(a) ［1 mark］

**Answer.**

The expression is **not valid**. $\pi$ is the **projection** operator: its subscript must be a **list of attributes**, i.e. $\pi_X(R)$ where $X \subseteq$ attributes of $R$. Here the subscript is a **boolean predicate**, which is the form required by **selection** ($\sigma$). The expression should be written as:

$$\sigma_{sID=1 \ \wedge\ quantity>100}(Sale)$$

If it is read as that selection, the result is **the empty relation** $\varnothing$: the only tuples in $Sale$ with $sID=1$ are $(1,1,10)$ and $(1,3,100)$, and neither has $quantity>100$ (note $100 \not> 100$).

**得分点**：1 分全给"**下标应为属性集、条件属于 σ**"；只写"结果为空/无答案"而不指出 π 误用 → 0 分（题目明说 *explain the reason why*）。

**中文批注**：这是三卷每年都出现的同一陷阱——把 $\sigma$ 的条件塞进了 $\pi$ 的下标。答题模板固定两句：(1) π 的下标必须是属性集；(2) 应改用 σ，并顺手给出改写式。边界值 `100` 不满足 `> 100`，别在这里翻车。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| `Result: ∅`（只报空集，不解释 π 误用） | **0 / 1**（题目要求 explain the reason） |
| `π needs a condition, so it's σ` → **然后代错数据说结果为 (1,3,100)** | **0 / 1**（理由对、结果错，1 分题只给一处） |
| `Invalid: π's subscript must be a set of attributes; it should be σ_{sID=1 ∧ quantity>100}(Sale), giving ∅` | **1 / 1** |
| `It is valid and returns nothing` | **0 / 1**（把"空结果"当"表达式合法"） |

**验证（SQLite 3.53.1）**：`SELECT * FROM Sale WHERE sID=1 AND quantity>100;` → `[]`（0 行）；`SELECT * FROM Sale WHERE sID=1;` → `[(1,1,10),(1,3,100)]`。

**来源**：L4 p8（selection 定义）、p12（projection 定义）。

---

### Q2(1)(b) ［2 marks］

**Answer.**

Step 1 — selection:

$\sigma_{quantity>1000}(Sale)$

| sID | pID | quantity |
| --- | --- | --- |
| 2 | 3 | 10000 |

（只有 $10000 > 1000$；注意 $1000 \not> 1000$。）

Step 2 — natural join on the common attribute `sID`:

$Seller \bowtie \sigma_{quantity>1000}(Sale)$

| sID | sName | pID | quantity |
| --- | --- | --- | --- |
| 2 | Bob | 3 | 10000 |

Step 3 — projection on `sName`:

$\pi_{sName}(Seller \bowtie \sigma_{quantity>1000}(Sale))$

| sName |
| --- |
| Bob |

**Answer: a single tuple, `Bob`.**

**得分点**：中间关系对（σ 结果 + ⋈ 结果）给 1 分，最终 `Bob` 给 1 分；只写 `Bob` 无过程 → 最多 1 分。

**中文批注**：自然连接只按**同名属性**等值连接——这里只有 `sID` 同名，`pID`/`quantity` 不同名，所以保留两列。答题时把 σ 那一步的中间表写出来最稳，也顺便证明你没把 `1000` 当合格值。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只写 `Bob`，无中间步骤 | **1 / 2** |
| 把 `quantity > 1000` 判成含 `1000` ⇒ `{Bob}`（结果碰巧对，理由错） | **1 / 2**（改卷按过程给分） |
| 用 θ 连接 `Seller ⋈_{Seller.sID=Sale.sID}` 但漏拆列/写错表名 | **1 / 2** |
| 结果写成两行（如 `Bob, Carl`） | **0 / 2**（说明 σ 或 ⋈ 判错） |

**验证（SQLite）**：`SELECT DISTINCT s.sName FROM Seller s JOIN Sale a ON s.sID=a.sID WHERE a.quantity>1000;` → `[('Bob',)]`。

**来源**：L4 p8、p12、p21（Natural Join，含 "automatically sets values equal when attribute names are the same"）。

---

### Q2(1)(c) ［3 marks］

**Answer.**

**Operand 1** — $\pi_{sName}(Seller \bowtie \sigma_{quantity<200 \ \wedge\ pID=3}(Sale))$

$\sigma_{quantity<200 \ \wedge\ pID=3}(Sale)$:

| sID | pID | quantity |
| --- | --- | --- |
| 1 | 3 | 100 |
| 3 | 3 | 5 |

after $Seller \bowtie$ and $\pi_{sName}$:

| sName |
| --- |
| Alan |
| Carl |

**Operand 2** — $\pi_{sName}(Seller \bowtie \sigma_{quantity>100 \ \wedge\ pID=2}(Sale))$

$\sigma_{quantity>100 \ \wedge\ pID=2}(Sale)$:

| sID | pID | quantity |
| --- | --- | --- |
| 2 | 2 | 1000 |

after $Seller \bowtie$ and $\pi_{sName}$:

| sName |
| --- |
| Bob |

**Intersection** — both operands are relations over the single attribute `sName`, so they are **union-compatible** (same number of attributes, corresponding attributes have the same domain, L4 p16) and $\cap$ is applicable:

$\{Alan, Carl\} \cap \{Bob\} = \varnothing$

**Answer: the empty relation (no tuples).**

**得分点**：1 分 operand 1 = {Alan, Carl}（漏掉 Carl 的 `quantity=5` 就只剩 1 分里的一半）、1 分 operand 2 = {Bob}、1 分"交集为空 + 指出两个 π 结果同构（union-compatible）"。三分题里写一句 union-compatible 往往是第 3 分。

**中文批注**：三个坑——① `pID=3` 与 `pID=2` 别串行；② `quantity<200` 要收 `5` 这种小值（Carl 的 1 和 2 是 pID=1/2，不算）；③ 交集是**集合**运算，`Alan`、`Carl`、`Bob` 无交集 ⇒ 空，不要为了"看起来有答案"硬凑。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 漏掉 Carl ⇒ operand 1 = {Alan}，最后仍答 ∅ | **2 / 3**（少了 operand 1 那一分） |
| 两个操作数都算对，但交集答"∅（因为两个关系不能交）" | **2 / 3**（结论对、理由错；第 3 分看理由） |
| 把 ∩ 当并集 ⇒ 答 {Alan, Carl, Bob} | **2 / 3**（operand 分拿到，运算符分丢） |
| 只写 ∅，不给任何中间表 | **1 / 3**（只能拿到"结论"的同情分，过程分全丢） |

**验证（SQLite）**：operand1 → `[('Alan',),('Carl',)]`；operand2 → `[('Bob',)]`；交集 → `[]`。

**来源**：L4 p18（Intersection 定义 + union-compatible 要求）、p21（Natural Join）、p12（Projection）、p8（Selection）。

---

## Q2(2) ［2 marks］

**Question.**

What is the output of the following SQL query:

```sql
SELECT sName, pName, MAX(quantity) AS 'Sold'
FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
GROUP BY sID
ORDER BY sID DESC;
```

［2 marks］

**Answer.**

**Step 1 — build the joined relation.** `Sale NATURAL JOIN Seller` joins on the only same-named column `sID`; the result is then `NATURAL JOIN Product` on `pID` (L10 p20: with several tables the joins are performed in the order written in `FROM`). The joined relation has the columns `sID, pID, quantity, sName, pName, price` and 7 tuples:

| sID | pID | quantity | sName | pName | price |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 10 | Alan | Desk | 100 |
| 1 | 3 | 100 | Alan | Folder | 10 |
| 2 | 2 | 1000 | Bob | Eraser | 5 |
| 2 | 3 | 10000 | Bob | Folder | 10 |
| 3 | 1 | 1 | Carl | Desk | 100 |
| 3 | 2 | 2 | Carl | Eraser | 5 |
| 3 | 3 | 5 | Carl | Folder | 10 |

**Step 2 — `GROUP BY sID`.** Three groups are formed. `quantity` is aggregated with `MAX`; `sName` and `pName` are **bare columns** (they are neither aggregated nor in `GROUP BY`). Standard SQL would reject that (L9 p28: *"any column in the SELECT list that is not an aggregate function must be included in the GROUP BY clause"*), but **SQLite special-cases `min()`/`max()`**: when there is exactly one `min()`/`max()` aggregate, every bare column takes its value **from the input row that supplied the maximum**. So for each seller the result row is the seller's **largest single sale**:

| group `sID` | tuples in the group (product, quantity) | `MAX(quantity)` | row that supplied it | `sName` | `pName` |
| --- | --- | --- | --- | --- | --- |
| 1 | (Desk, 10), (Folder, 100) | 100 | (Folder, 100) | Alan | Folder |
| 2 | (Eraser, 1000), (Folder, 10000) | 10000 | (Folder, 10000) | Bob | Folder |
| 3 | (Desk, 1), (Eraser, 2), (Folder, 5) | 5 | (Folder, 5) | Carl | Folder |

**Step 3 — `ORDER BY sID DESC`.** Descending seller id ⇒ `sID` 3, 2, 1. The output is:

| sName | pName | Sold |
| --- | --- | --- |
| Carl | Folder | 5 |
| Bob | Folder | 10000 |
| Alan | Folder | 100 |

**得分点**：2 分 = **1 分**「正确分成 3 组、每组 `MAX` 值 5 / 10000 / 100 都对」+ **1 分**「裸列值归属于取最大值的那一行（`pName` = Folder、`sName` 与组对应）且按 `sID DESC` 排成 3-2-1」。只给三个数字不给名字、或顺序反了，都只拿 1 分。

**中文批注**：这是三卷里唯一一道「标准 SQL 会报错、SQLite 却能跑」的题。三个坑：① 按 L9 p28 的规则，`sName`/`pName` 不在 `GROUP BY` 里，标准 SQL 直接报错——但 SQLite 对 `max()` 有裸列特例，答题时点一句 *"SQLite's special handling of bare columns with `MAX()`"* 最稳；② `NATURAL JOIN` 链按 `FROM` 从左到右，先 `sID` 再 `pID`；③ `ORDER BY sID DESC` 是 3→2→1，别顺手按 `sName` 排。本题每个卖家最大销量都落在 `pID=3`，所以 `pName` 全是 Folder——这不是巧合，换成另一个数据集就会变。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 结果表数值对（5 / 10000 / 100），但 `pName` 漏写或写错（如按字母序瞎填 Desk/Eraser） | **1 / 2** |
| 按 `sID` **升序**排（Alan 第一行） | **1 / 2** |
| 当成"报错、这条 query 不合法"就不给输出 | **1 / 2**（理由对了一半，但没给 SQLite 实际输出） |
| `Sold` 写成 `SUM(quantity)`（110 / 11000 / 8）或 `AVG` | **0 / 2** |
| 只写 `Bob | Folder | 10000`（只报最大值那一行，漏另两个卖家） | **1 / 2** |
| 三组都对但把 `GROUP BY sID` 理解成按 `sName` 分组（结果碰巧一样） | **1 / 2**（过程分看分组依据） |

**验证（SQLite 3.53.1）**：

```sql
-- 中间：自然连接后的 7 行
SELECT Sale.sID, Sale.pID, Sale.quantity, Seller.sName, Product.pName, Product.price
FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
ORDER BY Sale.sID, Sale.quantity;
```

→ `[(1, 1, 10, 'Alan', 'Desk', 100), (1, 3, 100, 'Alan', 'Folder', 10), (2, 2, 1000, 'Bob', 'Eraser', 5), (2, 3, 10000, 'Bob', 'Folder', 10), (3, 1, 1, 'Carl', 'Desk', 100), (3, 2, 2, 'Carl', 'Eraser', 5), (3, 3, 5, 'Carl', 'Folder', 10)]`

```sql
-- 原题 query
SELECT sName, pName, MAX(quantity) AS 'Sold'
FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
GROUP BY sID
ORDER BY sID DESC;
```

→ `[('Carl', 'Folder', 5), ('Bob', 'Folder', 10000), ('Alan', 'Folder', 100)]`

```sql
-- 交叉验算：把 sID 也选出来，确认是三组三行
SELECT sID, sName, pName, MAX(quantity) AS 'Sold'
FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
GROUP BY sID
ORDER BY sID DESC;
```

→ `[(3, 'Carl', 'Folder', 5), (2, 'Bob', 'Folder', 10000), (1, 'Alan', 'Folder', 100)]`

**来源**：L10 p20（NATURAL JOIN 按同名属性自动连接；多表按 FROM 顺序）、p21（NATURAL JOIN 例）；L9 p28（GROUP BY 与非聚合列的规则）、p22（MAX）；L8 p16（ORDER BY / DESC）。

---

## Q2(3) ［4 marks］

**Question.**

Write a SQL query to list the names of all sellers along with the total sales revenue they have generated from the sales of all products. ［4 marks］

**Answer.**

Revenue of one sale row is `quantity × price`, so three tables must be joined (`Sale` gives the quantity, `Product` gives the price) and the products are then summed per seller:

```sql
SELECT s.sName,
       SUM(a.quantity * p.price) AS totalRevenue
FROM Seller s
JOIN Sale a    ON a.sID = s.sID
JOIN Product p ON p.pID = a.pID
GROUP BY s.sID, s.sName;
```

Intermediate per-sale revenue (7 rows):

| sName | pName | quantity | price | quantity × price |
| --- | --- | --- | --- | --- |
| Alan | Desk | 10 | 100 | 1000 |
| Alan | Folder | 100 | 10 | 1000 |
| Bob | Eraser | 1000 | 5 | 5000 |
| Bob | Folder | 10000 | 10 | 100000 |
| Carl | Desk | 1 | 100 | 100 |
| Carl | Eraser | 2 | 5 | 10 |
| Carl | Folder | 5 | 10 | 50 |

Grouped result:

| sName | totalRevenue |
| --- | --- |
| Alan | 2000 |
| Bob | 105000 |
| Carl | 160 |

**Answer (robust variant, also full marks).** "**all** sellers" is best guaranteed with `LEFT JOIN`, so a seller with no sale still appears with revenue 0:

```sql
SELECT s.sName,
       COALESCE(SUM(a.quantity * p.price), 0) AS totalRevenue
FROM Seller s
LEFT JOIN Sale a    ON a.sID = s.sID
LEFT JOIN Product p ON p.pID = a.pID
GROUP BY s.sID, s.sName;
```

On this data set both queries return exactly the same three rows (every seller has sales).

**得分点**：4 分 = **1 分** 三表连接正确（`Sale.sID = Seller.sID` 且 `Sale.pID = Product.pID`）+ **1 分** 收入表达式 `quantity * price`（在 `SUM` 里面乘）+ **1 分** `GROUP BY` 汇总每个卖家 + **1 分** 输出 seller 名 + 总额，且覆盖"所有 seller"（`LEFT JOIN` 或说明数据里每个卖家都有销售）。

**中文批注**：两条硬规矩：① **先乘再 SUM**——`SUM(quantity * price)` 才对；写成 `SUM(quantity) * SUM(price)` 会得到 $\sum q \times \sum p$，本题是 $1111 \times 115$ 级别的离谱数字（Bob 会变 100 万级）。② `GROUP BY s.sID` 比 `GROUP BY s.sName` 稳（名字重名时不会合并），但只写 `sName` 在 SQLite 里也能跑。③ 审题里的 "all sellers" 是加分点：写 `LEFT JOIN` + `COALESCE(...,0)` 能拿满，且不怕出现没有销售的卖家。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| `SUM(quantity) * SUM(price)` | **1 / 4**（连接对，聚合方式错） |
| 只 `SUM(quantity)`（把件数当收入） | **2 / 4**（连接 + GROUP BY 都拿分，收入公式丢） |
| 连接与求和都写对，但漏 `GROUP BY` | **2 / 4** |
| 三表 JOIN 但 `ON` 漏一个条件（交叉连接后再 `GROUP BY`） | **1 / 4**（数字被放大） |
| 用 `INNER JOIN` + `GROUP BY sName`（本题数据每个卖家都有销售） | **4 / 4** |
| 用 `Sale.price` 直接乘（Sale 没有 price 列，应有 `Product.price`） | **≤ 1 / 4** |

**验证（SQLite 3.53.1）**：

```sql
-- 中间：每一行的收入
SELECT s.sName, p.pName, a.quantity, p.price, a.quantity * p.price AS revenue
FROM Seller s JOIN Sale a ON a.sID = s.sID JOIN Product p ON p.pID = a.pID
ORDER BY s.sID, p.pID;
```

→ `[('Alan', 'Desk', 10, 100, 1000), ('Alan', 'Folder', 100, 10, 1000), ('Bob', 'Eraser', 1000, 5, 5000), ('Bob', 'Folder', 10000, 10, 100000), ('Carl', 'Desk', 1, 100, 100), ('Carl', 'Eraser', 2, 5, 10), ('Carl', 'Folder', 5, 10, 50)]`

```sql
-- 主答案（INNER JOIN）
SELECT s.sName, SUM(a.quantity * p.price) AS totalRevenue
FROM Seller s
JOIN Sale a ON a.sID = s.sID
JOIN Product p ON p.pID = a.pID
GROUP BY s.sID, s.sName
ORDER BY s.sID;
```

→ `[('Alan', 2000), ('Bob', 105000), ('Carl', 160)]`

```sql
-- 稳健写法（LEFT JOIN）
SELECT s.sName, COALESCE(SUM(a.quantity * p.price), 0) AS totalRevenue
FROM Seller s
LEFT JOIN Sale a ON a.sID = s.sID
LEFT JOIN Product p ON p.pID = a.pID
GROUP BY s.sID, s.sName
ORDER BY s.sID;
```

→ `[('Alan', 2000), ('Bob', 105000), ('Carl', 160)]`

**来源**：L10 p13（INNER JOIN + `ON`）、p15（多表 INNER JOIN）、p16–p17（LEFT JOIN，若严格要求"所有"）；L9 p22（`SUM` 等聚合函数）、p28（`GROUP BY`）。

---

## Q2(4) ［3 marks］

**Question.**

In three to five sentences, describe the three levels of the ANSI/SPARC architecture. ［3 marks］

**Answer.**

The ANSI/SPARC architecture divides a database system into three levels. **(1) The external level** is the level that database users interact with: it presents the data in a way end users can understand and abstracts away unnecessary complexity. **(2) The conceptual level** is primarily for database designers: it provides a holistic view of the entire database independent of the physical implementation, hiding details such as storage locations and data pathways. **(3) The internal level** is meant for system designers and deals with the physical storage of data: it focuses on how the data is stored and accessed, and optimises for speed and efficiency. The goal of the three levels is to **separate the user-facing external views from the physical implementation**, giving abstraction and independence between the levels so that a change made at one level does not affect the others.

Summary:

| level | for whom | what it describes |
| --- | --- | --- |
| **External** | end users / applications | the user-facing view(s) of the data; hides unnecessary complexity |
| **Conceptual** | database designers | a holistic logical view of the whole database, independent of physical implementation |
| **Internal** | system designers / DBAs | physical storage, how data is stored and accessed; performance optimisation |

**得分点**：3 分 = **每层 1 分**。每层的分要同时写出「**给谁看**」+「**描述什么**」两个关键词：external = users / understandable view；conceptual = designers / whole logical database independent of storage；internal = system designers / physical storage & access。最后一句"三个层次分离、提供独立性"是总收尾，通常算在第 3 分里。

**中文批注**：这是 L2 p12–p13 的原文题，背三句 + 一句目的即可（3–5 句的硬要求要满足，别写成一大段）。三个常见混淆：① external ≠ "外部程序"、conceptual ≠ "具体表结构"、internal ≠ "内网"；② 不要把三层和 OSI 七层/TCP-IP 混；③ 题目问 "three levels"，答题必须三个名字都出现（**External / Conceptual / Internal**），只写中文翻译可能不给分。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只列三个名字、完全不解释 | **1 / 3** |
| external 与 conceptual 的职责写反（把"整个数据库的逻辑视图"给 external） | **1–2 / 3** |
| 写成 OSI 七层 / TCP-IP 分层 | **0 / 3**（答非所问） |
| 只写两层，或第三层写成 "physical level" 但没解释 | **2 / 3** |
| 三层都写清 + 补一句 "data independence" | **3 / 3** |

**验证（课件原文核对，无 SQL 可跑）**：L2 p12 原文三句逐层对应——*"External level: This is the level that database users interact with…"*、*"Conceptual level: This part is primarily for database designers…"*、*"Internal level: This is meant for the system designers and deals with the physical storage of data…"*，p13 是 Figure 5 的三层示意图。本文答案与 p12 逐句一致，未加入课件外内容。

**来源**：L2 **p12**（三层定义）、**p13**（Figure 5 示意图）。

---

# 2024-25 · Section C ［20 marks］

> 场景：巴黎奥运数据库。卷面**没有给建库数据**（这是设计题），所以 Q3(1)(2) 给设计 + DDL，Q3(3) 的验证用**本文自拟的示例数据**（明确标注"示例数据"，不是卷面数据）。

## Q3(1) ［8 marks］

**Question.**

Using the above description, draw the Entity Relationship Diagram (ERD) for the Olympic Games. Draw all entities, attributes, and the cardinalities between entities. All M:M relationships must be reduced to 1:M relationships. ［8 marks］

> 题干要点（英文原文摘录）：*"The Olympic games programme consists of different sports… Each sport is then broken down into different events…"；"The participants … are nations, each of which sends athletes…"；"All athletes … have a nationality, name, registration number, gender and birth information."；"It is possible for one athlete to compete in multiple events, and each event should have multiple athletes competing in it."；"At the end of an event, medals are awarded to the athletes who finish first, second, and third in each event."；"…list all assumptions made in the design of your database."*

**Answer.**

**Reading the description (L6 p4: nouns → entities, verbs → relationships).**

- Nouns/objects → entities: **SPORT**, **EVENT**, **NATION**, **ATHLETE**; the M:M "athlete competes in event" needs a link entity **COMPETITION**; the medals need **MEDAL** (because a medal is an object with a rank).
- Verbs → relationships: sport *consists of* events (1:M); nation *sends* athletes (1:M); athlete *competes in* events (M:M); event *awards* medals (1:M); athlete *wins* medals (1:M).

**Mermaid ERD**（Obsidian 原生渲染；`||--o{` = exactly-one to zero-or-many）：

```mermaid
erDiagram
    SPORT ||--o{ EVENT : "consists of"
    NATION ||--o{ ATHLETE : sends
    ATHLETE ||--o{ COMPETITION : enters
    EVENT ||--o{ COMPETITION : "is entered by"
    EVENT ||--o{ MEDAL : awards
    ATHLETE ||--o{ MEDAL : wins

    SPORT {
        INTEGER sportID PK
        TEXT sportName
    }
    EVENT {
        INTEGER eventID PK
        TEXT eventName
        INTEGER sportID FK
    }
    NATION {
        INTEGER nationID PK
        TEXT nationName
    }
    ATHLETE {
        INTEGER regNo PK
        TEXT athleteName
        TEXT gender
        TEXT dateOfBirth
        INTEGER nationID FK
    }
    COMPETITION {
        INTEGER regNo PK
        INTEGER eventID PK
    }
    MEDAL {
        INTEGER medalID PK
        INTEGER eventID FK
        INTEGER rank
        INTEGER regNo FK
    }
```

> `COMPETITION` 的两个列**同时**是复合 PK 与两个 FK（`regNo → ATHLETE`、`eventID → EVENT`）；Mermaid 每个属性只能标一个键，所以那里标 `PK`，FK 含义写到下面的表和 Q3(2) 的 DDL 里。

**实体 / 联系 / 基数文字表**

| # | 实体 1 | 联系 | 实体 2 | 基数 | 说明 |
| --- | --- | --- | --- | --- | --- |
| 1 | SPORT | consists of（has） | EVENT | **1 : M** | 一个 sport 下有多个 event（Athletics → Men's 100m Sprint…）；每个 event 只属于一个 sport |
| 2 | NATION | sends | ATHLETE | **1 : M** | 一个国家派多名运动员；每名运动员只有一个国籍 |
| 3 | ATHLETE | competes in | EVENT | **M : M → 1:M + 1:M** | 一人可参加多个 event，每个 event 有多人 ⇒ 用 **COMPETITION** 连接实体拆成两条 1:M（L6 p28） |
| 4 | EVENT | awards | MEDAL | **1 : M（恰好 3 枚）** | 每个 event 结束颁发金/银/铜，rank = 1/2/3 各一枚 ⇒ `UNIQUE(eventID, rank)` |
| 5 | ATHLETE | wins | MEDAL | **1 : M** | 一名运动员可获多枚奖牌（可跨 event） |

**Assumptions（题目明确要求列出）**

1. No two nations share the same name; `nationName` is UNIQUE, and a surrogate `nationID` is the primary key.
2. Each athlete has **exactly one nationality** (dual nationality is out of scope).
3. Each sport has a UNIQUE name; each sport has one or more events.
4. An event belongs to exactly one sport; event names are only unique **within** a sport, so a surrogate `eventID` is used.
5. The athlete's **registration number** is unique and is used as the primary key (`regNo`).
6. One athlete may compete in zero, one or many events; each event has at least one competing athlete.
7. A medal belongs to exactly one event and exactly one athlete; one event awards exactly three medals, one per rank (1 = gold, 2 = silver, 3 = bronze). **No team sports and no ties** (as stated in the question), so each medal is won by one individual athlete.
8. "Birth information" is stored as a single `dateOfBirth` date attribute.
9. A nation's medal tally is **derived** by joining MEDAL → ATHLETE → NATION; it is not stored redundantly (this keeps the design in normal form and is what Q3(3) queries).
10. Gender is stored as a single character `'M'` / `'F'` for simplicity.

**得分点**：8 分 ≈ **3 分** 实体与属性（SPORT / EVENT / NATION / ATHLETE 四实体各含关键属性 + 主键下划线）+ **2 分** 联系（consists of / sends / competes in / awards / wins 方向与名字）+ **1 分** 基数标注（1:M 的五条）+ **1 分** 把 M:M 拆成 COMPETITION 连接实体（题目硬要求）+ **1 分** 假设清单（题目明确要求 *list all assumptions*）。

**中文批注**：奥运题的关键是**三层"嵌套 + 多对多"**：sport→event 是 1:M，athlete↔event 是 M:M，medal 是"事件×名次"的产物。三条硬规矩：① **M:M 必须拆**（题目说了 "All M:M relationships must be reduced to 1:M"）——不拆直接扣 1 分；② 奖牌不要建成 event 的三个列（gold/silver/bronze），那样一是违反单值性、二是没法记"谁拿的"，必须独立成 MEDAL 实体；③ **假设要写**，这是题目白纸黑字要求的，8 分题里通常占 1 分。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| athlete↔event 直接画 M:M 菱形，不拆 COMPETITION | **6–7 / 8**（M:M 拆解那 1 分扣掉） |
| 把 medal 建成 event 的属性（gold/silver/bronze 三列） | **5–6 / 8**（实体缺失 + 单值性错 + Q3(3) 无法查） |
| 漏 NATION 实体，把 nationality 当 athlete 的普通属性 | **6 / 8**（"participants are nations" 是国家实体，无法做国家奖牌榜） |
| 基数全标 1:M 或全标 M:M（不区分） | **6 / 8**（基数 1 分 + 拆解判断） |
| 完全不写 assumptions | **7 / 8** |
| 画得漂亮但漏 athlete 的 registration number / gender 等属性 | **6–7 / 8** |

**验证**：① **Mermaid 语法自检通过**——6 条联系线全部匹配 `实体 + 基数记号 + 实体 : 标签`，实体声明与联系引用一致（检查脚本见文末自检）；② 由本图**直接导出的 DDL 在 SQLite 3.53.1 建库成功**（6 张表，见 Q3(2) 的 `OK` 记录）；③ Q3(3) 在该库上真实跑出 Top-3 金牌榜（`[('United States', 3), ('China', 3), ('Japan', 1)]`），说明图 → 表 → 查询这条链是通的。

**来源**：L5 p9–p11（实体 = 圆角框）、p12–p14（属性 = 椭圆）、p15–p18（联系、联系的度、**cardinality ratio 1:1 / 1:M / M:M**）、p19–p20（菱形表示联系 + 两端标基数）；L6 p4（名词→实体、动词→联系）、p28（**M:M 拆成两条 1:M + 一个附加实体**）、p37（考试要求：identify entities/attributes/relationships/cardinalities；M:M 的问题与解法）。

---

## Q3(2) ［8 marks］

**Question.**

Write the necessary SQL code to represent your database design in a modern DBMS system. State primary keys and referential integrity constraints. Sensible referential integrity constraints should be assumed if they are not clearly described in the problem description. ［8 marks］

**Answer.**

**Step 1 — PK / FK / RI plan**（先列计划再写代码，这是 8 分题拿分的关键，L7 p8 的 4 步法：实体→表、属性→列、类型→域、联系→外键）：

| 表 | 主键（PK） | 外键（FK）→ 被引用关系 | ON UPDATE / ON DELETE | 为什么 | 其它约束 |
| --- | --- | --- | --- | --- | --- |
| `Sport` | `sportID` | – | – | 顶层父表 | `sportName UNIQUE` |
| `Event` | `eventID` | `sportID → Sport(sportID)` | `CASCADE` / `RESTRICT` | event 必须属于现存 sport；删有 event 的 sport 应被拒 | `UNIQUE(sportID, eventName)` |
| `Nation` | `nationID` | – | – | 顶层父表 | `nationName UNIQUE` |
| `Athlete` | `regNo` | `nationID → Nation(nationID)` | `CASCADE` / `RESTRICT` | 删还有运动员的国家应被拒 | `gender CHECK IN ('M','F')` |
| `Competition` | `(regNo, eventID)` 复合 | `regNo → Athlete(regNo)`；`eventID → Event(eventID)` | `CASCADE` / `CASCADE` | 连接实体（弱实体）：删人/删项目时参赛记录无意义，跟着删 | – |
| `Medal` | `medalID` | `eventID → Event(eventID)`；`regNo → Athlete(regNo)` | `CASCADE` / `RESTRICT`（event）；`CASCADE` / `RESTRICT`（athlete） | 删 event 带走奖牌；删有奖牌的运动员属于历史数据，应被 `RESTRICT` | `rank CHECK BETWEEN 1 AND 3`；`UNIQUE(eventID, rank)`（每项金银铜各一） |

**Step 2 — DDL**（SQLite 3.53.1 实测可执行；注意 SQLite 默认**不检查**外键，必须 `PRAGMA foreign_keys = ON;`，这是 L7 p27 的坑）：

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE Sport (
    sportID   INTEGER PRIMARY KEY,
    sportName TEXT NOT NULL UNIQUE
);

CREATE TABLE Event (
    eventID   INTEGER PRIMARY KEY,
    eventName TEXT NOT NULL,
    sportID   INTEGER NOT NULL,
    UNIQUE (sportID, eventName),
    FOREIGN KEY (sportID) REFERENCES Sport(sportID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE Nation (
    nationID   INTEGER PRIMARY KEY,
    nationName TEXT NOT NULL UNIQUE
);

CREATE TABLE Athlete (
    regNo       INTEGER PRIMARY KEY,
    athleteName TEXT NOT NULL,
    gender      TEXT NOT NULL CHECK (gender IN ('M','F')),
    dateOfBirth TEXT NOT NULL,
    nationID    INTEGER NOT NULL,
    FOREIGN KEY (nationID) REFERENCES Nation(nationID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE Competition (
    regNo   INTEGER NOT NULL,
    eventID INTEGER NOT NULL,
    PRIMARY KEY (regNo, eventID),
    FOREIGN KEY (regNo)   REFERENCES Athlete(regNo)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (eventID) REFERENCES Event(eventID)
        ON UPDATE CASCADE ON DELETE CASCADE
);

CREATE TABLE Medal (
    medalID INTEGER PRIMARY KEY,
    eventID INTEGER NOT NULL,
    rank    INTEGER NOT NULL CHECK (rank BETWEEN 1 AND 3),
    regNo   INTEGER NOT NULL,
    UNIQUE (eventID, rank),
    FOREIGN KEY (eventID) REFERENCES Event(eventID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (regNo)   REFERENCES Athlete(regNo)
        ON UPDATE CASCADE ON DELETE RESTRICT
);
```

**得分点**：8 分 ≈ **2 分** 6 张表全部写出且列/类型合理（含 M:M 拆出的 `Competition`）+ **2 分** 每表 `PRIMARY KEY` 声明（`Competition` 用复合 PK）+ **2 分** 每个 `FOREIGN KEY … REFERENCES` 方向正确 + **2 分** 参照完整性动作（`ON DELETE`/`ON UPDATE` 的 `CASCADE`/`RESTRICT` 选择有理）+ 附加约束（`UNIQUE`、`CHECK`、`NOT NULL`）。题目还要求 *"State primary keys and referential integrity constraints"*——**光写 SQL 不列表/不做说明会丢分**，本文 Step 1 的表就是那几分。

**中文批注**：① `Competition` 的 PK 必须是 `(regNo, eventID)` 复合键（同一个人同一个项目只有一条参赛记录）；② 删父行的动作要能自圆其说：本项目里 **Event → Medal** 用 `CASCADE`（删项目则奖牌无意义），但 **Athlete → Medal** 用 `RESTRICT`（有奖牌的运动员是历史记录，不该随便删）；③ 每项运动恰好 3 枚奖牌用 `UNIQUE(eventID, rank)` 表达——没有这个约束，同一 event 可以插两枚金牌；④ SQLite 必须 `PRAGMA foreign_keys = ON;`，否则 `ON DELETE` 全是摆设（L7 p27）；⑤ 数据类型按 SQLite 的亲和类型写 `INTEGER`/`TEXT`，MySQL 的 `VARCHAR`/`DATE` 也可接受，但别写 `AUTO_INCREMENT`（SQLite 用 `INTEGER PRIMARY KEY`）。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只写 4 张主表，漏 `Competition`（M:M 没拆） | **5 / 8**（表结构 3 + M:M 拆解整块丢） |
| `FOREIGN KEY` 写反（`REFERENCES` 指向子表）或漏写 `REFERENCES` 后的列 | **5 / 8**（FK 2 分丢一半） |
| 写了 FK 但**一个** `ON DELETE`/`ON UPDATE` 都没有 | **6 / 8**（RI 动作 2 分丢一半） |
| `Competition` 用单列 `id` 当 PK、`(regNo, eventID)` 只做 UNIQUE | **7 / 8**（复合键选得不自然，扣小分） |
| 漏 `PRAGMA foreign_keys = ON;`（SQLite 环境） | **7.5 / 8**（SQL 本身对，扣"知道 SQLite 默认不检查"这半分） |
| 不列表、不说明 PK/FK，只贴 SQL | **6 / 8**（"State primary keys and RI constraints" 的要求分丢） |

**验证（SQLite 3.53.1）**：6 张 `CREATE TABLE` 与示例数据插入全部 `OK`；随后逐条破坏约束，均被数据库拒绝（真实报错）：

```sql
-- 每项运动只能有一枚金牌：UNIQUE(eventID, rank)
INSERT INTO Medal VALUES (99, 1, 1, 101);
```

→ `IntegrityError: UNIQUE constraint failed: Medal.eventID, Medal.rank`

```sql
-- 名次只能是 1/2/3：CHECK(rank BETWEEN 1 AND 3)
INSERT INTO Medal VALUES (98, 1, 4, 101);
```

→ `IntegrityError: CHECK constraint failed: rank BETWEEN 1 AND 3`

```sql
-- 运动员的国籍必须存在：FOREIGN KEY
INSERT INTO Athlete VALUES (999,'X','M','2000-01-01',99);
```

→ `IntegrityError: FOREIGN KEY constraint failed`

```sql
-- 删还有运动员的国家：ON DELETE RESTRICT
DELETE FROM Nation WHERE nationID = 1;
```

→ `IntegrityError: FOREIGN KEY constraint failed`

```sql
-- 删还有奖牌的运动员：ON DELETE RESTRICT
DELETE FROM Athlete WHERE regNo = 201;
```

→ `IntegrityError: FOREIGN KEY constraint failed`

```sql
-- 连接实体可以被单独删除（CASCADE 在父行删除时生效）
DELETE FROM Competition WHERE regNo = 101;
```

→ `[]`（执行成功，0 行输出）

**来源**：L7 p8（ERD → 数据库的 4 步）、p9–p13（`CREATE TABLE` 例）、p14（约束种类：PRIMARY KEY / FOREIGN KEY / UNIQUE / NOT NULL）、p15（PK 与 UNIQUE 的区别）、p23（**FK 必须引用 UNIQUE（通常 PK）列**；M:1 用 FK、M:M 拆成两条 1:M + 连接表）、p24–p25（连接表复合 PK 例）、p27（**参照完整性三种动作 + SQLite 的 `PRAGMA` 坑**）、p28（`ON UPDATE CASCADE ON DELETE CASCADE` 例）、p32（FK 约束语法）；L3 p22（参照完整性定义）、p25（RESTRICT/CASCADE/SET NULL）。

---

## Q3(3) ［4 marks］

**Question.**

Please write the necessary SQL to list the names of the three countries that won most gold medals. The results should be ordered by number of medals (descending order), and then by country name (descending order). Only three country names should be listed in the result. ［4 marks］

**Answer.**

Gold medals are the `Medal` rows with `rank = 1`; a medal is attributed to a country through the athlete who won it (`Medal → Athlete → Nation`). So: join the three tables, filter `rank = 1`, count per nation, then order by count DESC and name DESC, and keep 3 rows:

```sql
SELECT n.nationName, COUNT(*) AS goldMedals
FROM Nation n
JOIN Athlete a ON a.nationID = n.nationID
JOIN Medal m   ON m.regNo = a.regNo
WHERE m.rank = 1
GROUP BY n.nationID, n.nationName
ORDER BY goldMedals DESC, n.nationName DESC
LIMIT 3;
```

The question asks only for the **names**, so the minimal answer is:

```sql
SELECT n.nationName
FROM Nation n
JOIN Athlete a ON a.nationID = n.nationID
JOIN Medal m   ON m.regNo = a.regNo
WHERE m.rank = 1
GROUP BY n.nationID, n.nationName
ORDER BY COUNT(*) DESC, n.nationName DESC
LIMIT 3;
```

**得分点**：4 分 = **1 分** 三表连接（`Medal` 经 `Athlete` 连到 `Nation`）+ **1 分** `WHERE rank = 1` 只数金牌 + **1 分** `GROUP BY` + `COUNT(*)` 按国家计数 + **1 分** 双排序 `ORDER BY golds DESC, nationName DESC` 且 `LIMIT 3`。少 `LIMIT 3` 或漏第二排序键都只拿 3 分。

**中文批注**：① 奖牌**不直接存国家**——国家是从运动员推出来的，所以必须三表连接；② 题目说 "ordered by number of medals (descending), and then by country name (descending)"，两个都是 **DESC**，别只写第一个（这题的第二排序键专门用来打破并列）；③ 只列国家名时，`ORDER BY COUNT(*)` 可以直接写，不必用别名（有些 DBMS 不允许 SELECT 别名参与排序，写表达式最保险）；④ `LIMIT 3` 是"only three names"的落点。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 三表连接 + 计数对，但 `ORDER BY COUNT(*) DESC` 后没有 `LIMIT 3`（返回 4 个国家） | **3 / 4** |
| 漏第二排序键 `nationName DESC`（并列时顺序不定） | **3 / 4** |
| 只连 `Medal` 和 `Athlete`，按 `regNo` 分组（按**运动员**数金牌） | **2 / 4** |
| 用 `WHERE rank <= 3` 把金银铜都算成"medals"再排序（题目要"most gold medals"） | **2 / 4** |
| 直接 `SELECT nationName FROM Nation ORDER BY … LIMIT 3`（没有奖牌数据参与） | **0 / 4** |
| `ORDER BY COUNT(*) ASC`（升序） | **2 / 4** |

**验证（SQLite 3.53.1，**示例数据**——题目未给数据，本文自拟 8 个 event × 3 枚奖牌，含并列金牌以检验第二排序键）**：

```sql
-- 中间：金牌与国籍
SELECT n.nationName, a.athleteName, m.rank
FROM Nation n JOIN Athlete a ON a.nationID = n.nationID
JOIN Medal m ON m.regNo = a.regNo
WHERE m.rank = 1
ORDER BY n.nationName;
```

→ `[('China', 'Li Na', 1), ('China', 'Zhang Min', 1), ('China', 'Zhang Min', 1), ('Great Britain', 'Tom Taylor', 1), ('Japan', 'Ken Sato', 1), ('United States', 'John Smith', 1), ('United States', 'Emily Davis', 1), ('United States', 'John Smith', 1)]`

```sql
-- 完整排名（先不加 LIMIT，看清并列怎么破）
SELECT n.nationName, COUNT(*) AS goldMedals
FROM Nation n JOIN Athlete a ON a.nationID = n.nationID
JOIN Medal m ON m.regNo = a.regNo
WHERE m.rank = 1
GROUP BY n.nationID, n.nationName
ORDER BY goldMedals DESC, n.nationName DESC;
```

→ `[('United States', 3), ('China', 3), ('Japan', 1), ('Great Britain', 1)]`（注意 Japan 与 Great Britain 都是 1 金，靠 **name DESC** 把 `Japan` 排前面）

```sql
-- 答案：LIMIT 3
SELECT n.nationName, COUNT(*) AS goldMedals
FROM Nation n JOIN Athlete a ON a.nationID = n.nationID
JOIN Medal m ON m.regNo = a.regNo
WHERE m.rank = 1
GROUP BY n.nationID, n.nationName
ORDER BY goldMedals DESC, n.nationName DESC
LIMIT 3;
```

→ `[('United States', 3), ('China', 3), ('Japan', 1)]`

**来源**：L9 p22（`COUNT`/`COUNT(*)`）、p28–p29（`GROUP BY`）、p21（`LIMIT`：*"Only show the first 5 rows: LIMIT 5"*）、p30–p31（`HAVING` 与聚合条件，若改成"≥N 枚"时会用到）；L8 p16–p17（`ORDER BY` 单列/多列、`DESC`）；L10 p13–p15（多表 `INNER JOIN`）。

## 建库脚本（2023-24 卷：Customer / Brand / Purchase）

> 卷面只给三张表的数据，**没给主键/外键声明**；下面按 L3 的规则补全（每个关系有主键、外键指向父关系的候选键），并显式打开 SQLite 外键检查（L7 p27 的坑）。
>
> **卷面数据有两处瑕疵，建库时必须处理（本文实测发现）**：
> 1. `Purchase` 有一行 `(1,'PGA','Memory',800)`，但 `Brand` 表**没有 `PGA` 这个品牌** ⇒ 直接插会违反参照完整性。本文补一行 `Brand('PGA','PGA')` 让库合法；该行 `pCost = 800`，不参与 Q2 任何小题的条件，**不影响任何答案**。
> 2. Q2(a)(i)(ii) 的 RA 写的是 `price`，但 `Purchase` 的列名是 **`pCost`**（同一题 (iii) 用的又是 `pCost`）⇒ 属卷面笔误。正文答案按「严格按卷面 = 非法；按 `pCost` 理解 = 有效」两种口径都讲清。

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE Customer (
    cID   INTEGER PRIMARY KEY,
    cName TEXT NOT NULL
);

CREATE TABLE Brand (
    bCode TEXT PRIMARY KEY,
    bName TEXT NOT NULL
);

CREATE TABLE Purchase (
    cID   INTEGER NOT NULL,
    bCode TEXT    NOT NULL,
    pItem TEXT    NOT NULL,
    pCost INTEGER NOT NULL,
    PRIMARY KEY (cID, bCode, pItem),
    FOREIGN KEY (cID)   REFERENCES Customer(cID)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (bCode) REFERENCES Brand(bCode)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

INSERT INTO Customer VALUES (1,'Tom'),(2,'John'),(3,'Mike');

INSERT INTO Brand VALUES
    ('MSI','Micro-Star International'),
    ('ROG','Republic of Gamers'),
    ('GALAX','Galaxy Microsystems'),
    ('GS','G.Skill'),
    ('COR','Corsair Gaming'),
    ('KT','Kingston'),
    ('HP','Hewlett-Packard'),
    ('PGA','PGA');      -- 卷面 Purchase 用到但 Brand 未列出，补上

INSERT INTO Purchase VALUES
    (1,'ROG','Graphic Card',18000),
    (1,'PGA','Memory',800),
    (1,'ROG','Monitor',5500),
    (2,'MSI','Graphic Card',14500),
    (2,'COR','Memory',350),
    (3,'GALAX','Graphic Card',15000),
    (3,'KT','Memory',600),
    (3,'HP','Monitor',3000);
```

**卷面数据（原样）**

*Customer*

| cID | cName |
| --- | --- |
| 1 | Tom |
| 2 | John |
| 3 | Mike |

*Brand*

| bCode | bName |
| --- | --- |
| MSI | Micro-Star International |
| ROG | Republic of Gamers |
| GALAX | Galaxy Microsystems |
| GS | G.Skill |
| COR | Corsair Gaming |
| KT | Kingston |
| HP | Hewlett-Packard |

*Purchase*

| cID | bCode | pItem | pCost |
| --- | --- | --- | --- |
| 1 | ROG | Graphic Card | 18000 |
| 1 | PGA | Memory | 800 |
| 1 | ROG | Monitor | 5500 |
| 2 | MSI | Graphic Card | 14500 |
| 2 | COR | Memory | 350 |
| 3 | GALAX | Graphic Card | 15000 |
| 3 | KT | Memory | 600 |
| 3 | HP | Monitor | 3000 |

> 实测确认：库建好后 `SELECT * FROM Purchase;` 返回上面 8 行；把 `foreign_keys` 设 ON 再插入不存在的 `cID`/`bCode` 会报 `IntegrityError: FOREIGN KEY constraint failed`。

---

# 2023-24 · Question TWO ［15 marks］

## Q2(a) ［1 + 2 + 3 = 6 marks］

**Question.**

Write down the results of the following relational algebra expressions. If an expression is not valid, please explain the reason why.

i. $\sigma_{cID = 1 \ \text{and}\ price > 5000}(Purchase)$ ［1 mark］
ii. $\pi_{bName}(Brand \bowtie \sigma_{price>2000}(Purchase))$ ［2 marks］
iii. $\pi_{cName}(Customer \bowtie \sigma_{pItem\ =\ \text{"Memory"}\ \text{and}\ pCost<500}(Purchase)) \ \cup\ \pi_{cName}(Customer \bowtie \sigma_{pItem\ =\ \text{"Graphic Card"}\ \text{and}\ pCost>15000}(Purchase))$ ［3 marks］

---

### Q2(a)(i) ［1 mark］

**Answer.**

**Strictly, the expression is not valid.** $\sigma_\alpha(R)$ requires $\alpha$ to be a condition over **attributes of $R$** (L4 p8). The schema of `Purchase` is $($ `cID, bCode, pItem, pCost` $)$ — there is **no attribute called `price`**, so the condition cannot be evaluated. The attribute intended by the paper is clearly **`pCost`** (the same sub-question (iii) already uses `pCost`), i.e. the expression should read:

$$\sigma_{cID=1 \ \wedge\ pCost>5000}(Purchase)$$

**If read with `pCost`, the result has 2 tuples:**

| cID | bCode | pItem | pCost |
| --- | --- | --- | --- |
| 1 | ROG | Graphic Card | 18000 |
| 1 | ROG | Monitor | 5500 |

(Tom's third purchase, `Memory` at 800, fails `pCost > 5000`; the boundary value 5000 itself would not pass either.)

**得分点**：1 分 = 指出 **`price` 不是 `Purchase` 的属性**（应由 `pCost` 取代），**或** 直接按 `pCost` 给出上表 2 行。两者居其一即满分；把 800 那行也算进来、或只写 18000 那行，都扣分。

**中文批注**：三卷的 Q2(a)(i) 都在考「先核对 schema」——2024-25 是 π 的下标塞了条件（算子误用），2023-24 是**属性名不存在**（卷面笔误），2022 才是正常题。答题策略固定：**先默写该关系的属性集，再判断表达式是否 well-formed，最后才算行**。2023-24 这道 1 分题，最稳的写法是两句：「`price` is not an attribute of Purchase; the schema has `pCost`. Reading it as `pCost` gives Tom's Graphic Card (18000) and Monitor (5500).」——理由和结果都给了，怎么改卷都不会丢分。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 直接照抄 `price` 并给出 2 行（不指出属性名问题） | **1 / 1**（结果对，给分） |
| 用 `pCost` 但只写 18000 那行（漏 5500） | **0.5 / 1**（只对一半，四舍五入常判 0） |
| 把 800 的 Memory 行也算进来（判成 `pCost > 5000` 之外的值也被收） | **0 / 1** |
| 答 "invalid: cannot compare price" 但不给任何结果 | **1 / 1**（理由分拿到；但更稳的是同时给结果） |
| 把 σ 当 π，输出 `cID` 一列 | **0 / 1** |

**验证（SQLite 3.53.1）**：

```sql
-- 照抄卷面：price 不是 Purchase 的列
SELECT * FROM Purchase WHERE cID = 1 AND price > 5000;
```

→ `OperationalError: no such column: price`

```sql
-- 按 pCost 理解
SELECT * FROM Purchase WHERE cID = 1 AND pCost > 5000;
```

→ `[(1, 'ROG', 'Graphic Card', 18000), (1, 'ROG', 'Monitor', 5500)]`

**来源**：L4 p8（selection 定义：$\alpha$ 是元组的性质，只能引用该关系的属性）；L3 p5（schema = 属性集合，决定合法属性名）。

---

### Q2(a)(ii) ［2 marks］

**Answer.**

Same schema issue: `price` should be read as **`pCost`**. Three steps.

**Step 1 — selection** $\sigma_{pCost>2000}(Purchase)$ (5 tuples):

| cID | bCode | pItem | pCost |
| --- | --- | --- | --- |
| 1 | ROG | Graphic Card | 18000 |
| 1 | ROG | Monitor | 5500 |
| 2 | MSI | Graphic Card | 14500 |
| 3 | GALAX | Graphic Card | 15000 |
| 3 | HP | Monitor | 3000 |

**Step 2 — natural join** $Brand \bowtie \sigma_{pCost>2000}(Purchase)$ on the only common attribute `bCode`:

| bCode | bName | cID | pItem | pCost |
| --- | --- | --- | --- | --- |
| ROG | Republic of Gamers | 1 | Graphic Card | 18000 |
| ROG | Republic of Gamers | 1 | Monitor | 5500 |
| MSI | Micro-Star International | 2 | Graphic Card | 14500 |
| GALAX | Galaxy Microsystems | 3 | Graphic Card | 15000 |
| HP | Hewlett-Packard | 3 | Monitor | 3000 |

**Step 3 — projection** $\pi_{bName}$ (duplicates are removed because a relation is a set, L4 p12):

| bName |
| --- |
| Republic of Gamers |
| Micro-Star International |
| Galaxy Microsystems |
| Hewlett-Packard |

**Answer: 4 brand names — Republic of Gamers, Micro-Star International, Galaxy Microsystems, Hewlett-Packard.**

**得分点**：2 分 = **1 分** σ 结果 5 行都取对（尤其别漏 `HP` 的 3000 与 `ROG` 的 5500，也别把 2000 本身收进来）+ **1 分** π 后去重成 4 个品牌名（`ROG` 出现两次只留一个）。只写品牌名不给中间表最多 1 分。

**中文批注**：这题的分水岭是 **`HP` 的 3000 和 `ROG` 的 5500**——两个都 `> 2000`，很多人只盯着 Graphic Card（18000/14500/15000）就把 HP 漏了。另外 `ROG` 有两条（18000 与 5500），π 之后必须只剩一个 `Republic of Gamers`——关系是**集合**，投影自动去重，这是 L4 p12 的原话。`GS`（G.Skill）、`KT`、`PGA`、`COR` 没有任何一条购买 `> 2000`，别多写。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 漏 HP（3000）⇒ 只给 3 个品牌名 | **1 / 2** |
| 漏 ROG 的 Monitor（5500）⇒ 中间表 4 行，π 后仍是 4 个名字 | **1 / 2**（过程分丢；结果碰巧对） |
| π 后不去重 ⇒ 列 5 行（ROG 两次） | **1 / 2** |
| 把 `GS`/`HP` 记错品牌名（如 "Hewlett Packard" 漏连字符） | **1 / 2**（拼写按宽松处理，通常仍给名分） |
| 因为 `price` 不存在就不做题、留空 | **0 / 2** |
| 把 join 条件写成 `bName`（`Brand ⋈ Purchase` 无同名属性 ⇒ 笛卡尔积） | **0 / 2** |

**验证（SQLite 3.53.1）**：

```sql
-- Step 1
SELECT * FROM Purchase WHERE pCost > 2000;
```

→ `[(1, 'ROG', 'Graphic Card', 18000), (1, 'ROG', 'Monitor', 5500), (2, 'MSI', 'Graphic Card', 14500), (3, 'GALAX', 'Graphic Card', 15000), (3, 'HP', 'Monitor', 3000)]`

```sql
-- Step 2
SELECT * FROM Brand NATURAL JOIN (SELECT * FROM Purchase WHERE pCost > 2000);
```

→ `[('ROG', 'Republic of Gamers', 1, 'Graphic Card', 18000), ('ROG', 'Republic of Gamers', 1, 'Monitor', 5500), ('MSI', 'Micro-Star International', 2, 'Graphic Card', 14500), ('GALAX', 'Galaxy Microsystems', 3, 'Graphic Card', 15000), ('HP', 'Hewlett-Packard', 3, 'Monitor', 3000)]`

```sql
-- Step 3（π 去重）
SELECT DISTINCT b.bName FROM Brand b JOIN Purchase p ON b.bCode = p.bCode
WHERE p.pCost > 2000 ORDER BY b.bName;
```

→ `[('Galaxy Microsystems',), ('Hewlett-Packard',), ('Micro-Star International',), ('Republic of Gamers',)]`

> 注意 π 是集合运算，**没有固定顺序**；上表按字母序排只是便于阅读，卷面写任意顺序都对。

**来源**：L4 p8（σ）、p21（Natural Join：同名属性自动等值并去掉重复列）、p12（π 与集合语义）；L5/L3 的 schema 概念（L3 p5）。

---

### Q2(a)(iii) ［3 marks］

**Answer.**

**Operand 1** — $\pi_{cName}(Customer \bowtie \sigma_{pItem="Memory" \wedge pCost<500}(Purchase))$

$\sigma_{pItem="Memory" \wedge pCost<500}(Purchase)$:

| cID | bCode | pItem | pCost |
| --- | --- | --- | --- |
| 2 | COR | Memory | 350 |

after $Customer \bowtie$ (on `cID`) and $\pi_{cName}$:

| cName |
| --- |
| John |

**Operand 2** — $\pi_{cName}(Customer \bowtie \sigma_{pItem="Graphic Card" \wedge pCost>15000}(Purchase))$

$\sigma_{pItem="Graphic Card" \wedge pCost>15000}(Purchase)$:

| cID | bCode | pItem | pCost |
| --- | --- | --- | --- |
| 1 | ROG | Graphic Card | 18000 |

after $Customer \bowtie$ and $\pi_{cName}$:

| cName |
| --- |
| Tom |

**Union.** Both operands are relations over the single attribute `cName`, so they are **union-compatible** (same number of attributes, corresponding attributes have the same domain, L4 p16) and $\cup$ is applicable:

$$\{John\} \cup \{Tom\} = \{John, Tom\}$$

**Answer: two tuples — `John` and `Tom`.**

**得分点**：3 分 = **1 分** operand 1 = {John}（唯一 `< 500` 的 Memory 是 COR/350；PGA/800、KT/600 都不算）+ **1 分** operand 2 = {Tom}（`18000 > 15000`；`15000` 本身不满足、`14500` 不够）+ **1 分** 求**并**得 {John, Tom}，并点出两个 π 结果 **union-compatible**。

**中文批注**：三个坑：① `pItem` 是字符串，RA 里写 `"Memory"`/`"Graphic Card"` 要带引号（卷面用弯引号 `“”`，答题用普通双引号即可）；② 边界值 `15000` **不**满足 `> 15000`，所以 GALAX 的 15000 不算——这是本题最容易多写的人；③ 运算符是 **∪（并）** 不是 ∩：两个操作数是 {John} 和 {Tom}，并起来才是 {John, Tom}；如果误当交集，结果为空。另外 `Customer ⋈ Purchase` 只在 `cID` 上连，`π_{cName}` 自动去重。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 把 `pCost>15000` 理解成 `>=15000` ⇒ operand 2 = {Tom, Mike}，并集 {John, Tom, Mike} | **2 / 3**（operand 2 那 1 分丢） |
| operand 1 把 600/800 也收进来 ⇒ {John, Mike, Tom} | **2 / 3** |
| 用 ∩ 代替 ∪ ⇒ ∅ | **2 / 3**（两 operand 对，运算符错） |
| 只算 `Memory` 一边，或只算 Graphic Card 一边 | **1 / 3** |
| 结果列出 {John, Tom} 且说明 union-compatible | **3 / 3** |
| 把 `pItem` 当成属性比较（`σ_{pItem}…`） | **1 / 3** |

**验证（SQLite 3.53.1）**：

```sql
-- Operand 1
SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500;
```

→ `[(2, 'COR', 'Memory', 350)]`

```sql
SELECT DISTINCT c.cName FROM Customer c
JOIN (SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500) p ON c.cID = p.cID;
```

→ `[('John',)]`

```sql
-- Operand 2
SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000;
```

→ `[(1, 'ROG', 'Graphic Card', 18000)]`

```sql
SELECT DISTINCT c.cName FROM Customer c
JOIN (SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000) p ON c.cID = p.cID;
```

→ `[('Tom',)]`

```sql
-- Union（题目的 ∪）
SELECT DISTINCT c.cName FROM Customer c JOIN (SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500) p ON c.cID = p.cID
UNION
SELECT DISTINCT c.cName FROM Customer c JOIN (SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000) p ON c.cID = p.cID;
```

→ `[('John',), ('Tom',)]`

```sql
-- 对照：若误用 ∩，结果是空集
SELECT DISTINCT c.cName FROM Customer c JOIN (SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500) p ON c.cID = p.cID
INTERSECT
SELECT DISTINCT c.cName FROM Customer c JOIN (SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000) p ON c.cID = p.cID;
```

→ `[]`

**来源**：L4 **p15**（Union 定义）、**p16**（union-compatible 的三条件）、p21（Natural Join）、p8（σ）、p12（π）。

---

## Q2(b) ［2 marks］

**Question.**

List the output of the following SQL query:

```sql
SELECT DISTINCT cName FROM Customer NATURAL JOIN Purchase
WHERE cID NOT IN (SELECT cID FROM Purchase WHERE pItem = 'Monitor');
```

［2 marks］

**Answer.**

**Step 1 — inner (sub) query.** Customers who bought a `Monitor`:

```sql
SELECT cID FROM Purchase WHERE pItem = 'Monitor';
```

→ `cID` = 1 (ROG Monitor 5500) and 3 (HP Monitor 3000) = $\{1, 3\}$.

**Step 2 — outer query.** `Customer NATURAL JOIN Purchase` joins on `cID`; `NOT IN {1,3}` keeps only `cID = 2`, i.e. **John**. `DISTINCT` removes John's duplicate rows (he has two purchases).

**Output:**

| cName |
| --- |
| John |

**得分点**：2 分 = **1 分** 子查询算对（`{1,3}`，Tom 与 Mike 都买过 Monitor）+ **1 分** 外层 `NOT IN` 只剩 John（`DISTINCT` / NATURAL JOIN 写对）。若只写 `John` 而没有任何过程，仍得 2 分（2 分题只看结果）。

**中文批注**：这题的坑全在「**Monitor 有两个客户**」：Tom 买过 ROG Monitor 5500，Mike 买过 HP Monitor 3000。只想到一个人（比如只记得 Mike 的 HP）就会把 Tom 留在结果里。`WHERE` 里的 `cID` 是 `NATURAL JOIN` 之后**唯一**的一列，不歧义。`DISTINCT` 在这里是必须的（John 有 2 条购买记录，不去重会出两行 John），但答案表里看不出来——写不写 `DISTINCT` 取决于样本，规范写法保留。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只排除 Mike（漏了 Tom 也买过 Monitor）⇒ 输出 Tom、John | **1 / 2** |
| 输出 Tom 和 Mike（把 `IN` 当 `NOT IN`） | **0 / 2** |
| 输出 John 两行（漏 `DISTINCT` 的效果） | **1 / 2** |
| 子查询写成 `SELECT cName …`（列类型/名字不对，但结果碰巧对） | **1 / 2**（过程不规范） |
| 输出 `John` 一行 | **2 / 2** |

**验证（SQLite 3.53.1）**：

```sql
SELECT cID FROM Purchase WHERE pItem = 'Monitor';
```

→ `[(1,), (3,)]`

```sql
SELECT DISTINCT cName FROM Customer NATURAL JOIN Purchase
WHERE cID NOT IN (SELECT cID FROM Purchase WHERE pItem = 'Monitor');
```

→ `[('John',)]`

**来源**：L9 p11（`IN` / `NOT IN` / `EXISTS` / `NOT EXISTS` 一览）、p12（`IN` 子查询例）、p13（`NOT IN` 子查询例）；L10 p20（NATURAL JOIN 按同名属性连接）；L8 p15（DISTINCT）。

---

## Q2(c) ［4 marks］

**Question.**

Write an SQL query that returns the customer's name, brand code, and total spend for the brand they spent the most money on for each customer that has made at least one purchase. Make sure to exclude any customers who do not have any purchases and return only one row per customer showing the details for their highest spend brand. ［4 marks］

**Answer.**

The task needs **two stages**: (1) total spend per (customer, brand); (2) keep, for each customer, the brand whose total equals that customer's maximum brand total. A single `GROUP BY` cannot do stage 2, so use `HAVING` with a correlated subquery:

```sql
SELECT c.cName, p.bCode, SUM(p.pCost) AS totalSpend
FROM Customer c
JOIN Purchase p ON c.cID = p.cID
GROUP BY c.cID, c.cName, p.bCode
HAVING SUM(p.pCost) = (
    SELECT MAX(brandTotal)
    FROM (SELECT SUM(p2.pCost) AS brandTotal
          FROM Purchase p2
          WHERE p2.cID = c.cID
          GROUP BY p2.bCode)
)
ORDER BY c.cName;
```

**Stage 1 intermediate — spend per customer / brand (7 rows):**

| cID | cName | bCode | brandTotal |
| --- | --- | --- | --- |
| 1 | Tom | ROG | 23500 |
| 1 | Tom | PGA | 800 |
| 2 | John | MSI | 14500 |
| 2 | John | COR | 350 |
| 3 | Mike | GALAX | 15000 |
| 3 | Mike | HP | 3000 |
| 3 | Mike | KT | 600 |

(Note ROG total = 18000 + 5500 = 23500 because Tom bought two ROG items.)

**Stage 2 — result (one row per customer with at least one purchase):**

| cName | bCode | totalSpend |
| --- | --- | --- |
| John | MSI | 14500 |
| Mike | GALAX | 15000 |
| Tom | ROG | 23500 |

**Alternative (same marks, derived table instead of correlated subquery):**

```sql
SELECT c.cName, t.bCode, t.brandTotal
FROM Customer c
JOIN (SELECT cID, bCode, SUM(pCost) AS brandTotal
      FROM Purchase GROUP BY cID, bCode) t
  ON t.cID = c.cID
WHERE t.brandTotal = (
    SELECT MAX(u.brandTotal)
    FROM (SELECT cID, bCode, SUM(pCost) AS brandTotal
          FROM Purchase GROUP BY cID, bCode) u
    WHERE u.cID = c.cID)
ORDER BY c.cName;
```

**得分点**：4 分 = **1 分** 按 `(cID, bCode)` 分组求 `SUM(pCost)`（先算每个客户每个品牌的总花费）+ **1 分** 用 `HAVING`/子查询取出「该客户的最高品牌总额」（不是全表最高）+ **1 分** 输出 `cName, bCode, totalSpend` 三列 + **1 分** 满足两个附加条件：排除无购买客户（`INNER JOIN` 天然满足）+ 每客户一行。

**中文批注**：三坑：① **不是 `MAX(pCost)`**——要的是「总额的最大值」。Tom 单笔最高 18000（Graphic Card），但 ROG 总额是 23500，有人会写成 `MAX(pCost)` 得 18000；② `MAX(SUM(...))` 不能直接嵌套，必须用「子查询算出每品牌总额 → 取 MAX」或派生表；③ 并列最高会出两行，题目要求 `only one row per customer`，所以要么加假设（本题数据无并列），要么再取一个 tie-break（如 `MAX(bCode)`）。④ `exclude customers with no purchases` 用 `INNER JOIN` 就够了；若用 `LEFT JOIN` 要再 `WHERE p.cID IS NOT NULL`。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只按客户分组求 `SUM(pCost)`（给每个客户一个总额，不分品牌） | **1 / 4** |
| 用 `MAX(pCost)` 当"最贵品牌"（Tom 得到 18000/ROG，碰巧对；但 John 会得 14500、Mike 15000，也是"单笔最高"） | **2 / 4**（没体现"总额"这一步） |
| 分组对了但 `HAVING` 写成固定条件（如 `SUM(pCost) > 5000`） | **1 / 4** |
| 用窗口函数 `ROW_NUMBER() OVER (PARTITION BY cID ORDER BY SUM(pCost) DESC)` | **4 / 4**（正确即满分；课件 L9 未讲窗口函数，但 SQLite 支持） |
| 输出对但漏 `cName` 或在 `GROUP BY` 里漏 `cName`（SQLite 容忍） | **3 / 4**（标准 SQL 下会报错） |
| 用 `HAVING SUM(pCost) = (SELECT MAX(pCost) FROM Purchase)`（全表最大而非本客户最大） | **1 / 4** |

**验证（SQLite 3.53.1）**：

```sql
-- Stage 1
SELECT c.cID, c.cName, p.bCode, SUM(p.pCost) AS brandTotal
FROM Customer c JOIN Purchase p ON c.cID = p.cID
GROUP BY c.cID, c.cName, p.bCode
ORDER BY c.cID, brandTotal DESC;
```

→ `[(1, 'Tom', 'ROG', 23500), (1, 'Tom', 'PGA', 800), (2, 'John', 'MSI', 14500), (2, 'John', 'COR', 350), (3, 'Mike', 'GALAX', 15000), (3, 'Mike', 'HP', 3000), (3, 'Mike', 'KT', 600)]`

```sql
-- 主答案（相关子查询）
SELECT c.cName, p.bCode, SUM(p.pCost) AS totalSpend
FROM Customer c JOIN Purchase p ON c.cID = p.cID
GROUP BY c.cID, c.cName, p.bCode
HAVING SUM(p.pCost) = (
    SELECT MAX(brandTotal) FROM (
        SELECT SUM(p2.pCost) AS brandTotal FROM Purchase p2
        WHERE p2.cID = c.cID GROUP BY p2.bCode))
ORDER BY c.cName;
```

→ `[('John', 'MSI', 14500), ('Mike', 'GALAX', 15000), ('Tom', 'ROG', 23500)]`

```sql
-- 备选答案（派生表），输出相同
SELECT c.cName, t.bCode, t.brandTotal
FROM Customer c
JOIN (SELECT cID, bCode, SUM(pCost) AS brandTotal
      FROM Purchase GROUP BY cID, bCode) t ON t.cID = c.cID
WHERE t.brandTotal = (
    SELECT MAX(u.brandTotal)
    FROM (SELECT cID, bCode, SUM(pCost) AS brandTotal
          FROM Purchase GROUP BY cID, bCode) u
    WHERE u.cID = c.cID)
ORDER BY c.cName;
```

→ `[('John', 'MSI', 14500), ('Mike', 'GALAX', 15000), ('Tom', 'ROG', 23500)]`

**来源**：L9 p8（子查询定义）、p10（执行顺序：子查询先于外层）、p22（`SUM`/`MAX`）、p28（`GROUP BY`）、p30–p31（`HAVING` 用于聚合后的筛）；L10 p13（INNER JOIN + `ON`）。

---

## Q2(d) ［3 marks］

**Question.**

What is a database transaction? What do transactions guarantee? When should they be used? ［3 marks］

**Answer.**

**(1) What it is.** A transaction is a **sequence of SQL statements that is treated as a single unit**: either all of the statements are executed, or none of them are, so that the database remains in a consistent state upon completion (L10 p36). A typical transaction starts with `BEGIN TRANSACTION;` and ends with `COMMIT;` (or `ROLLBACK;` to undo everything).

**(2) What it guarantees — the ACID properties (L10 p37).**
- **Atomicity** — when a transaction is committed, all changes are saved; if it fails, none of them are.
- **Consistency** — the database is always left in a valid state (all constraints still hold).
- **Isolation** — a pending transaction does not affect other transactions.
- **Durability** — once committed, the changes remain, even after a power failure or system crash.

**(3) When to use them.** Whenever **several statements must succeed or fail together**, e.g. a bank transfer that debits one account and credits another, or inserting an order plus its order lines: if one statement fails halfway, a `ROLLBACK` returns the database to its state before the transaction, so the data is never left half-updated (p36, p38).

**得分点**：3 分 = **1 分** 事务定义（sequence of statements / all-or-nothing / single unit）+ **1 分** ACID 四个词（Atomic / Consistent / Isolated / Durable，写四个词并各一句解释；只写 "ACID" 不解释给半分）+ **1 分** 使用场景（必须 all-or-nothing 的多语句操作，给转账/订单例子）。

**中文批注**：① 事务 ≠ 锁，也 ≠ 备份；定义关键词是 **all-or-nothing**（p36 原话 "Either all of the statements are executed, or none of them are."）；② ACID 四个单词必须**拼对**（Atomicity / Consistency / Isolation / Durability），这是最容易背混的一道；③ 场景分要具体：说"银行转账""订单+订单明细"这类"多条语句必须同成功同失败"的例子，比写 "when updating data" 得分高；④ 可以补一句 SQLite 的行为（每条独立语句自动包在隐式事务里；多语句用 `BEGIN`/`COMMIT`/`ROLLBACK`，L10 p38）。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只写 "a transaction is a group of SQL statements"，无 all-or-nothing、无 ACID | **1 / 3** |
| 列出 ACID 四个词但不解释（或只解释 1–2 个） | **2 / 3** |
| ACID 解释错（如把 Atomicity 写成 "the database is always valid"） | **1–2 / 3** |
| 事务说成 "to make queries faster / to lock tables" | **0–1 / 3** |
| 定义 + ACID + 场景（转账例子）齐全 | **3 / 3** |
| 只写 `BEGIN/COMMIT` 语法，不答"guarantee"和"when" | **1 / 3** |

**验证（SQLite 3.53.1，真实执行 `BEGIN` / `ROLLBACK` / `COMMIT`）**：

```sql
SELECT COUNT(*) FROM Customer;          -- → [(3,)]
BEGIN;
INSERT INTO Customer VALUES (4, 'Anna');
SELECT COUNT(*) FROM Customer;          -- → [(4,)]  事务内可见
ROLLBACK;
SELECT COUNT(*) FROM Customer;          -- → [(3,)]  ROLLBACK 把插入撤销
BEGIN;
INSERT INTO Customer VALUES (5, 'Ben');
COMMIT;
SELECT COUNT(*) FROM Customer;          -- → [(4,)]  COMMIT 后保留
```

真实输出：`[(3,)]` → `[(4,)]` → `[(3,)]` → `[(4,)]`（ROLLBACK 撤销、COMMIT 保留，与 ACID 的 Atomicity / Durability 描述一致）。

**来源**：L10 **p36**（transaction 定义与 all-or-nothing）、**p37**（ACID 四性质逐条）、**p38**（`BEGIN TRANSACTION` / `COMMIT` / `ROLLBACK` 语法）。

---

# 2023-24 · Question THREE ［20 marks］

> 场景：软件工程小组项目（GRP）模块。卷面**没有给建库数据**（设计题）；Q3(c) 的验证用**本文自拟的示例数据**（明确标注）。

## Q3(a) ［8 marks］

**Question.**

You have been asked to design a database for the Software Engineering Group Project (GRP) module. In this module, students are divided into teams, with each team working to develop and document a large software engineering project. Each team will be supervised by one teacher.
- A teacher has a unique staff ID (an integer), a name and gender.
- A student has a unique student ID (an integer), a name, and gender.
- A team is formed of two or more students. A student can only belong to one team.
- Each team has its own unique ID (an integer) and a team name.
- Each teacher will provide exactly one project topic that can be allocated to a selected team. A topic will consist of a title (text only) and project description (text only).
- Each teacher selects which team will be allocated his/her topic. A team may only be allocated one topic. A given topic may only be allocated to one team.
- Each team's performance is assessed by exactly three teachers. Each teacher will assess several team projects.

Note, it is expected that you make reasonable assumptions, based on your real-life experiences, in the design and implementation of this database. Assumptions should be written down. ［8 marks］

**Answer.**

**Reading the description.**

- Entities (nouns): **TEACHER**, **STUDENT**, **TEAM**, **TOPIC**; the M:M "teacher assesses team" needs the link entity **ASSESSMENT** (it also carries the score attribute).
- Relationships (verbs):
  - teacher **supervises** team → 1:M ("each team will be supervised by one teacher")
  - team **contains** student → 1:M ("a team is formed of two or more students; a student can only belong to one team")
  - teacher **provides** topic → **1:1** ("each teacher will provide exactly one project topic"; a topic belongs to one teacher)
  - team **is allocated** topic → **1:1** ("a team may only be allocated one topic. A given topic may only be allocated to one team")
  - teacher **assesses** team → **M:M** ("each team … assessed by exactly three teachers; each teacher will assess several team projects") ⇒ split into **ASSESSMENT(teamID, staffID, score)**

**Mermaid ERD**

```mermaid
erDiagram
    TEACHER ||--o{ TEAM : supervises
    TEAM ||--|{ STUDENT : contains
    TEACHER ||--|| TOPIC : provides
    TEAM ||--o| TOPIC : "is allocated"
    TEAM ||--|{ ASSESSMENT : "is assessed by"
    TEACHER ||--o{ ASSESSMENT : assesses

    TEACHER {
        INTEGER staffID PK
        TEXT tName
        TEXT gender
    }
    TOPIC {
        INTEGER topicID PK
        TEXT title
        TEXT description
        INTEGER staffID FK
    }
    TEAM {
        INTEGER teamID PK
        TEXT teamName
        INTEGER supervisorID FK
        INTEGER topicID FK
    }
    STUDENT {
        INTEGER studentID PK
        TEXT sName
        TEXT gender
        INTEGER teamID FK
    }
    ASSESSMENT {
        INTEGER teamID PK
        INTEGER staffID PK
        INTEGER score
    }
```

**实体 / 联系 / 基数文字表**

| # | 实体 1 | 联系 | 实体 2 | 基数 | 依据与说明 |
| --- | --- | --- | --- | --- | --- |
| 1 | TEACHER | supervises | TEAM | **1 : M** | "Each team will be supervised by one teacher"；一个老师可带多个队（假设） |
| 2 | TEAM | contains | STUDENT | **1 : M** | "A team is formed of two or more students. A student can only belong to one team." |
| 3 | TEACHER | provides | TOPIC | **1 : 1** | "Each teacher will provide exactly one project topic"；每个 topic 属于一个老师 |
| 4 | TEAM | is allocated | TOPIC | **1 : 1** | "A team may only be allocated one topic. A given topic may only be allocated to one team." |
| 5 | TEACHER | assesses | TEAM | **M : M → 1:M + 1:M** | "Each team's performance is assessed by exactly three teachers. Each teacher will assess several team projects." ⇒ 用 **ASSESSMENT** 连接实体拆成两条 1:M（L6 p28），`score` 放连接实体上 |

**Assumptions（题目要求写下来）**

1. A teacher may supervise one or more teams; the rule stated in the question only constrains the team side ("each team will be supervised by one teacher").
2. Every team has exactly one supervisor (`TEAM.supervisorID` is `NOT NULL`).
3. Every teacher provides exactly one topic, and `TOPIC.staffID` is `UNIQUE` ⇒ the teacher–topic relationship is 1:1.
4. A team may be allocated at most one topic, and a topic is allocated to at most one team ⇒ `TEAM.topicID` is `UNIQUE`. It is **nullable** because a topic may be allocated after the team is created.
5. "Two or more students" is a business rule that a table constraint cannot count; the schema only enforces "a student belongs to exactly one team" (`STUDENT.teamID NOT NULL`). Teams with fewer than 2 members are prevented by the application.
6. "Exactly three assessments per team" is also a business rule; the schema enforces at most one assessment per (team, teacher) via `PRIMARY KEY (teamID, staffID)`, and the application ensures three rows per team.
7. `score` is an integer between 0 and 100.
8. Teacher/student IDs are integers given by the university; team/topic IDs are surrogate integers generated by the system.
9. Gender is stored as `'M'`/`'F'` for simplicity (same assumption for students and teachers).
10. Every student in the GRP module belongs to a team; students who are not in a team (e.g. not yet allocated) are out of scope.

**得分点**：8 分 ≈ **3 分** 实体与属性（TEACHER / STUDENT / TEAM / TOPIC / ASSESSMENT 及其关键属性 + PK 下划线）+ **2 分** 联系（supervises / contains / provides / is allocated / assesses 的方向与名字）+ **1 分** 基数（1:M、1:1、M:M 标注正确）+ **1 分** M:M 拆成 ASSESSMENT 连接实体（且 `score` 属性在它上面）+ **1 分** 假设清单。

**中文批注**：GRP 题的特殊之处是**同时有 1:M、1:1、M:M 三种基数**（奥运题只有 1:M 和 M:M）：① "每个老师恰好一个 topic" + "每个 topic 只给一个队" 是两个 **1:1**——很多人把 topic 画成 team 的普通属性，这样无法表达"topic 先由老师提供、再分配给队"的语义；② "三个老师评一个队"是 **M:M 且带属性（score）**，必须拆成 ASSESSMENT 连接实体，`score` 是**连接上的属性**，不是 team 的、也不是 teacher 的——这是本题的核心考点；③ "exactly three" 这种**计数约束** FK/PK 表达不了，规范做法是写在假设里（本文 assumption 6），答题时点一句反而显得懂；④ 8 分题别忘写 assumptions（白纸黑字要求）。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 把 `score` 放在 TEAM 上（一个 team 只有一个分数） | **5–6 / 8**（ASSESSMENT 的语义错，且"三个老师"无法表达） |
| 把 teacher–topic 画成 1:M（一个老师多个 topic） | **6–7 / 8**（与题干 "exactly one" 矛盾） |
| team–topic 不建 1:1，只把 topic 挂在 team 上（可以接受）但没写 `UNIQUE` | **7 / 8** |
| M:M 直接画菱形不拆 ASSESSMENT | **6–7 / 8** |
| 漏 STUDENT 实体（把人当 team 的属性） | **5–6 / 8** |
| 完全不写 assumptions | **7 / 8** |

**验证**：① Mermaid 语法自检通过（6 条联系线 + 5 个实体块）；② 由该图导出的 DDL 在 SQLite 3.53.1 建库成功（5 张表，Q3(b)）；③ **1:1 与"至多一个"的约束被真实拒绝**：`INSERT INTO Topic VALUES (5,'Extra','x',1)` → `IntegrityError: UNIQUE constraint failed: Topic.staffID`（一个老师不能有两个 topic）；`INSERT INTO Team VALUES (5,'Team Epsilon',1,1)` → `IntegrityError: UNIQUE constraint failed: Team.topicID`（一个 topic 不能分给两个队）；④ Q3(c) 在该库上真实跑出学生 ID 列表。

**来源**：L5 p15（relationship）、p17（degree）、**p18（cardinality ratio：1:1 / 1:M / M:M）**、p19–p20（菱形表示联系 + 两端标基数）；L6 p4（名词/动词法）、**p26（M:M 难表示）**、**p28（拆成两条 1:M + 附加实体）**、**p33（1:1 关系的冗余判断）**、p36（主键下划线）、p37（考试要求：identify → draw → explain M:M 的问题与解法）。

---

## Q3(b) ［8 marks］

**Question.**

Write the necessary SQL code to represent your database design in a modern DBMS system. Be certain to indicate primary keys and referential integrity constraints. Sensible referential integrity constraints should be assumed if they are not clearly described in the problem description. ［8 marks］

**Answer.**

**Step 1 — PK / FK / RI plan**

| 表 | 主键（PK） | 外键（FK）→ 被引用关系 | ON UPDATE / ON DELETE | 为什么 | 其它约束 |
| --- | --- | --- | --- | --- | --- |
| `Teacher` | `staffID` | – | – | 顶层父表 | `gender CHECK` |
| `Topic` | `topicID` | `staffID → Teacher(staffID)` | `CASCADE` / `RESTRICT` | 每个老师恰好一个 topic ⇒ `staffID UNIQUE`；删还有 topic 的老师应被拒 | `staffID UNIQUE`（1:1 的落点） |
| `Team` | `teamID` | `supervisorID → Teacher(staffID)`；`topicID → Topic(topicID)` | `CASCADE` / `RESTRICT`；`CASCADE` / `SET NULL` | 删老师会破坏"每队一个导师"⇒ RESTRICT；删 topic 时清空队伍的题目分配（选项开放，假设 4） | `topicID UNIQUE`（1:1 的落点）、`teamName UNIQUE` |
| `Student` | `studentID` | `teamID → Team(teamID)` | `CASCADE` / `RESTRICT` | 学生必须属于一个队；删还有学生的队应被拒 | `teamID NOT NULL`、`gender CHECK` |
| `Assessment` | `(teamID, staffID)` 复合 | `teamID → Team(teamID)`；`staffID → Teacher(staffID)` | `CASCADE` / `CASCADE`；`CASCADE` / `RESTRICT` | 连接实体：删队/删老师时评估记录跟着走 | `score CHECK BETWEEN 0 AND 100` |

**Step 2 — DDL**（SQLite 3.53.1 实测可执行）

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE Teacher (
    staffID INTEGER PRIMARY KEY,
    tName   TEXT NOT NULL,
    gender  TEXT NOT NULL CHECK (gender IN ('M','F'))
);

CREATE TABLE Topic (
    topicID     INTEGER PRIMARY KEY,
    title       TEXT NOT NULL,
    description TEXT NOT NULL,
    staffID     INTEGER NOT NULL UNIQUE,      -- 1:1：每个老师恰好一个 topic
    FOREIGN KEY (staffID) REFERENCES Teacher(staffID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE Team (
    teamID       INTEGER PRIMARY KEY,
    teamName     TEXT NOT NULL UNIQUE,
    supervisorID INTEGER NOT NULL,
    topicID      INTEGER UNIQUE,              -- 1:1：每队至多一个 topic
    FOREIGN KEY (supervisorID) REFERENCES Teacher(staffID)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (topicID) REFERENCES Topic(topicID)
        ON UPDATE CASCADE ON DELETE SET NULL
);

CREATE TABLE Student (
    studentID INTEGER PRIMARY KEY,
    sName     TEXT NOT NULL,
    gender    TEXT NOT NULL CHECK (gender IN ('M','F')),
    teamID    INTEGER NOT NULL,               -- 每个学生只属于一个队
    FOREIGN KEY (teamID) REFERENCES Team(teamID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE Assessment (
    teamID  INTEGER NOT NULL,
    staffID INTEGER NOT NULL,
    score   INTEGER NOT NULL CHECK (score BETWEEN 0 AND 100),
    PRIMARY KEY (teamID, staffID),            -- 同一老师对同一队只评一次
    FOREIGN KEY (teamID)  REFERENCES Team(teamID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (staffID) REFERENCES Teacher(staffID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);
```

**得分点**：8 分 ≈ **2 分** 5 张表齐全（含 M:M 拆出的 `Assessment`）+ **2 分** 每表 PK（`Assessment` 复合 PK）+ **2 分** FK 方向正确（`Topic.staffID`、`Team.supervisorID`、`Team.topicID`、`Student.teamID`、`Assessment` 的两个 FK）+ **1 分** 两个 1:1 用 `UNIQUE` 落到列上（`Topic.staffID UNIQUE`、`Team.topicID UNIQUE`）+ **1 分** RI 动作 + `CHECK` + `NOT NULL`。

**中文批注**：① GRP 的 DDL 比奥运多一层难点：**1:1 关系在关系模型里用「FK + UNIQUE」实现**（`Topic.staffID` 加 `UNIQUE` 后，一个老师只能有一个 topic；`Team.topicID` 加 `UNIQUE` 后，一个 topic 只能分给一个队）——这是 L6 p33 与 L7 p23/p15 的知识点；② `Team.topicID` 允许 NULL（题目没要求建队时立刻分配题目），`UNIQUE` 在 SQLite 里允许多个 NULL，正好符合"至多一个"；③ `Assessment` 的 PK 用 `(teamID, staffID)`，天然阻止同一老师重复评同一队；④ "exactly three" 无法用 DDL 表达（要触发器/应用层），写进假设；⑤ `ON DELETE` 要能解释：删队 → 评估记录 `CASCADE`（随队消失）；删老师 → `RESTRICT`（有评估记录的老师不该被删）。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 5 张表齐全但 1:1 没用 `UNIQUE`（`Topic.staffID` / `Team.topicID`） | **6 / 8**（1:1 那 1 分丢） |
| `Assessment` 用单列 `id` PK、不做 `(teamID, staffID)` 唯一 | **7 / 8** |
| 漏 `Assessment`，把 `score` 塞进 `Team` | **4–5 / 8** |
| FK 写了但不给 `ON DELETE`/`ON UPDATE` | **6 / 8** |
| 把 `Topic` 做成 team 的属性（不建表），`title`/`description` 塞进 `Team` | **5 / 8**（表结构 2 分 + 1:1 分丢） |
| 不列表、不说明 PK/FK，只贴 SQL | **6 / 8** |

**验证（SQLite 3.53.1）**：5 张 `CREATE TABLE` + 示例数据全部 `OK`；随后破坏约束均被拒绝：

```sql
INSERT INTO Topic VALUES (5, 'Extra', 'x', 1);
```

→ `IntegrityError: UNIQUE constraint failed: Topic.staffID`（老师 1 已有一个 topic，1:1 生效）

```sql
INSERT INTO Team VALUES (5, 'Team Epsilon', 1, 1);
```

→ `IntegrityError: UNIQUE constraint failed: Team.topicID`（topic 1 已分配给 team 1）

```sql
DELETE FROM Team WHERE teamID = 1;
```

→ `IntegrityError: FOREIGN KEY constraint failed`（`Student.teamID` 用 `ON DELETE RESTRICT`）

```sql
DELETE FROM Assessment WHERE teamID = 4;
```

→ `[]`（执行成功，0 行输出；`ON DELETE CASCADE` 让随队删除可行）

**来源**：L7 p8（ERD → 库的 4 步）、p14（约束种类）、p15（PK 与 UNIQUE）、p23（**FK 必须引用 UNIQUE/PK 列**、M:1 用 FK、M:M 拆连接表）、p24–p25（连接表复合 PK）、p27（参照完整性三种动作 + SQLite `PRAGMA` 坑）、p28（`ON DELETE CASCADE` 例）、p32（FK 语法）；L6 p28（M:M 拆解）、p33（1:1 关系）。

---

## Q3(c) ［4 marks］

**Question.**

Please write the necessary SQL to list all IDs of students who had an average team score greater or equals to 70. ［4 marks］

**Answer.**

A student's "team score" is the average of the assessments **of the student's team** (not the student's own marks — the module has no per-student score). So join `Student` to `Assessment` through `teamID`, group by student, and keep groups whose `AVG(score) >= 70`:

```sql
SELECT s.studentID
FROM Student s
JOIN Assessment a ON a.teamID = s.teamID
GROUP BY s.studentID
HAVING AVG(a.score) >= 70;
```

Intermediate — average score per team:

| teamID | teamName | average assessment score |
| --- | --- | --- |
| 1 | Team Alpha | 75.67 |
| 2 | Team Beta | 65.00 |
| 3 | Team Gamma | 87.67 |
| 4 | Team Delta | 77.00 |

**Result (example data):** `1001, 1002, 1005, 1006` — members of Team Alpha, Team Gamma and Team Delta; Team Beta (65.00) is excluded.

| studentID |
| --- |
| 1001 |
| 1002 |
| 1005 |
| 1006 |

**得分点**：4 分 = **1 分** `Student JOIN Assessment ON teamID`（不是按 `studentID` 连！）+ **1 分** `GROUP BY s.studentID`（每人一行）+ **1 分** `AVG(a.score)`（三个老师的平均）+ **1 分** `HAVING AVG(a.score) >= 70`（聚合条件必须 `HAVING`，写 `WHERE` 直接语法错）。

**中文批注**：三个坑：① **连接键是 `teamID` 不是 `studentID`**——学生的成绩来自团队，这是本题与 2022 卷 Q2(c)（按学生自己的 mark 求平均）最大的区别；② 聚合条件放 `HAVING` 不是 `WHERE`（L9 p30 原话：WHERE filters rows **before** grouping，HAVING filters groups **after** aggregation）；③ "average team score ≥ 70"里 "≥" 是 `>=`，边界 70 要算进去。等价写法：`HAVING SUM(a.score) >= 210`（因为恰好 3 个老师，$\sum \ge 210 \iff \bar{x} \ge 70$），但用 `AVG` 更直接、不依赖"恰好 3 人"的假设。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 按 `studentID` 连接（`ON s.studentID = a.studentID`，Assessment 没有这列 ⇒ 报错） | **1 / 4**（连接语义错） |
| `GROUP BY s.teamID`（按队分组，输出 teamID 而不是 studentID） | **2 / 4** |
| `WHERE AVG(a.score) >= 70`（聚合函数放 WHERE ⇒ 语法错） | **3 / 4**（思路对，位置错） |
| `HAVING AVG(a.score) > 70`（用了严格大于） | **3 / 4** |
| 只算 `Assessment` 一张表、不连 `Student`（拿不到学生 ID） | **2 / 4** |
| 完整正确（含 `>= 70`） | **4 / 4** |

**验证（SQLite 3.53.1，**示例数据**）**：

```sql
-- 中间：每队平均分
SELECT t.teamID, t.teamName, AVG(a.score) AS teamAverage
FROM Team t JOIN Assessment a ON a.teamID = t.teamID
GROUP BY t.teamID, t.teamName ORDER BY t.teamID;
```

→ `[(1, 'Team Alpha', 75.66666666666667), (2, 'Team Beta', 65.0), (3, 'Team Gamma', 87.66666666666667), (4, 'Team Delta', 77.0)]`

```sql
-- 答案
SELECT s.studentID
FROM Student s JOIN Assessment a ON a.teamID = s.teamID
GROUP BY s.studentID
HAVING AVG(a.score) >= 70
ORDER BY s.studentID;
```

→ `[(1001,), (1002,), (1005,), (1006,)]`

```sql
-- 交叉验算：带上名字，确认所属队
SELECT s.studentID, s.sName, s.teamID
FROM Student s JOIN Assessment a ON a.teamID = s.teamID
GROUP BY s.studentID, s.sName, s.teamID
HAVING AVG(a.score) >= 70 ORDER BY s.studentID;
```

→ `[(1001, 'Amy Liu', 1), (1002, 'Ben Zhou', 1), (1005, 'Ella Sun', 3), (1006, 'Frank Hu', 4)]`

**来源**：L9 p22（`AVG`）、p28（`GROUP BY`：非聚合列必须在 GROUP BY 中）、**p30–p31（HAVING 与 WHERE 的分工）**；L10 p13（INNER JOIN + `ON`）。

## 建库脚本（2022 卷：Student / Module / Mark）

> 卷面只给三张表的数据，**没给主键/外键声明**；下面按 L3 的规则补全（每个关系有主键、外键指向父关系的候选键），并显式打开 SQLite 外键检查（L7 p27 的坑）。
> 本卷数据干净（8 条 Mark 记录，sID/mCode 都能在父表找到），无需修补。卷面 Q2(a)(iii) 的 `mCode=DBI` / `mCode=MCS` 没加引号是卷面写法，关系代数里字符串常量要带引号。

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE Student (
    sID   INTEGER PRIMARY KEY,
    sName TEXT NOT NULL
);

CREATE TABLE Module (
    mCode  TEXT PRIMARY KEY,
    mTitle TEXT NOT NULL
);

CREATE TABLE Mark (
    sID   INTEGER NOT NULL,
    mCode TEXT    NOT NULL,
    mark  INTEGER NOT NULL CHECK (mark BETWEEN 0 AND 100),
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID)   REFERENCES Student(sID)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

INSERT INTO Student VALUES (1,'Tom'),(2,'John'),(3,'Mike');

INSERT INTO Module VALUES
    ('DBI','Databases and Interfaces'),
    ('PGA','Programming and Algorithms'),
    ('MCS','Mathematics for Computer Scientists');

INSERT INTO Mark VALUES
    (1,'DBI',30), (1,'PGA',60), (1,'MCS',80),
    (2,'DBI',60), (2,'MCS',45),
    (3,'DBI',71), (3,'PGA',35), (3,'MCS',60);
```

**卷面数据（原样）**

*Student*

| sID | sName |
| --- | --- |
| 1 | Tom |
| 2 | John |
| 3 | Mike |

*Module*

| mCode | mTitle |
| --- | --- |
| DBI | Databases and Interfaces |
| PGA | Programming and Algorithms |
| MCS | Mathematics for Computer Scientists |

*Mark*

| sID | mCode | mark |
| --- | --- | --- |
| 1 | DBI | 30 |
| 1 | PGA | 60 |
| 1 | MCS | 80 |
| 2 | DBI | 60 |
| 2 | MCS | 45 |
| 3 | DBI | 71 |
| 3 | PGA | 35 |
| 3 | MCS | 60 |

> 实测确认：`SELECT * FROM Mark;` 返回上面 8 行；插入不存在的 `sID`/`mCode` 会报 `IntegrityError: FOREIGN KEY constraint failed`。

---

# 2022 · Question TWO ［15 marks］

## Q2(a) ［1 + 2 + 3 = 6 marks］

**Question.**

Write down the results of the following relational algebra expressions. If an expression is not valid, please explain the reason.

i. $\sigma_{sID = 1 \ \text{and}\ mark > 65}(Mark)$ ［1 mark］
ii. $\pi_{mTitle}(Module \bowtie \sigma_{mark<40}(Mark))$ ［2 marks］
iii. $\pi_{sName}(Student \bowtie \sigma_{mark>70\ \text{and}\ mCode=DBI}(Mark)) \ \cup\ \pi_{sName}(Student \bowtie \sigma_{mark>70\ \text{and}\ mCode=MCS}(Mark))$ ［3 marks］

---

### Q2(a)(i) ［1 mark］

**Answer.**

The expression is **valid**: $\sigma$ filters tuples of `Mark` by the condition $sID = 1 \wedge mark > 65$. Tom's marks are 30 (DBI), 60 (PGA), 80 (MCS); only 80 is greater than 65:

| sID | mCode | mark |
| --- | --- | --- |
| 1 | MCS | 80 |

**Answer: one tuple, $(1, \text{MCS}, 80)$.**

**得分点**：1 分 = 只保留 `(1, MCS, 80)` 这一行。写成 Tom 的三行（没做选择）、或把 60 也算成 `> 65`、或只写 `80` 不写 `sID/mCode`，都不给分。

**中文批注**：三卷里唯一一道"正常题"——2024-25 和 2023-24 的同位题都是**无效表达式**，2022 这题是干净的 σ。别反而想太多。两个易错点：① `mark > 65` 不含 65 本身，Tom 的 60 不满足；② 结果必须保留 `Mark` 的**所有**属性（`sID, mCode, mark`），不是只给分数。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 给出 Tom 的全部三行 `(1,DBI,30),(1,PGA,60),(1,MCS,80)` | **0 / 1** |
| 只写 `80`（不写 sID/mCode） | **0 / 1** |
| 把 `(1,PGA,60)` 也收进来（把 60 当 > 65） | **0 / 1** |
| `(1, MCS, 80)` | **1 / 1** |
| 答"表达式无效"（看错题） | **0 / 1** |

**验证（SQLite 3.53.1）**：

```sql
SELECT * FROM Mark WHERE sID = 1 AND mark > 65;
```

→ `[(1, 'MCS', 80)]`

**来源**：L4 p8（selection 定义）、p11（σ 例）。

---

### Q2(a)(ii) ［2 marks］

**Answer.**

**Step 1 — selection** $\sigma_{mark<40}(Mark)$ (2 tuples):

| sID | mCode | mark |
| --- | --- | --- |
| 1 | DBI | 30 |
| 3 | PGA | 35 |

**Step 2 — natural join** $Module \bowtie \sigma_{mark<40}(Mark)$ on the common attribute `mCode`:

| mCode | mTitle | sID | mark |
| --- | --- | --- | --- |
| DBI | Databases and Interfaces | 1 | 30 |
| PGA | Programming and Algorithms | 3 | 35 |

**Step 3 — projection** $\pi_{mTitle}$:

| mTitle |
| --- |
| Databases and Interfaces |
| Programming and Algorithms |

**Answer: two module titles.**

**得分点**：2 分 = **1 分** σ 结果 2 行（`30` 与 `35`，不含 45/60/71/80）+ **1 分** 自然连接后取 `mTitle`，给出两个标题。只给标题不写中间步骤最多 1 分。

**中文批注**：① 自然连接只在同名属性 `mCode` 上等值；② `mark < 40` 只有两行（30、35），45 不满足；③ `π` 之后保留的是 `mTitle`，不是 `mCode`——题目要"结果"就写标题；④ 两个标题都要写全（"Mathematics for Computer Scientists" 不在结果里，因为 60/45 都 ≥ 40）。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 漏掉 sID=3 的 PGA 35 ⇒ 只给 1 个标题 | **1 / 2** |
| 输出 `mCode` 而不是 `mTitle` | **1 / 2** |
| 把 `mark < 40` 当 `mark > 40` ⇒ 6 行、3 个标题全出现 | **0 / 2** |
| 不连接 `Module`，只给 Mark 行 | **1 / 2** |
| 两个标题（顺序任意） | **2 / 2** |

**验证（SQLite 3.53.1）**：

```sql
SELECT * FROM Mark WHERE mark < 40;
```

→ `[(1, 'DBI', 30), (3, 'PGA', 35)]`

```sql
SELECT * FROM Module NATURAL JOIN (SELECT * FROM Mark WHERE mark < 40);
```

→ `[('DBI', 'Databases and Interfaces', 1, 30), ('PGA', 'Programming and Algorithms', 3, 35)]`

```sql
SELECT DISTINCT m.mTitle FROM Module m JOIN Mark k ON m.mCode = k.mCode
WHERE k.mark < 40 ORDER BY m.mTitle;
```

→ `[('Databases and Interfaces',), ('Programming and Algorithms',)]`

**来源**：L4 p8（σ）、p21（Natural Join）、p12（π）。

---

### Q2(a)(iii) ［3 marks］

**Answer.**

**Operand 1** — $\pi_{sName}(Student \bowtie \sigma_{mark>70 \wedge mCode=DBI}(Mark))$

$\sigma_{mark>70 \wedge mCode=DBI}(Mark)$:

| sID | mCode | mark |
| --- | --- | --- |
| 3 | DBI | 71 |

after $Student \bowtie$ (on `sID`) and $\pi_{sName}$:

| sName |
| --- |
| Mike |

**Operand 2** — $\pi_{sName}(Student \bowtie \sigma_{mark>70 \wedge mCode=MCS}(Mark))$

$\sigma_{mark>70 \wedge mCode=MCS}(Mark)$:

| sID | mCode | mark |
| --- | --- | --- |
| 1 | MCS | 80 |

after $Student \bowtie$ and $\pi_{sName}$:

| sName |
| --- |
| Tom |

**Union.** Both operands are single-attribute relations over `sName`, hence **union-compatible** (L4 p16) and $\cup$ applies:

$$\{Mike\} \cup \{Tom\} = \{Mike, Tom\}$$

**Answer: two tuples — `Mike` and `Tom`.**

**得分点**：3 分 = **1 分** operand 1 = {Mike}（DBI 只有 Mike 的 71 满足 `> 70`；John 的 60、Tom 的 30 不够）+ **1 分** operand 2 = {Tom}（MCS 只有 Tom 的 80 满足；John 45、Mike 60 不够）+ **1 分** 求并得 {Mike, Tom} 并点出 union-compatible。

**中文批注**：① 两个操作数分别按**不同 `mCode`** 过滤，别串行；② `mark > 70` 不含 70，且本题没有 70 分的记录，边界不影响，但 `71` 是**刚好**满足的最小值，别把它漏掉；③ 运算符是 **∪** 不是 ∩——两个集合 ({Mike} 与 {Tom}) 交集为空；④ 系数的两个 π 结果都是单属性 `sName`，union-compatible 那句是第 3 分的落点。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 漏掉 Mike 的 DBI 71（把 71 当 ≤ 70）⇒ 只给 {Tom} | **2 / 3** |
| 把 ∩ 当 ∪ ⇒ ∅ | **2 / 3** |
| operand 2 把 Mike 的 MCS 60 当 > 70 ⇒ {Tom, Mike} | **2 / 3** |
| 只算一个 operand | **1 / 3** |
| {Mike, Tom} + 说明 union-compatible | **3 / 3** |

**验证（SQLite 3.53.1）**：

```sql
SELECT * FROM Mark WHERE mark > 70 AND mCode = 'DBI';
```

→ `[(3, 'DBI', 71)]`

```sql
SELECT DISTINCT s.sName FROM Student s
JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'DBI') k ON s.sID = k.sID;
```

→ `[('Mike',)]`

```sql
SELECT * FROM Mark WHERE mark > 70 AND mCode = 'MCS';
```

→ `[(1, 'MCS', 80)]`

```sql
SELECT DISTINCT s.sName FROM Student s
JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'MCS') k ON s.sID = k.sID;
```

→ `[('Tom',)]`

```sql
-- Union
SELECT DISTINCT s.sName FROM Student s JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'DBI') k ON s.sID = k.sID
UNION
SELECT DISTINCT s.sName FROM Student s JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'MCS') k ON s.sID = k.sID;
```

→ `[('Mike',), ('Tom',)]`

**来源**：L4 **p15**（Union）、**p16**（union-compatible）、p21（Natural Join）、p8（σ）、p12（π）。

---

## Q2(b) ［2 marks］

**Question.**

List the output of the following SQL query:

```sql
SELECT sName, mTitle, mCode, mark
FROM Student NATURAL JOIN Mark NATURAL JOIN Module
WHERE sID NOT IN ( SELECT sID FROM Mark WHERE mark < 40)
ORDER BY mark;
```

［2 marks］

**Answer.**

**Step 1 — inner query.** Students with at least one mark below 40:

```sql
SELECT sID FROM Mark WHERE mark < 40;
```

→ `sID` = 1 (Tom, DBI 30) and 3 (Mike, PGA 35) = $\{1, 3\}$.

**Step 2 — outer query.** `NOT IN {1,3}` keeps only `sID = 2` (John). The natural joins attach `sName` and `mTitle` on `sID`/`mCode`; John has two rows:

| sName | mTitle | mCode | mark |
| --- | --- | --- | --- |
| John | Mathematics for Computer Scientists | MCS | 45 |
| John | Databases and Interfaces | DBI | 60 |

**Step 3 — `ORDER BY mark`** (ascending, default) puts 45 before 60, as shown.

**Output (2 rows):**

| sName | mTitle | mCode | mark |
| --- | --- | --- | --- |
| John | Mathematics for Computer Scientists | MCS | 45 |
| John | Databases and Interfaces | DBI | 60 |

**得分点**：2 分 = **1 分** 行集合正确（只剩 John 的两行；Tom 因 DBI 30、Mike 因 PGA 35 被 `NOT IN` 排除）+ **1 分** 排序与列都对（`mark` **升序** 45 在前 60 在后；输出 4 列）。

**中文批注**：① `NOT IN (1,3)` 排掉的是**整个学生**，不是单条成绩——所以 Tom 的 60/80 和 Mike 的 60/71 都不出现；② 最容易翻车的是**排序**：`ORDER BY mark` 默认 `ASC`，45 在前；若顺手写 `DESC` 就反了；③ 4 列顺序照题目抄（`sName, mTitle, mCode, mark`）；④ `NATURAL JOIN` 链先按 `sID` 再按 `mCode`。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 列出 `mark` 降序（DBI 60 在前） | **1 / 2** |
| 只排除 Tom（漏 Mike 的 PGA 35）⇒ 多出 Mike 两行 | **1 / 2** |
| 输出了 Tom/Mike 的行（把 `NOT IN` 做成 `IN`） | **0 / 2** |
| John 两行正确但漏 `mCode` 列（只 3 列） | **1 / 2** |
| 两行 + 升序 + 4 列 | **2 / 2** |

**验证（SQLite 3.53.1）**：

```sql
SELECT sID FROM Mark WHERE mark < 40;
```

→ `[(1,), (3,)]`

```sql
SELECT sName, mTitle, mCode, mark
FROM Student NATURAL JOIN Mark NATURAL JOIN Module
WHERE sID NOT IN (SELECT sID FROM Mark WHERE mark < 40)
ORDER BY mark;
```

→ `[('John', 'Mathematics for Computer Scientists', 'MCS', 45), ('John', 'Databases and Interfaces', 'DBI', 60)]`

**来源**：L9 p11（`IN/NOT IN` 一览）、p13（`NOT IN` 子查询例）；L10 p20（NATURAL JOIN 链）；L8 p16–p17（ORDER BY 单列/多列，`ASC` 是默认值）。

---

## Q2(c) ［4 marks］

**Question.**

Write an SQL query which returns the name, average mark, and range of marks (an individual student's highest mark minus their lowest mark) for each student. ［4 marks］

**Answer.**

```sql
SELECT s.sName,
       AVG(m.mark)                AS averageMark,
       MAX(m.mark) - MIN(m.mark)  AS markRange
FROM Student s
JOIN Mark m ON s.sID = m.sID
GROUP BY s.sID, s.sName;
```

**Result:**

| sName | averageMark | markRange |
| --- | --- | --- |
| Tom | 56.666… | 50 |
| John | 52.5 | 15 |
| Mike | 55.333… | 36 |

(`ROUND(AVG(m.mark), 2)` gives 56.67 / 52.5 / 55.33 — same marks, nicer display.)

**得分点**：4 分 = **1 分** `JOIN … ON s.sID = m.sID` 把学生和成绩对上 + **1 分** `AVG(m.mark)` 按学生分组求平均 + **1 分** `MAX(mark) - MIN(mark)` 极差（题目已给定义）+ **1 分** 每人一行、且 John 按**两门**课平均（52.5，不是 105/3）。

**中文批注**：① 极差 = `MAX - MIN`，不是"所有学生的 max - min"；② John 只修了两门（DBI 60、MCS 45），平均是 52.5——不要为了"统一除以 3"把 John 算成 35；③ `GROUP BY s.sID, s.sName` 比只 `GROUP BY sName` 稳（重名不合并）；④ 若要保留没有成绩的学生，用 `LEFT JOIN`（本题数据每个学生都有成绩，输出相同）；⑤ 卷面要求"for each student"，`LEFT JOIN` 才能严格覆盖"0 门课"的学生（此时 `AVG`/极差为 NULL）——可写一句作为加分说明。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 极差写成"全班最高 - 全班最低"（80 − 30 = 50 给每个学生） | **2 / 4**（平均分对，极差语义错） |
| John 的平均除以 3 门（(60+45)/3 = 35） | **2 / 4** |
| 用 `SUM(mark)` 代替 `AVG(mark)` | **2 / 4** |
| 漏 `GROUP BY`（只返回一行全体平均） | **1 / 4** |
| `AVG`、极差、每人一行都对 | **4 / 4** |
| 用 `COUNT`/`DISTINCT` 绕（无意义但语法过） | **1 / 4** |

**验证（SQLite 3.53.1）**：

```sql
SELECT s.sID, s.sName, AVG(m.mark) AS avgMark, MAX(m.mark) - MIN(m.mark) AS markRange
FROM Student s JOIN Mark m ON s.sID = m.sID
GROUP BY s.sID, s.sName ORDER BY s.sID;
```

→ `[(1, 'Tom', 56.666666666666664, 50), (2, 'John', 52.5, 15), (3, 'Mike', 55.333333333333336, 36)]`

```sql
-- 显示友好的版本
SELECT s.sName, ROUND(AVG(m.mark), 2) AS averageMark, MAX(m.mark) - MIN(m.mark) AS markRange
FROM Student s JOIN Mark m ON s.sID = m.sID
GROUP BY s.sID, s.sName ORDER BY s.sID;
```

→ `[('Tom', 56.67, 50), ('John', 52.5, 15), ('Mike', 55.33, 36)]`

```sql
-- 若学生没有成绩也要出现（本题数据下输出相同）
SELECT s.sID, s.sName, AVG(m.mark), MAX(m.mark) - MIN(m.mark)
FROM Student s LEFT JOIN Mark m ON s.sID = m.sID
GROUP BY s.sID, s.sName ORDER BY s.sID;
```

→ `[(1, 'Tom', 56.666666666666664, 50), (2, 'John', 52.5, 15), (3, 'Mike', 55.333333333333336, 36)]`

**来源**：L9 p22（`AVG` / `MAX` / `MIN`）、**p25（`MAX(Grade) - MIN(Grade) AS 'Range of Marks'` 的课件原例）**、p28（`GROUP BY`）；L10 p13（INNER JOIN + `ON`）、p16–p17（LEFT JOIN）。

---

## Q2(d) ［3 marks］

**Question.**

As an application developer, what are the advantages of utilising a DBMS over writing your own storage solution? ［3 marks］

**Answer.**

**(1) Centralised, standards-based data management.** A DBMS replaces each application's bespoke file format with one standard interface for creating, reading, updating and deleting data (L2 p9–p10). This removes the problems of file-based storage: no standards, incompatible file formats, data duplication, data dependence, fixed queries, concurrency problems, weak security and no theoretical foundations (L2 p8).

**(2) Better data consistency, integrity and security.** Because all data is managed centrally and storage details are abstracted, a DBMS improves data consistency, integrity, security and access control (L2 p9); it can enforce constraints and referential integrity (L3/L7), and only authorised users can access the data (L2 p11).

**(3) Concurrency, recovery and integration.** A DBMS guarantees that all updates corresponding to an action are made or none is (atomicity / transactions), handles correct updates when multiple users work concurrently, recovers the database when it is damaged, and integrates with other software (L2 p11). Writing all of that from scratch would be a huge, error-prone software-engineering effort.

**得分点**：3 分 = 三组不同角度，每组 1 分：**1 分** 去除文件存储的 7 个问题（standards / incompatible formats / duplication / data dependence / fixed queries / concurrency / security）+ **1 分** consistency / integrity / security / access 的改进 + **1 分** 并发控制 / 故障恢复 / 事务（all-or-nothing）/ 集成能力。三组里任选三条写清就满分；只写 "easier and faster" 最多 1 分。

**中文批注**：这是 L2 的原文题，最省力的答法是「**p8 的问题清单** 对打 **p9–p11 的 DBMS 功能清单**」：p8 说文件存储有 7 个问题，p11 列的 DBMS 功能恰好一条条对应（并发、恢复、授权、集成）。答题时**分点写、用课件英文术语**（data independence、concurrency、recovery、authorisation、referential integrity）比用 "better/easier" 得分高。别把 DBMS 和"数据库"混为一谈——DBMS 是**管理**数据库的系统软件。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 只写 "it is faster / easier / safer"，没有术语 | **1 / 3** |
| 列三条但都是同义（security、safety、protection） | **1 / 3** |
| 写成"数据库比文件好的地方"但不提 DBMS（DBMS vs 数据库概念混） | **1–2 / 3** |
| 提到事务/ACID/并发/恢复 + 一致性/完整性 + 无标准格式 | **3 / 3** |
| 只写"可以多人用" | **1 / 3** |

**验证（课件原文核对，无 SQL 可跑）**：L2 p8 列 *"No standards. Incompatible file formats. Data duplication. Data dependence. Fixed queries. Concurrency. Security. No theoretical foundations."*；L2 p9 列 *"A DBMS provides centralised data management and abstracts storage details. This improves data consistency, integrity, security, and access."*；L2 p11 列 *"Ensure either that all the updates … are made or that none of them is made … Ensure that DB is updated correctly when multiple users are updating it concurrently … Recover the DB in the event it is damaged … Ensure that only authorised users can access the DB … Be capable of integrating with other software."* 本文答案与这三页原文逐点对应。

**来源**：L2 **p6–p8**（文件存储的问题）、**p9**（DBMS 提供 DDL/DML/DCL/DQL + centralised management + consistency/integrity/security/access）、**p10**（统一接口示意）、**p11**（DBMS 功能清单：原子更新、并发、恢复、授权、集成）。

---

# 2022 · Question THREE ［20 marks］

> 场景：计算机科学学术会议投稿系统。卷面**没有给建库数据**（设计题）；Q3(c) 的验证用**本文自拟的示例数据**（明确标注）。

## Q3(a) ［8 marks］

**Question.**

You are asked to design a database for a computer science conference. The conference is organised as follows:
- Several months before the conference is held, authors submit their papers to the conference for review. Each author may submit multiple papers, and each paper may have several authors.
- After submission, the papers are assigned to reviewers. Each paper will have at least 3 reviewers. A reviewer may be reviewing more than 1 paper. As all the reviewers are computer scientists, it is likely that they will submit papers to this conference as well. However, they are not allowed to review their own papers.
- Reviewers will produce a review for each paper they are assigned. Each review represents either a positive or a negative recommendation. A paper will be included in the conference proceedings, if all its reviews are positive. The organisers need to know which papers are accepted.
- Both authors and reviewers are participants of the conference. They should register in the system by providing their names and email addresses, and will be assigned with a unique ID.
- All papers submitted to the conference should also be registered in the system. In addition to the authorship, each paper also has a title and a unique paper ID.

Note, it is expected that you make reasonable assumptions … Assumptions should be written down. Draw the Entity Relationship Diagram (ERD) for the computer science conference. Please draw all entities, attributes in entities, and the cardinalities between entities. Reduce all Many to Many relationships in the diagram to 1 to Many relationships. ［8 marks］

**Answer.**

**Reading the description.**

- Entities (nouns): **PARTICIPANT** (authors and reviewers are both participants), **PAPER**; the M:M "author writes paper" needs **AUTHORSHIP**; the M:M "reviewer is assigned paper" needs **ASSIGNMENT**; each assignment produces one **REVIEW**.
- Relationships (verbs):
  - participant **writes** paper → M:M ⇒ split: PARTICIPANT 1:M AUTHORSHIP M:1 PAPER
  - paper **is assigned to** reviewer → M:M ⇒ split: PAPER 1:M ASSIGNMENT M:1 PARTICIPANT (a participant may also be an author — same entity, per the description)
  - assignment **produces** review → **1:1** (each review corresponds to one reviewer–paper assignment)
  - "a paper is accepted iff **all** its reviews are positive" → this is a **derived** (computed) property, not an entity; it is obtained by querying `REVIEW` (Q3(c)), so it is not stored as an attribute.

**Mermaid ERD**

```mermaid
erDiagram
    PARTICIPANT ||--o{ AUTHORSHIP : writes
    PAPER ||--|{ AUTHORSHIP : "is written by"
    PARTICIPANT ||--o{ ASSIGNMENT : "referees"
    PAPER ||--|{ ASSIGNMENT : "is assigned to"
    ASSIGNMENT ||--|| REVIEW : produces

    PARTICIPANT {
        INTEGER participantID PK
        TEXT pName
        TEXT email
    }
    PAPER {
        INTEGER paperID PK
        TEXT title
    }
    AUTHORSHIP {
        INTEGER participantID PK
        INTEGER paperID PK
    }
    ASSIGNMENT {
        INTEGER paperID PK
        INTEGER reviewerID PK
    }
    REVIEW {
        INTEGER reviewID PK
        INTEGER paperID FK
        INTEGER reviewerID FK
        TEXT recommendation
    }
```

**实体 / 联系 / 基数文字表**

| # | 实体 1 | 联系 | 实体 2 | 基数 | 依据与说明 |
| --- | --- | --- | --- | --- | --- |
| 1 | PARTICIPANT | writes（authorship） | PAPER | **M : M → 1:M + 1:M** | "Each author may submit multiple papers, and each paper may have several authors." ⇒ 连接实体 **AUTHORSHIP(participantID, paperID)**（L6 p28） |
| 2 | PARTICIPANT | referees（assignment） | PAPER | **M : M → 1:M + 1:M** | "Each paper will have at least 3 reviewers. A reviewer may be reviewing more than 1 paper." ⇒ 连接实体 **ASSIGNMENT(paperID, reviewerID)** |
| 3 | ASSIGNMENT | produces | REVIEW | **1 : 1** | "Reviewers will produce a review for each paper they are assigned" ⇒ 一条受派记录对应一条评审意见；`recommendation ∈ {positive, negative}` |
| 4 | PAPER | accepted? | — | **派生** | "A paper will be included … if all its reviews are positive" ⇒ 不是实体/属性，由 REVIEW 聚合得出（Q3(c) 的查询），可另建视图 |

**Assumptions（题目要求写下来）**

1. Authors and reviewers are the **same** kind of object, `PARTICIPANT` (the description says *"Both authors and reviewers are participants"*, and reviewers may also submit papers) — one entity, with roles determined by the relationships.
2. Each participant has a system-assigned unique integer ID; `email` is UNIQUE (assumed one email per person).
3. A paper has at least one author; `AUTHORSHIP` carries no extra attributes (authorship is just the relationship).
4. Each paper is assigned **at least three** reviewers; a reviewer may be assigned many papers; there is no upper limit on reviewers per paper. The "≥ 3" rule is a business rule enforced by the application (a table constraint cannot count children).
5. **A reviewer is not allowed to review their own paper.** This cannot be expressed with a plain foreign key (it compares two different paths to the same person); it is enforced by a trigger / application check. Assumption: no self-review exists in the data.
6. Each assignment produces exactly one review; a review's recommendation is either `'positive'` or `'negative'` (no "neutral" / "maybe").
7. A paper is **accepted** iff it has at least one review and **all** its reviews are positive. Acceptance is derived at query time (or maintained as a derived flag by the application), not stored redundantly.
8. Paper titles are not necessarily unique; the surrogate `paperID` is the key.
9. There is no separate "proceedings" entity — the conference proceedings is just the set of accepted papers.

**得分点**：8 分 ≈ **3 分** 实体与属性（PARTICIPANT / PAPER / AUTHORSHIP / ASSIGNMENT / REVIEW 及关键属性 + PK 下划线）+ **2 分** 联系（writes / assigned / produces 的方向与名字）+ **1 分** 基数（两条 M:M 拆成 1:M、review 1:1）+ **1 分** M:M 拆解正确（两个连接实体，不是一张大表）+ **1 分** 假设清单（尤其 "reviewer ≠ author of same paper"、"accepted 是派生的" 两条）。

**中文批注**：会议题的精髓是**"参与者只有一种，但扮演两种角色"**：作者和评审都是 `PARTICIPANT`，所以不能建两张表（Authors、Reviewers），否则同一个人既是作者又是评审时数据会重复且无法表达"不能评审自己的论文"。这正是题干那句 "As all the reviewers are computer scientists, it is likely that they will submit papers to this conference as well" 的用意。三个坑：① M:M 有两个（写论文、被分配评审），要两个连接实体；② "至少 3 个评审"是计数约束，FK 表达不了，写进假设；③ "所有评审 positive 才录用"是**全称条件**，别把它建成 paper 的一个 `accepted` 布尔属性就完事——那样每次评审变化都要手动改，而且无法用 DDL 保证一致；写成派生查询（Q3(c)）才是正解。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| 建 `AUTHOR` 和 `REVIEWER` 两张表（同一人两条记录） | **5–6 / 8**（"both are participants" 那 2–3 分丢，且无法表达"不能自评"） |
| 把 `accepted` 建成 PAPER 的属性、忽略"所有评审 positive"的派生性 | **6–7 / 8**（假设分扣；实体本身不算错） |
| 两个 M:M 只拆了一个（另一个直接画菱形） | **6–7 / 8** |
| 漏 REVIEW 实体（把 recommendation 塞进 ASSIGNMENT 也**可接受**） | **7 / 8**（若 ASSIGNMENT 含 recommendation，属合并建模，基本不扣） |
| 基数全标 1:M（不区分 review 的 1:1） | **6–7 / 8** |
| 不写 assumptions | **7 / 8** |

**验证**：① Mermaid 语法自检通过（5 条联系线 + 5 个实体块）；② 由该图导出的 DDL 在 SQLite 3.53.1 建库成功（5 张表，Q3(b)）；③ Q3(c) 在示例数据上真实返回 `[(1,), (3,), (5,)]`；④ `ON DELETE CASCADE` 实测：删 paper 1 后它的 2 条 authorship 和 3 条 review 都跟着消失（见 Q3(b) 验证）。

**来源**：L5 p15（联系）、p18（**cardinality ratio：M:M**）、p19–p20（菱形表示联系 + 两端标基数）；L6 p4（名词/动词法）、**p26–p29（M:M 难表示 → 拆成两条 1:M + 附加实体）**、p33（1:1 关系）、p36（主键下划线）、p37（考试要求：identify → draw → explain M:M 的问题与解法）。

---

## Q3(b) ［8 marks］

**Question.**

Write the necessary SQL code to represent your database design in a modern DBMS system. Be certain to indicate primary keys and referential integrity constraints. Sensible referential integrity constraints should be assumed if they are not clearly described in the problem description. ［8 marks］

**Answer.**

**Step 1 — PK / FK / RI plan**

| 表 | 主键（PK） | 外键（FK）→ 被引用关系 | ON UPDATE / ON DELETE | 为什么 | 其它约束 |
| --- | --- | --- | --- | --- | --- |
| `Participant` | `participantID` | – | – | 顶层父表（作者/评审共用） | `email UNIQUE` |
| `Paper` | `paperID` | – | – | 顶层父表 | `title NOT NULL` |
| `Authorship` | `(participantID, paperID)` 复合 | `participantID → Participant`；`paperID → Paper` | `CASCADE` / `CASCADE`；`CASCADE` / `CASCADE` | 连接实体：删人/删论文时作者关系无意义，跟着删 | – |
| `Assignment` | `(paperID, reviewerID)` 复合 | `paperID → Paper`；`reviewerID → Participant` | `CASCADE` / `CASCADE`；`CASCADE` / `RESTRICT` | 连接实体：删论文带走评审任务；删还有评审任务的参与者应被拒 | – |
| `Review` | `reviewID` | `(paperID, reviewerID) → Assignment(paperID, reviewerID)` | `CASCADE` / `CASCADE` | 一条评审必须对应一条受派记录（**复合 FK**，L7 p23：FK 必须引用 UNIQUE/PK 列，`Assignment` 的复合 PK 正好满足） | `recommendation CHECK IN ('positive','negative')`；`UNIQUE(paperID, reviewerID)` |

**Step 2 — DDL**（SQLite 3.53.1 实测可执行）

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE Participant (
    participantID INTEGER PRIMARY KEY,
    pName         TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE
);

CREATE TABLE Paper (
    paperID INTEGER PRIMARY KEY,
    title   TEXT NOT NULL
);

CREATE TABLE Authorship (
    participantID INTEGER NOT NULL,
    paperID       INTEGER NOT NULL,
    PRIMARY KEY (participantID, paperID),
    FOREIGN KEY (participantID) REFERENCES Participant(participantID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (paperID) REFERENCES Paper(paperID)
        ON UPDATE CASCADE ON DELETE CASCADE
);

CREATE TABLE Assignment (
    paperID    INTEGER NOT NULL,
    reviewerID INTEGER NOT NULL,
    PRIMARY KEY (paperID, reviewerID),
    FOREIGN KEY (paperID) REFERENCES Paper(paperID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (reviewerID) REFERENCES Participant(participantID)
        ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE Review (
    reviewID       INTEGER PRIMARY KEY,
    paperID        INTEGER NOT NULL,
    reviewerID     INTEGER NOT NULL,
    recommendation TEXT NOT NULL
        CHECK (recommendation IN ('positive', 'negative')),
    UNIQUE (paperID, reviewerID),
    FOREIGN KEY (paperID, reviewerID)
        REFERENCES Assignment(paperID, reviewerID)
        ON UPDATE CASCADE ON DELETE CASCADE
);
```

**得分点**：8 分 ≈ **2 分** 5 张表齐全（含两个连接实体）+ **2 分** 每表 PK（两个连接实体用复合 PK）+ **2 分** FK 方向正确（含 `Review` 的**复合外键**指向 `Assignment`）+ **1 分** `CHECK` / `UNIQUE` / `NOT NULL` 等约束（`recommendation` 只能是 positive/negative；`email` 唯一）+ **1 分** RI 动作合理（删论文/删人时连接实体 `CASCADE`）。

**中文批注**：① **`Review` 的复合 FK 是本题最亮的一笔**：`FOREIGN KEY (paperID, reviewerID) REFERENCES Assignment(paperID, reviewerID)` —— 一条评审必须挂在一条真实存在的受派记录上，这既保证"没有被分配就不能评"，也避免同一个人对同一篇论文写两条评审（再加 `UNIQUE(paperID, reviewerID)`）。L7 p23 的原话是 *"A foreign key must reference a **UNIQUE** column in the referenced table"*，`Assignment` 的复合 PK 正好是 UNIQUE。② `recommendation` 用 `CHECK IN ('positive','negative')` 把"只有正/负"落到 DDL 上。③ **"不能评审自己的论文"无法用 FK 表达**（要比较 `Paper` 的作者集合与 `reviewerID`，是跨两条路径的约束）——只能写进假设或提一句触发器/应用层检查，答题时说明这点反而加分。④ `AUTHORSHIP` 与 `ASSIGNMENT` 都是 M:M 拆出来的连接实体，别忘了复合 PK，否则同一个人同一篇论文能插多次。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| `Review` 用 `paperID` 单列 FK 指向 `Paper`（不挂 `Assignment`） | **7 / 8**（能跑，但"评审必须有受派记录"表达不出来） |
| 两个连接实体用单列 `id` 当 PK、不做复合唯一 | **6 / 8** |
| 把 `recommendation` 建成 `BOOLEAN`/`TEXT` 但不加 `CHECK` | **7 / 8** |
| 漏 `Assignment`（把"至少 3 个评审"塞进 `Paper` 的几个列） | **4–5 / 8** |
| FK 写了但全无 `ON DELETE`/`ON UPDATE` | **6 / 8** |
| 不列表、不说明 PK/FK，只贴 SQL | **6 / 8** |

**验证（SQLite 3.53.1）**：5 张 `CREATE TABLE` + 示例数据全部 `OK`；破坏约束被拒：

```sql
-- 同一评审对同一论文只能有一条评审（UNIQUE）
INSERT INTO Review VALUES (99, 2, 1, 'positive');
```

→ `IntegrityError: UNIQUE constraint failed: Review.paperID, Review.reviewerID`

```sql
-- 删除论文 1（ON DELETE CASCADE 演示）
SELECT COUNT(*) FROM Authorship WHERE paperID = 1;   -- → [(2,)]
SELECT COUNT(*) FROM Review     WHERE paperID = 1;   -- → [(3,)]
DELETE FROM Paper WHERE paperID = 1;                 -- → []
SELECT COUNT(*) FROM Authorship WHERE paperID = 1;   -- → [(0,)]
SELECT COUNT(*) FROM Review     WHERE paperID = 1;   -- → [(0,)]
```

删论文后它的 2 条作者关系与 3 条评审意见都被 `CASCADE` 清掉，参照完整性保持。

**来源**：L7 p8（ERD → 库的 4 步）、p14（约束种类）、p15（PK 与 UNIQUE）、**p23（FK 必须引用 UNIQUE/PK 列；M:M 拆连接表）**、p24–p25（连接表复合 PK）、p27（参照完整性三种动作 + SQLite `PRAGMA` 坑）、p28（`ON DELETE CASCADE` 例）、p32（FK 语法）；L3 p22（参照完整性）。

---

## Q3(c) ［4 marks］

**Question.**

Please write the necessary SQL to list all IDs of papers that are accepted to appear in the conference. ［4 marks］

**Answer.**

"A paper is accepted iff **all** its reviews are positive." This is a **universal condition**, best written with a double `NOT EXISTS` / `EXISTS` pair (L9 p15): there must exist at least one review, and there must **not** exist a negative review.

```sql
SELECT p.paperID
FROM Paper p
WHERE EXISTS (
          SELECT 1 FROM Review r
          WHERE r.paperID = p.paperID)
  AND NOT EXISTS (
          SELECT 1 FROM Review r
          WHERE r.paperID = p.paperID
            AND r.recommendation = 'negative');
```

**Result (example data):** `1, 3, 5`.

| paperID |
| --- |
| 1 |
| 3 |
| 5 |

**Alternative (same marks) — group and keep papers with zero negative reviews** (L9 p30–p31, `HAVING`):

```sql
SELECT r.paperID
FROM Review r
GROUP BY r.paperID
HAVING SUM(CASE WHEN r.recommendation = 'negative' THEN 1 ELSE 0 END) = 0;
```

**得分点**：4 分 = **1 分** 用子查询/连接把 `Review` 与 `Paper` 按 `paperID` 对上 + **1 分** 表达"**没有** negative 评审"（`NOT EXISTS` / `COUNT(negative)=0`）+ **1 分** 处理"没有评审的论文"边界（`EXISTS` 保证至少一条评审；否则无评审论文会被误判为录用）+ **1 分** 只输出 `paperID`。

**中文批注**：① 这题的语义是**全称**（"所有评审都 positive"），写成 `WHERE recommendation = 'positive'` 直接 join 只会得到"**至少一条** positive"，Paper 2 和 Paper 4（各有 1 条 negative）会混进来——这是最常见错误；② 正确套路有两种：`NOT EXISTS (negative)`（推荐，L9 p15 的原型）+ 用 `EXISTS` 做"至少有一条评审"的兜底；或者 `GROUP BY paperID HAVING SUM(negative) = 0`（L9 p30 的套路）；③ `COUNT(negative) = 0` 与"没有 negative"等价，但若用 `COUNT(*) = COUNT(positive)` 要注意 NULL；④ Paper 4 有两 positive 一 negative，仍然**不能**录用——"多数通过"不是会议规则。

**常见错误答案**

| 考生若写成 | 能拿几分 |
| --- | --- |
| `SELECT DISTINCT paperID FROM Review WHERE recommendation = 'positive'`（至少一条 positive） | **1 / 4** |
| `GROUP BY paperID HAVING COUNT(positive) > COUNT(negative)`（多数制） | **1 / 4** |
| `NOT IN (SELECT paperID FROM Review WHERE recommendation = 'negative')`（无 NULL 时**正确**） | **4 / 4** |
| 写对了 `NOT EXISTS` 但漏 `EXISTS` 兜底（无评审论文被误收） | **3 / 4** |
| 用 `recommendation <> 'positive'` 的否定写反（`NOT EXISTS` 里写 positive） | **1 / 4** |
| 正确输出 1、3、5 | **4 / 4** |

**验证（SQLite 3.53.1，**示例数据**——3/4 篇论文各 3 条评审，故意含 2 篇带 negative）**：

```sql
-- 中间：每篇论文的评审意见
SELECT * FROM Review ORDER BY paperID, reviewerID;
```

→ `[(1, 1, 3, 'positive'), (2, 1, 5, 'positive'), (3, 1, 6, 'positive'), (4, 2, 1, 'positive'), (5, 2, 4, 'negative'), (6, 2, 7, 'positive'), (7, 3, 2, 'positive'), (8, 3, 5, 'positive'), (9, 3, 7, 'positive'), (10, 4, 2, 'negative'), (11, 4, 3, 'positive'), (12, 4, 6, 'positive'), (13, 5, 1, 'positive'), (14, 5, 4, 'positive'), (15, 5, 6, 'positive')]`

```sql
-- 主答案（NOT EXISTS + EXISTS）
SELECT p.paperID FROM Paper p
WHERE EXISTS (SELECT 1 FROM Review r WHERE r.paperID = p.paperID)
  AND NOT EXISTS (SELECT 1 FROM Review r
                  WHERE r.paperID = p.paperID AND r.recommendation = 'negative')
ORDER BY p.paperID;
```

→ `[(1,), (3,), (5,)]`

```sql
-- 备选答案（GROUP BY / HAVING），结果相同
SELECT r.paperID FROM Review r
GROUP BY r.paperID
HAVING SUM(CASE WHEN r.recommendation = 'negative' THEN 1 ELSE 0 END) = 0
ORDER BY r.paperID;
```

→ `[(1,), (3,), (5,)]`

```sql
-- 交叉验算：逐篇统计 positive / negative 条数
SELECT p.paperID, r.recommendation, COUNT(*) AS n
FROM Paper p JOIN Review r ON r.paperID = p.paperID
GROUP BY p.paperID, r.recommendation
ORDER BY p.paperID, r.recommendation;
```

→ `[(1, 'positive', 3), (2, 'negative', 1), (2, 'positive', 2), (3, 'positive', 3), (4, 'negative', 1), (4, 'positive', 2), (5, 'positive', 3)]`

（Paper 2、4 各有 1 条 negative ⇒ 不录用；1、3、5 全 positive ⇒ 录用。）

**来源**：L9 **p15（NOT EXISTS 例）**、p11（`EXISTS`/`NOT EXISTS`/`IN`/`NOT IN` 一览）、p14（`EXISTS`）、**p30–p31（HAVING 过滤分组）**、p8（子查询）；L10 p20（NATURAL JOIN，本可替代显式 join）。
﻿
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
