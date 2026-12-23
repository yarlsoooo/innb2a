# COMP1048 DBI · Definition（定义速查）

> **终稿 v1.0** · 覆盖 L2–L10 九讲 · 复习顺序：**definition → [[point]] → [[exam]]**。
> 本文件只背"是什么"；"怎么用"看 point.md；"真题怎么答"看 exam.md。三条之间用 wikilink 互指。

**讲义源**：`C:\Users\SLR\Desktop\slr\innb\2a\Database1048\lecture\LSDBI_002–010`（九讲）。
**未收录**（已确认口径）：`LSDBI_001.Module_Overview`（只在 [[point#附录 A · 课件缺口汇总|缺口表]] 提一句）、`codd_lecture 3.pdf`（Codd 1970 论文，非考点）、四讲 Interfaces/Web 讲义（**不存在**，见缺口表）、Lab/Quiz 材料。

**页码约定**：一律指**幻灯片页脚印的页码**，不是 PDF 物理页（例：L3 的 PDF 物理页 = 页脚页 + 3）。

**收录口径**

| 标记 | 含义 | 考试怎么用 |
| --- | --- | --- |
| **【定义】** | 课件里显式印成 `Definition (...)` 框的原文 | 按框内原句背，卷面直接照写 |
| **【术语】** | 课件正文加粗/重点讲的术语，课件没给独立 Definition 框 | 背英文短语 + 中文，答题用英文措辞 |
| **【补充】** | 课件出现过但从未定义的**数据库类**术语（Web 类术语不收，只在 [[exam]] 附录 Q1 里就地解释） | 集中放各讲末尾附录，不混进课件原义 |

**课件瑕疵处理**：`Definition (...)` 框逐字照录；课件的拼写/语法瑕疵保留原样并用 <sub>［sic：课件原文如此］</sub> 标注（如 L3 p22 的 "matche"），背的时候写正确英文。

---

## 记号对照表

> 卷面上三种记号体系混用：**关系代数**（L4）、**SQL**（L7–L10）、**ERD**（L5–L6）。看到什么＝什么意思，考前扫一遍。

### 关系代数（L4）

| 记号 | 含义 | 出现 | 易错点 |
| --- | --- | --- | --- |
| $\sigma_\alpha(R)$ | 选择（selection）：按条件 $\alpha$ 过滤行 | L4 p8 | 下标是**条件**；$\alpha$ 由 `and / or / not` 连接属性比较 |
| $\pi_X(R)$ | 投影（projection）：只保留属性集 $X$ | L4 p12 | 下标是**属性集**，不是条件；结果自动去重（关系是集合） |
| $\rho_R(A_1,\dots,A_n)(E)$ | 重命名（rename）三种形式 | L4 p25 | 只在 union-compatible 或自连接消歧时才需要 |
| $R \bowtie S$ | 自然连接（natural join）：同名属性全部取等值 | L4 p21 | 讲义印作 bowtie `▷◁`；无同名属性时退化为笛卡尔积 |
| $R \bowtie_\theta S$ | θ 连接：$=\sigma_\theta(R\times S)$ | L4 p24 | 必须显式写条件 |
| $R \times S$ | 笛卡尔积 | L4 p19 | 属性数相加、元组数相乘 |
| $A\cup B,\ A\cap B,\ A-B$ | 并 / 交 / 差 | L4 p15、p18、p17 | 三者都要求 **union-compatible**（属性数相同、对应属性域相同，L4 p16） |
| $R \subseteq D_1\times\cdots\times D_n$ | 关系的数学定义 | L4 p7 | 关系是**集合**，故无重复元组、行序无意义 |
| $\{v_1,\dots,v_n\}$ / $\{(v_1,\dots,v_n)\}$ | 元组集合的写法 | L3 p6 | 具名写法 $(A_1\!:\!v_1,\dots)$ 与不具名写法等价 |

### SQL（L7–L10）

| 记号 / 关键字 | 含义 | 讲 | 易错点 |
| --- | --- | --- | --- |
| `CREATE TABLE` / `DROP TABLE` / `ALTER TABLE` | DDL：建表 / 删表 / 改表 | L7 | DDL 自动提交，不能再 ROLLBACK |
| `PRIMARY KEY` / `UNIQUE` / `NOT NULL` / `CHECK` / `DEFAULT` | 列级或表级约束 | L7 | 主键隐含 NOT NULL；复合主键写 `PRIMARY KEY (a, b)` |
| `FOREIGN KEY (f) REFERENCES T(c)` | 外键 + 参照完整性 | L7 | SQLite **默认不检查**，要 `PRAGMA foreign_keys = ON;` |
| `ON DELETE / ON UPDATE RESTRICT · CASCADE · SET NULL` | 参照完整性的三种违约处理 | L3 p25、L7 | 三个词要能各配一个数据变化例子 |
| `INSERT INTO T VALUES (…)` / `INSERT INTO T (cols) VALUES (…)` | 插入 | L8 | 不写列名时值的顺序必须与表结构一致 |
| `SELECT … FROM … WHERE …` | 查询 | L8 | WHERE **不能**引用 SELECT 里定义的列别名 |
| `DISTINCT`、`ORDER BY … ASC|DESC` | 去重、排序 | L8 | ORDER BY 可以引用别名；默认 ASC |
| `LIKE '…%…'`、`%`、`_` | 模式匹配（`%` 任意长，`_` 单字符） | L8 | 区分大小写与否取决于 DBMS（SQLite 默认不区分 ASCII 大小写） |
| `IS NULL` / `IS NOT NULL` | 空值判断 | L8 | 不能用 `= NULL`；`NOT IN` 遇 NULL 会静默返回空集 |
| `AS` | 列别名 / 表别名 | L9 | 表别名用于自连接消歧 |
| `COUNT(*)`、`COUNT(col)`、`SUM/AVG/MIN/MAX` | 聚合函数 | L9 | 聚合忽略 NULL；`COUNT(*)` 不忽略 |
| `GROUP BY` / `HAVING` | 分组 / 组过滤 | L9 | 执行顺序：WHERE → GROUP BY → HAVING → SELECT → ORDER BY |
| 标量子查询 / `IN (子查询)` / `EXISTS` | 子查询 | L9 | 子查询返回多行时不能用 `=` |
| `INNER` / `NATURAL` / `LEFT` / `RIGHT` / `FULL` / `CROSS` `JOIN … ON/USING` | 连接类型 | L10 | NATURAL JOIN 按**同名属性**连接；`ON` 与 `USING` 二选一 |
| `UPDATE … SET … WHERE …` / `DELETE FROM … WHERE …` | 更新 / 删除 | L10 | 忘写 WHERE = 全表改动（考试最常见的扣分点） |
| `BEGIN` / `COMMIT` / `ROLLBACK` | 事务控制 | L10 | 事务四性质见 ACID |
| `?` 占位符 + `cursor.execute(sql, params)` | 参数化查询 | L10 | 防 SQL 注入的唯一正解；不要用字符串拼接 |

### ERD（L5–L6，陈氏记号）

| 图形 | 含义 | 出现 | 易错点 |
| --- | --- | --- | --- |
| 矩形 | 实体（entity），名字写在框内 | L5 | 实体是"一类对象"，不是一条记录 |
| 椭圆（oval） | 属性（attribute），连线接到实体 | L5 p14 | 主键属性要加下划线/标注 |
| 菱形（diamond box） | 联系（relationship），名字写在菱形内 | L5 p19 | 联系的**两端**标基数比 |
| 连线两端 `1` / `M` | 基数比 1:1、1:M、M:M | L5 p18–p19 | M:M 必须在图里拆成两个 1:M + 中间实体（L6） |
| 双线 / 单线（如课件用到） | 强制参与 / 可选参与 | L5 | 题目要求 "all assumptions" 时把参与约束写清楚 |

---

## 目录

- [[#L2 Introduction to Databases and Networking|L2 · 数据库与网络基础]]（DBMS、ANSI/SPARC、TCP/IP、DNS、URL、HTTP）
- [[#L3 Relational Model · 关系模型|L3 · 关系模型]]（关系/模式/键/参照完整性）
- [[#L4 Relational Algebra · 关系代数|L4 · 关系代数]]（σ、π、×、⋈、ρ、∪/∩/−）
- [[#L5 Entity Relationship Modelling · ER 建模|L5 · ER 建模]]（实体、属性、联系、基数）
- [[#L6 Draw ER Diagram · 画 ER 图|L6 · 画 ER 图]]（M:M 拆解、ERD→模式）
- [[#L7 SQL 1: Create and Drop · 建表与删表|L7 · SQL 1 建表]]
- [[#L8 SQL 2: Insert and Select · 插入与查询|L8 · SQL 2 插入与查询]]
- [[#L9 SQL 3: Alias, Subqueries, Aggregate Functions, Grouping · 别名/子查询/聚合/分组|L9 · SQL 3 别名/子查询/聚合/分组]]
- [[#L10 SQL 4: Join, Update, Delete, Transactions · 连接/更新/删除/事务|L10 · SQL 4 连接/更新/删除/事务]]

---

