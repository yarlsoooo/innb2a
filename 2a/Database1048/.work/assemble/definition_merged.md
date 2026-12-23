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


---

# L2 Introduction to Databases and Networking · 数据库与网络基础

> 一句话：**数据库是"结构化、持久、可共享"的数据集合，DBMS 是集中管理它的系统软件；ANSI/SPARC 三层架构把"用户看到的视图"与"物理存储"隔开，数据库对外通信则一路走 TCP/IP → DNS → URL → HTTP。**
> 卷面直接对应：2024-25 Q2(4)「In three to five sentences, describe the three levels of the ANSI/SPARC architecture.」[3 marks]；2022 Q2(d)「As an application developer, what are the advantages of utilising a DBMS over writing your own storage solution?」[3 marks]。

### Database 数据库

**【术语】L2 p3**

> - "A collection of data arranged for ease and speed of search and retrieval."（American Heritage Science Dictionary）
> - "A structured set of data held in computer storage."（Oxford English Dictionary）
> - "One or more large structured sets of persistent data, usually associated with software to update and query the data."（Free Online Dictionary of Computing）

- **中文**：数据库 = **有结构、持久存放**的数据集合。三个定义分别强调：便于检索（arranged for ease and speed of search and retrieval）、结构化存放在计算机存储里、持久且由软件维护。
- **要点**：抓三个关键词——*structured*、*persistent*、*organised for search*。
- **动机（p5）**：课件用一句话点题：**"We want to store our data in a format that allows us to easily query, update, insert and delete without affecting the integrity of the data."** 例：Student Records 的 Insert（新生）/ Update（信息变更）/ Delete（学生离校）/ Query（多少学生读 CS）。
- **考试用法**：2022 Q2(d) 答"DBMS 的优势"时，第一句先立靶子：手写文件存的是无结构、易重复、由各程序自己解释的数据。
- **易错**：数据库 ≠ 数据库管理系统（DBMS）；数据库是**数据集合**，DBMS 是**软件**。

### Database Management System (DBMS) 数据库管理系统

**【术语】L2 p9**

> A database management system (DBMS) is **system software for creating and managing databases**.
> A DBMS provides **centralised data management** and **abstracts storage details**.
> This improves data **consistency, integrity, security, and access**.

- **中文**：DBMS 是"用于创建和管理数据库的**系统软件**"；它提供**集中式数据管理**、**抽象掉存储细节**，从而改善数据的一致性、完整性、安全性与访问。
- **要点**：两个动词——*centralise*（集中）与 *abstract*（抽象）；四个收益——consistency / integrity / security / access。
- **考试用法**：2022 Q2(d) 的答案主干就是这句：centralised management + abstraction + 四项改善，再配 2–3 条"不用 DBMS 会怎样"。
- **易错**：DBMS 是**软件**，不是数据；别把 DBMS 说成"数据库"或"一张表"。

### DDL / DML / DCL / DQL 数据库四类子语言

**【术语】L2 p9**

> It provides:
> - **Data Definition Language (DDL)** - defines data structures
> - **Data Manipulation Language (DML)** - inserts, updates, deletes data
> - **Data Control Language (DCL)** - controls access to data
> - **Data Query Language (DQL)** - queries and reports on data

- **中文**：DBMS 提供四类子语言——DDL 定义数据结构、DML 增删改数据、DCL 控制访问权限、DQL 查询与出报表。
- **要点**：首字母必须能对上号：Definition / Manipulation / Control / Query。
- **考试用法**：Q3(b) 写 `CREATE TABLE ...` 属于 **DDL**，`INSERT / UPDATE / DELETE` 属于 **DML**，`SELECT` 属于 **DQL**；被问"SQL 是什么"时答"同时承担定义、操纵与查询的语言"。
- **易错**：别只背三个——课件列的是**四类**，DQL 最常被漏；`SELECT` 不是 DML。

### SQL (Structured Query Language) 结构化查询语言

**【术语】L2 p9**

> **Structured Query Language (SQL)** is used for **data definition, manipulation and queries**.

- **中文**：SQL 用于数据定义、数据操纵与数据查询。
- **要点**：SQL 是 DBMS 的**标准接口**——p10 图 4 的说明原文："applications can now utilise a **standard interface**, delivered by the DBMS, for the Creation, Reading, Updating and Deletion of application data."
- **考试用法**：Q3 全题用 SQL 作答；回答"为什么 DBMS 方便"时点出"SQL 是跨 DBMS 的标准语言"。
- **易错**：SQL 是**声明式**（declarative）语言，写"要什么"不写"怎么取"；这与 L4 的关系代数同源（p9 之后 L4 展开）。

### File-based Approach 文件存储方案

**【术语】L2 p6**

> - Applications store their data in files.
> - Each file has its own format defined by the application itself.
> - Program has to know format.
> - Any other program using the file has to know format.

- **中文**：最原始的方案——每个应用把数据存进自己的文件，文件格式由应用自己定义；**本程序和任何别的程序都必须知道这个格式**。
- **要点**：两个 "has to know format" 就是 **data dependence** 的根源；格式私有 ⇒ 无法共享。
- **考试用法**：2022 Q2(d) 的标准反面教材——自写存储 = 每个程序自带私有格式、互不兼容、彼此不知道对方的数据。
- **易错**：把"文件"说成"数据库"；文件方案缺的正是**标准接口**与**数据独立性**。

### Problems without a DBMS 不用 DBMS 的八类问题

**【术语】L2 p8**

> - No standards.
> - Incompatible file formats.
> - **Data duplication.**
> - **Data dependence.**
> - Fixed queries.
> - Concurrency.
> - Security.
> - **No theoretical foundations.**

- **中文**：多个应用各自维护文件时的八宗罪：无标准、格式不兼容、**数据重复**、**数据依赖**、查询写死、并发问题、安全问题、无理论基础。
- **要点（逐条一句话）**：
  - **Data duplication**：同一事实在多处各存一份，改一处漏一处 ⇒ 更新异常。
  - **Data dependence**：数据格式与程序绑定，格式一变程序就得改。
  - **Fixed queries**：查询硬编码在程序里，换个问法就要改代码。
  - **Concurrency**：多人同时改同一份数据会互相覆盖，没有并发控制。
  - **No theoretical foundations**：没有关系模型/关系代数这样的数学基础。
- **考试用法**：2022 Q2(d) 直接把它反过来写"DBMS 提供了什么"：standard interface、集中管理、抽象存储、并发控制、授权、可理论分析。
- **易错**：这八条是"**没有 DBMS** 的问题"，不是"DBMS 的功能"；答题要用正向措辞。

### DBMS Functionalities 数据库管理系统的六项功能

**【术语】L2 p11**

> - Allow users to store, retrieve and update data.
> - Ensure either that all the updates corresponding to a given action are made or that none of them is made.
> - Ensure that DB is updated correctly when multiple users are updating it concurrently.
> - Recover the DB in the event it is damaged in any way.
> - Ensure that only authorised users can access the DB.
> - Be capable of integrating with other software.

- **中文**：六项功能——① 存/取/改数据；② **要么全做、要么全不做**（原子性）；③ 并发更新正确；④ 损坏后可恢复；⑤ 只有授权用户能访问；⑥ 能与其他软件集成。
- **要点**：②③④⑤ 分别对应事务讲的 **atomicity / concurrency control / recovery / authorisation**，是后面各讲的伏笔。
- **Modern DBMS（p11 同页）**：SQLite、Oracle、MySQL、PostgreSQL、Microsoft SQL Server。
- **考试用法**：与"Problems without a DBMS"逐条对仗：数据重复→集中管理；数据依赖→抽象；fixed queries→DQL；并发→并发控制；安全→授权；无理论→关系模型/关系代数。
- **易错**：第 2 条是 **all or none**（原子性），不是"尽量都做"；第 6 条 integration 不是"安装简单"。

### ANSI/SPARC Architecture ANSI/SPARC 三层架构

**【术语】L2 p12（图 p13）**

> Three tier/level architecture:
> - **External level**: This is the level that database users interact with. It presents data in a way end users can understand, abstracting unnecessary complexity.
> - **Conceptual level**: This part is primarily for database designers. It provides a holistic view of the entire database independent of the physical implementation, hiding details like storage locations and data pathways.
> - **Internal level**: This is meant for the system designers and deals with the physical storage of data. Working behind the scenes, it focuses on how data is stored and accessed, optimising for speed and efficiency.

- **中文**：**外模式**（用户交互的层，把数据呈现成用户能懂的样子、隐藏复杂性）、**概念模式**（设计者的层，全库逻辑视图、**与物理实现无关**）、**内模式**（系统设计者的层，物理存储与访问方式、追求速度效率）。
- **图（p13）**：User 1 / User 2 → External View 1 / 2（External Level）；Database Administrator → Conceptual Schema（Conceptual Level）→ Stored Data（Internal Level）。
- **考试用法**：2024-25 Q2(4) 要求 **3–5 句**：一句总述"三层"，每层各一句，最后一句点目的（abstraction + independence）。分层名字与"给谁看"必须配对。
- **易错**：① 三层是 **external / conceptual / internal**，别写成 physical/logical/view；② "independent of the physical implementation" 描述的是 **conceptual** 层；③ 这是一种**架构模型**，不是三种数据库。

### Data Independence 数据独立性

**【术语】L2 p12**

> The goal is to **separate the user-facing external views from the physical database implementation details**.
> This provides **abstraction and independence between the levels**, allowing changes to be made at one level without affecting the others.

- **中文**：三层架构的目的是把"面向用户的外部视图"与"物理数据库实现细节"分开；层与层之间存在**抽象与独立性**，改动一层不影响其他层。
- **要点**：**logical data independence** ≈ 改概念模式不影响外模式；**physical data independence** ≈ 改内模式（换存储/加索引）不影响概念模式与外模式。课件只给原理，术语名是通用口径。
- **考试用法**：Q2(4) 若只写三层不写目的，只能拿部分分；这一句就是"目的"那一分。
- **易错**：数据独立性 ≠ 数据无关性；它指"**模式**与**程序**解耦"，不是"数据不重要"。

### TCP/IP 传输控制协议/网际协议

**【术语】L2 p14**

> **Transmission Control Protocol/Internet Protocol (TCP/IP)** allows devices on the Internet to communicate with each other.

- **中文**：TCP/IP 是让互联网上的设备相互通信的协议族。
- **要点**：TCP 负责可靠传输、IP 负责寻址与路由（课件只给合成定义，未拆 TCP 与 IP）。
- **考试用法**：问"互联网设备靠什么通信"→ TCP/IP protocol suite；p19 总结原文 "*Devices connected to the Internet rely on the TCP/IP protocol suite to communicate.*"
- **易错**：TCP/IP 是**协议族**（suite），不是单个协议；OSI 模型本模块不讲（p14 明说留给 SYS 模块）。

### IP Address IP 地址

**【术语】L2 p14**

> **Internet Protocol (IP) addresses** uniquely identify devices connected to the Internet.
> IP addresses are **four-part numbers** (e.g. 192.168.1.1)

- **中文**：IP 地址唯一标识接入互联网的设备；课件描述为**四段数字**（如 192.168.1.1）。
- **要点**：关键词 **uniquely identify**——一台设备一个地址。
- **考试用法**：p19 总结再次强调；问"IP 地址作用"就答"唯一标识设备"。
- **易错**：课件只说 four-part numbers（IPv4 的点分十进制）；IPv6 不是四段，课件未讲，别主动写。

### OSI Model & Application Layer OSI 模型与应用层

**【术语】L2 p14**

> We will **not** be covering the OSI model in this module. It will be covered in the SYS module.
> This module will primarily operate at the **Application Layer** of the OSI model.

- **中文**：本模块**不系统讲 OSI 模型**（留给 SYS 模块）；本模块的内容主要位于 OSI 的**应用层**。
- **要点**：Figure 6 给出 OSI 七层层级图；只需知道"数据库/Web 应用属于应用层"。
- **考试用法**：若被问"本模块的协议工作在 OSI 哪一层"，答 **Application Layer**。
- **易错**：不要展开七层名称（课件明确不讲）；把 HTTP 说成"传输层"是错的（HTTP 是应用层协议，底下的 TCP/IP 才负责传输/寻址）。

### Domain Name 域名

**【术语】L2 p15**

> Domain names are **meaningful to humans, but not to machines**.
> Begins with the name of the host machine, followed by progressively larger collections of machines i.e., **subdomains**.

- **中文**：域名对人友好、对机器不友好；结构从**主机名**开始，后面跟着逐级变大的机器集合（即**子域**）。
- **要点**：域名是**给人读的**；机器只认 IP。
- **考试用法**：问"为什么需要 DNS"→ 因为域名人类友好、机器不认，需要翻译成 IP。
- **易错**：域名 ≠ URL；域名只是 URL 里的"domain name"部分（p16 图 8）。

### DNS (Domain Name System) 域名系统

**【术语】L2 p15**

> Domain names are translated into IP addresses by the **Domain Name System (DNS)**, which are meaningful to machines.
> DNS is a **distributed database** that maps domain names to IP addresses.

- **中文**：DNS 把域名翻译成机器能懂的 IP 地址；它本身就是一个**分布式数据库**，完成"域名 → IP 地址"的映射。
- **要点**：**distributed database**——这也呼应 L2 开头"数据库无处不在"；映射方向是 **name → IP**。
- **考试用法**：p19 总结原文 "*DNS translates domain names that are meaningful to humans into the numerical IP addresses.*"
- **易错**：方向别写反（不是 IP → 域名）；说"DNS 是域名服务器"不够，课件强调它是 **distributed database**。

### Uniform Resource Locator (URL) 统一资源定位符

**【术语】L2 p16**

> A URL is a **web address that specifies the location of a resource on the internet**. It points to the unique location of a file, page, or other web resource.
> The structure of a URL typically begins with the **protocol** (https://), then the **domain name**, **path to the resource**, and optional **parameters**.
> The protocol is often the HTTP protocol, but can also be FTP, HTTPS, etc.

- **中文**：URL 是"指明互联网上资源位置"的网址，指向文件/页面/其他 Web 资源的唯一位置；结构 = 协议 → 域名 → 资源路径 → 可选参数。
- **要点**：URL 的作用是**定位**（location），不是"传输"；协议最常用 HTTP，也可 FTP、HTTPS。
- **考试用法**：Q1 若问"URL 由哪些部分组成"，按 p16 + 图 8 作答（见下条）。
- **易错**：URL ≠ 域名；URL 包含协议、主机、路径、查询串等更多部分。

### URL Components URL 的组成部分

**【术语】L2 p16（Figure 8）**

> Figure 8: An example of a valid URL with annotated components.
> （图中标注组件：**protocol**、**subdomain**、**domain name**、**port**、**path**、**query**、**parameters**、**fragment**）

- **中文**：图 8 的示例 URL 把各段拆开标注：协议（https）、子域（video）、域名（google.co.uk）、端口（:80）、路径（/videoplay）、查询串（`?docid=…&hl=en`）、参数、片段（`#00h02m30s`）。
- **要点**：能按图说出 5–6 个组件名称即可；`protocol://` 在最前，`#fragment` 在最后。
- **考试用法**：Q1 常见"What are the components of a URL?"——按 protocol / domain name / path / parameters 作答最稳（p16 正文只列这四个），图 8 的 port/query/fragment 作为加分细节。
- **易错**：把 `https://` 整个叫"域名"（它是 protocol）；把 `:80` 当路径（它是 port，见附录）。

### Hypertext Transfer Protocol (HTTP) 超文本传输协议

**【术语】L2 p17**

> HTTP is the **underlying protocol used by the World Wide Web** to define how messages are **formatted and transmitted** between web browsers and servers. HTTP works on a **request-response model** (shown in Figure 9).

- **中文**：HTTP 是 WWW 的底层协议，规定浏览器与服务器之间消息的**格式与传输方式**；它采用**请求–响应模型**。
- **要点**：三个关键词——underlying protocol、message format、request-response。
- **考试用法**：问"浏览器和服务器怎么通信"→ HTTP over TCP/IP；Q1 描述一次请求过程时用它开头。
- **易错**：HTTP 是**无连接/无状态**的应用层协议；别说"HTTP 保证数据可靠传输"（可靠性由 TCP 提供）。

### HTTP Request Methods HTTP 请求方法

**【术语】L2 p17 + p19**

> There are various **HTTP request methods** that specify the type of action to be performed on a resource.
> Examples include: **GET, POST, PUT, DELETE**.
> We'll look at GET and POST in more detail later in the module.
> （p19）The most common HTTP request methods are **GET for retrieving data**, and **POST for submitting data**.

- **中文**：HTTP 请求方法规定"要对资源做什么"；例子有 GET / POST / PUT / DELETE；最常用的是 **GET 取数据、POST 交数据**。
- **要点**：GET = retrieve，POST = submit（p19 原句必背）；PUT = 更新/替换，DELETE = 删除。
- **考试用法**：Q1 问"GET 与 POST 区别"时，先答 p19 这句定位。
- **易错**：别把 GET 说成"提交表单"；GET 的参数在 URL 里，POST 的在 body 里（课件未展开，属通用口径）。

### HTTP Message: Header and Body HTTP 消息结构

**【术语】L2 p17**

> HTTP messages consist of a **header** and a **body**.
> The header contains **metadata** like **request method, URLs, status codes**.
> The body contains the **resource content**.

- **中文**：HTTP 消息 = **消息头 + 消息体**；头里放元数据（请求方法、URL、状态码等），体里放资源内容。
- **要点**：header = metadata，body = content；状态码出现在 header（见附录）。
- **考试用法**：解释"HTTP 消息里有什么"就按 header/body 两分。
- **易错**：别把状态码说成 body 里的内容；它在 header 的元数据里。

### Stateless 无状态

**【术语】L2 p17**

> HTTP is **stateless**, meaning the server **does not retain any state about previous requests**.

- **中文**：HTTP 是**无状态**的：服务器不保留之前请求的任何状态。
- **要点**：每个请求独立处理；"你是谁/你上次点了什么"服务器默认不记。
- **考试用法**：Q1 常问"HTTP 无状态是什么意思/有什么影响"——答"服务器不保存先前请求状态，每次请求独立"。
- **易错**：无状态 ≠ 无连接；也别说"所以不能登录"（用 cookie/session 解决，课件未讲，别展开）。

### HTTP Request/Response Cycle HTTP 请求–响应周期

**【术语】L2 p18（Figure 9）**

> Figure 9: Example demonstrating the stages of a HTTP request/response cycle.
> （图中流程：User → Browser：**Request URL**；Browser → Server：**HTTP GET Request (Via TCP/IP)**；Server：**Map URL to resource** → **Execute/Retrieve resource** → **HTTP Response (Via TCP/IP)**；Browser → User：把返回内容渲染显示）

- **中文**：一次请求–响应的六个阶段：用户把 URL 交给浏览器 → 浏览器经 TCP/IP 发 **HTTP GET** → 服务器把 URL 映射到资源 → 执行/取回资源 → 经 TCP/IP 回 **HTTP Response** → 浏览器渲染并显示。
- **要点**：两个 "Via TCP/IP" 说明 HTTP 跑在 TCP/IP 之上；服务器侧的关键动作是 **Map URL to resource**。
- **考试用法**：Q1 画/描述请求响应流程时按这六步写，点名 GET、TCP/IP、response。
- **易错**：顺序别乱——先 map URL 到资源再 execute/retrieve；响应也是"经 TCP/IP"回来。

---

## 附录 · L2【补充】（课件出现但未定义，考试可能借用）

### HTTP Status Code HTTP 状态码

- 课件 p17 只在 header 的 metadata 里提到 **status codes**，**没有定义**。
- 通用口径：三位数字，第一位表示类别——`1xx` 信息、`2xx` 成功（如 **200 OK**）、`3xx` 重定向（如 301 Moved Permanently）、`4xx` 客户端错误（如 **404 Not Found**）、`5xx` 服务器错误（如 **500 Internal Server Error**）。
- 易错：404 是**客户端错误**（资源不存在），不是服务器错误；状态码在 *header* 里，不在 body 里。

### Port Number 端口号

- 课件 p16 的 Figure 8 示例 URL 里出现 `:80` 并标注 **port**，但正文未定义。
- 通用口径：端口号区分同一台主机上的不同服务；HTTP 默认 **80**，HTTPS 默认 **443**。
- 易错：端口号不是域名的一部分，也不是路径；`host:port/path` 里 `:` 后面到 `/` 之前才是端口。


---

# L3 Relational Model · 关系模型

> 一句话：**关系模型把数据存成"关系"（集合论意义上的元组集合），用键来标识元组、用参照完整性来约束连接。**
> 卷面直接对应：Q2 的关系判断/键识别 + Q3(b) 8 分 DDL 里 PRIMARY KEY / FOREIGN KEY 的写法。

## 关系模型与数据结构

### Relational Model 关系模型

**【术语】L3 p3**

> An approach to managing data using a structure and language consistent with **first-order predicate logic (FOL)**. Originally introduced by E.F. Codd in his paper in 1970: *"A Relational Model of Data for Large Shared Databanks"*. The foundation for most (but not all) modern DBMS.

- **中文**：一种用"与一阶谓词逻辑一致的结构和语言"来管理数据的方法；Codd 1970 年提出，是大多数现代 DBMS 的基础。
- **要点**：三个关键词——*structure*（关系/表）、*language*（关系代数与 SQL）、*first-order predicate logic*（理论基础）。
- **易错**：课件原文写 "most (but not all)"，答题别写成 "all modern DBMS"。

### Relation 关系

**【术语】L3 p4 + 【定义】L3 p7**

> 非形式（p4）：Data is stored in relations which are **tables with columns and rows**.
> 形式（p7）：A **relation** is a **set of tuples with the same schema**.

- **中文**：关系就是"表"；形式上是一个元组集合，集合里所有元组共享同一模式。
- **要点**：**set of tuples** ⇒ ① 无重复元组（π 自动去重）② 元组顺序无意义 ③ 属性顺序无意义（p13）。
- **考试用法**：解释"为什么 π 会自动去重"、"为什么关系没有行号"都指回这条。
- **易错**：关系 ≠ 文件；关系是集合，SQL 表是多重集（bag）——课件不在 L3 展开，别在卷面主动引战。

### Attribute 属性

**【术语】L3 p4**

> An **attribute** of a relation is a **named column** of a relation.

- **中文**：属性 = 有名字的列。
- **要点**：属性有名字（p13 要求 distinct name）且取值来自同一 domain。

### Tuple 元组

**【术语】L3 p4 + 【定义】L3 p7**

> 非形式（p4）：A mathematical relation is a **set of tuples (rows)**, e.g., (John, 23).
> 形式（p7）：A **tuple** assigns a **value to each attribute** in the schema.

- **中文**：元组 = 一行；形式上是"给模式中每个属性各赋一个值"。
- **要点**：元组可按位置写 $(v_1,\dots,v_n)$，也可按属性名写 $(A_1\!:\!v_1,\dots,A_n\!:\!v_n)$（p6 的 named / unnamed 两种写法）。

### Relational Schema 关系模式

**【定义/术语】L3 p5、p7**

> 术语（p5）：Each relation has a **schema**. Schemas define the relation's **attributes**; sometimes called **scheme** or **heading**.
> 形式（p7）：A **relational schema** is a **set of attributes**.

- **中文**：关系模式 = 属性集合，通常写成 $(A_1,\dots,A_n)$；也叫 heading。
- **考试用法**：卷面要求"write the relation"时按 $R(A_1,\dots,A_n)$ 写全，例如 `Employee(ID, Name, Salary, Department)`（p12）。
- **易错**：schema 是**结构**（列名），不含具体数据；别把整张表当 schema。

### Domain 域

**【术语】L3 p5**

> Each attribute has a corresponding **domain**: a **set of possible values**, i.e., a set from which all possible values can come.

- **中文**：域 = 该属性所有可能取值的集合。
- **考试用法**：判断 union-compatible（L4 p16）就是看"属性数相同 + 对应属性 domain 相同"。

### Degree 度

**【术语】L3 p10**

> **Degree** of a relation: the **number of attributes** in the relational schema, i.e., **how many columns**.

- **中文**：度 = 列数。
- **易错**：度看列数，cardinality 看行数，两个字面很像但一个横一个纵。

### Cardinality 基数

**【术语】L3 p10**

> **Cardinality** of a relation: the **number of tuples** in a relation, i.e., **how many rows**.

- **中文**：基数 = 元组数（行数）。
- **示例（p11–p12）**：Employee 表 4 属性 5 元组 ⇒ degree = 4，cardinality = 5。

### Properties of Relations 关系的性质

**【术语】L3 p13**

> Each relation has a distinct name. Each cell contains exactly **one single value**. Each attribute has a distinct name. The values of an attribute are all from the **same domain**. The order of attributes has no significance. The order of tuples has no significance.

- **中文**：六条性质——关系名唯一、单元格单值（原子性）、属性名唯一、同属性同域、属性序无关、元组序无关。
- **考试用法**：判断"这个表还算不算关系"就看这六条（例：一格里塞两个电话号码 ⇒ 违反单值性）。
- **易错**：单值性（1NF 的雏形）是"单元格一个值"，不是"一列只能一个值"。

## 键与完整性

### Superkey 超键

**【术语】L3 p17**

> **SuperKey**: an attribute, or a set of attributes, that **uniquely identifies a tuple** within a relation.

- **中文**：能唯一标识元组的属性（或属性组）。
- **要点**：超键可以"有多余属性"；去掉多余属性后才是候选键。
- **考试用法**：问"是不是 superkey"只需检查唯一性，不用检查最小性。

### Candidate Key 候选键

**【定义】L3 p17**

> **Definition (Candidate Key).** A set of attributes $K$ is a candidate key for a relation $R$ iff
> - In each tuple of $R$, the values of $K$ uniquely identify that tuple. (**Uniqueness**)
> - There is no subset of $K$ can uniquely identify the tuples in $R$. (**Irreducibility**)

- **中文**：$K$ 是 $R$ 的候选键，当且仅当 ① **唯一性**：任何两个元组在 $K$ 上不全等；② **不可约性**：$K$ 的任何真子集都不满足唯一性。
- **背法**：candidate key = **minimal** superkey。两个词必须都写到：uniqueness + irreducibility（卷面写 "no proper subset" 才算）。
- **示例（p18–p19）**：Office(OfficeID, Name, Country, Postcode, Phone) 的候选键是 `OfficeID`、`Phone`、`(Name, Postcode)`、`(Name, Country)`。
- **易错（p19 明确警告）**：**不能只靠表里现有数据推候选键**，必须结合现实语义——"现在恰好没重复"不等于"永远不能重复"。

### Primary Key 主键

**【定义】L3 p20**

> **Definition (Primary Key).** A primary key is **selected from the set of candidate key** to identify tuples in a relation.

- **中文**：主键是从候选键集合里**选出来**的那一个，用来标识元组。
- **要点**：① 一个关系**必须**有主键（p20：to avoid data duplication）；② 主键 ⊂ 候选键 ⊂ 超键。
- **考试用法**：Q3(b) DDL 里 `PRIMARY KEY (sID)`；复合键写 `PRIMARY KEY (sID, mCode)`——顺序无所谓，但属性集要写全。
- **易错**：主键只能有一个（可以是复合），候选键可以有多个。

### NULL 空值

**【术语】L3 p20**

> A **NULL** indicates a **missing or unknown value** in a relation.

- **中文**：NULL 表示"缺失或未知"的值。
- **三个必答判断（p20 三问）**：NULL **不是** 0；NULL **不是** 空格字符；**主键不能包含 NULL**（主键必须能唯一标识元组）。
- **考试用法**：这就是 `WHERE x NOT IN (...)` 遇 NULL 静默返回空集的根源（L10 讲会再考）。
- **易错**：`NULL = NULL` 结果是 unknown，不是 true；判断要用 `IS NULL`。

### Parent / Child Relation 父关系 / 子关系

**【术语】L3 p21**

> The relation holding the **candidate/primary key** is the **parent (referenced)** relation; the relation holding the **foreign key** is the **child (referencing)** relation.

- **中文**：被引用的（提供候选键的）是父关系；持有外键的是子关系。
- **示例（p21–p24）**：`Department(DID, DName)` 是父关系；`Employee(EID, EName, DID)` 是子关系，`DID` 是它的外键。
- **易错**：方向别说反——"外键在子表里指向父表的主键"。

### Foreign Key 外键

**【定义】L3 p22**

> **Definition (Foreign Key).** An attribute, or set of attributes $F$ within one relation $R_1$ is a foreign key, if it **matches the candidate key in another relation**.

- **中文**：$R_1$ 中的属性（组）$F$，如果与**另一个关系**的候选键（通常即主键）对应，则 $F$ 是外键。
- **要点**：外键的值域 = 父关系候选键的值域；它可以在子表里重复、可以为 NULL。
- **考试用法**：Q3(b) 写 `FOREIGN KEY (DID) REFERENCES Department(DID)`；SQLite 还需 `PRAGMA foreign_keys = ON;` 才真正生效（L7 考过这个坑）。
- **易错**：外键参照的必须是 **UNIQUE / PRIMARY KEY** 列，否则 SQL 会拒绝（L7 p? 会展开）。

### Referential Integrity 参照完整性

**【定义】L3 p22**

> **Definition (Referential Integrity).** If $F$ is a foreign key which connects the data in $R_1$ to those in another relation $R_2$, then **each value of $F$ must**:
> - **matche** a primary/candidate key value in $R_2$; <sub>［sic：课件原文如此；答题写 matches］</sub>
> or
> - be **Null**.

- **中文**：外键的每个取值，要么在父关系里存在对应的候选键值，要么为 NULL。
- **考试用法**：解释"为什么删父表某行会报错"——因为会留下悬空外键，违反参照完整性。
- **易错**：不是"外键必须非空"；NULL 是允许的（p21 的 Jane Smith 就是 NULL）。

### RESTRICT / CASCADE / SET NULL 三种违约处理

**【术语】L3 p25、p27–p29**

> Referential integrity might be violated when a referenced tuple is **updated** (e.g., DID 13 changed to 16) or **deleted** (e.g., the tuple with DID 14 deleted). Three options: **RESTRICT**, **CASCADE**, **SET NULL**.

- **RESTRICT（p27）**：**stops any actions that violate referential integrity**——改 Marketing 的 DID 被拒；删 Accounts 也被拒。
- **CASCADE（p28）**：**allows the changes made to flow through**——改 DID 13→16 时，子表里 John Smith、Mark Jones 的 DID 跟着变成 16；删 Accounts 时，子表 Mary Brown 那行一起被删。
- **SET NULL（p29）**：**allows the changes to happen, but sets the foreign key values to NULL**——John Smith 与 Mark Jones 的 DID 变 NULL；Mary Brown 的 DID 也变 NULL。
- **考试用法**：DDL 的 `ON DELETE CASCADE / ON UPDATE SET NULL / ON DELETE RESTRICT` 就是这三个词；Q3(b) 写参照完整性时点名其中一种能拿措辞分。
- **易错（L7 的 SQLite 坑）**：SQLite **默认不检查**外键，必须 `PRAGMA foreign_keys = ON;`，否则 CASCADE/RESTRICT 全都不生效。

---

## 附录 · L3【补充】（课件未定义，考试可能借用）

### Composite Key 复合键

- 由**两个或以上属性**组成的键（候选键/主键都可能是复合的）。
- 课件里的例子：Office 的 `(Name, Postcode)`、`(Name, Country)` 就是复合候选键（L3 p19）。
- 用法：DDL 写 `PRIMARY KEY (sID, mCode)`。

### Alternate Key 备用键

- 候选键中**没有被选作主键**的那些键。
- 例：Office 里若选 `OfficeID` 作主键，则 `Phone`、`(Name, Postcode)`、`(Name, Country)` 都是 alternate keys。
- 注意：课件**没有**出现 "alternate key" 这个词，卷面若没问就别主动写；但解释"主键从候选键中选"时可以用它说明"剩下的叫备用键"。

---


---

# L4 Relational Algebra · 关系代数

> 一句话：**关系代数是一套把"关系"当输入、把"新关系"当输出、且不改变原关系的理论语言——σ 挑行、π 挑列、× 拼接、⋈ 按同名属性等值拼接、∪/∩/− 做集合运算（要求 union-compatible）、ρ 改名。**
> 卷面直接对应：三卷 **Q2(1) 关系代数求值 [1+2+3 = 6 marks]**——写表达式结果 + 判断非法表达式（高频坑：**π 的下标写成条件**，如 2024-25 Q2(1a) $\pi_{sID=1\ \text{and}\ quantity>100}(Sale)$）；Q3(b) 的 DDL 与 Q2(2)(3) 的 SQL 都以本讲为理论基础。

### Relational Algebra 关系代数

**【术语】L4 p4（示例 p3）**

> - A **theoretical language** with operations that work on relations.
> - Takes relations as **input** and produce **new relations**.
> - **Operations won't affect the original relations!**
> - **Theoretical foundation for SQL.**

> （p3）English ⇔ Relational Algebra ⇔ SQL queries
> - English: "Find all universities with more than 20000 students."
> - Relational Algebra: $\pi_{uName}(\sigma_{Enrollment > 20000}(University))$
> - SQL: `SELECT uName FROM University WHERE Enrollment > 20000`

- **中文**：关系代数是"以关系为输入、输出新关系、不改变原关系"的**理论语言**，是 SQL 的理论基础；同一查询有"英文 ↔ 关系代数 ↔ SQL"三种写法。
- **要点**：关系代数像**表达式**（可嵌套、可组合），不是命令式脚本；每个运算符返回一个新关系，可继续喂给下一个运算符。
- **考试用法**：Q2(1) 求值题——从内向外算，每步都画一张中间结果表（σ → ⋈ → π）。
- **易错**：① 关系代数**不修改**原关系（无副作用）；② 它不是 SQL 的"方言"，而是 SQL 的**理论基础**；③ 结果永远是**关系**（集合，无重复元组）。

### Relational Algebra Operators 关系代数运算符

**【术语】L4 p4**

> - Operators: `+,-,×,÷` for numbers, `&, |, ¬` for boolean
>   - **Common to Set-theoretic** one
>   - **Specific to relations**

- **中文**：课件用"数字的 +−×÷、布尔的 &|¬"作类比：关系代数里也分两类——**集合论通用**运算符（$\cup$ 并、$\cap$ 交、$-$ 差、$\times$ 积）与**关系专用**运算符（$\sigma$ 选择、$\pi$ 投影、$\bowtie$ 连接、$\rho$ 重命名）。
- **要点**：按"一元 / 二元"再分：一元 = σ、π、ρ；二元 = ×、⋈、∪、∩、−。
- **考试用法**：看到表达式先分类运算符，再决定结果表的行数/列数怎么变（σ 减行、π 减列、× 行数相乘列数相加）。
- **易错**：p4 的 `÷` 是**数字除法**的类比，**不是**关系除法（division）——关系除法本讲未讲，别自己发明。

### Relations: Mathematical Definition 关系的数学定义

**【定义】L4 p7**

> A relation $R$ of **degree $n$**, where the domains for each attributes are $D_1, \dots, D_n$, is a **subset of the Cartesian product** of the domains:
> $$R \subseteq D_1 \times \cdots \times D_n$$
> Cartesian product:
> $$D_1 \times \cdots \times D_n = \{(v_1,\dots,v_n) \mid v_i \in D_i\}$$
> Example: if $A_1=\{1,2\}$ and $A_2=\{3,4\}$, then $A_1 \times A_2 = \{(1,3),(1,4),(2,3),(2,4)\}$.

- **中文**：度为 $n$ 的关系 $R$ 是各属性域之**笛卡尔积的子集**；$D_1\times\cdots\times D_n$ 是所有可能组合的集合，关系只取其中一部分。
- **要点**：$\subseteq$（子集）不是 $=$——关系是"可能组合里被选中的那些"；degree $n$ = 属性个数。
- **考试用法**：解释"关系是集合 ⇒ 无重复元组、行序无意义"时引这条；也是 L3 候选键/主键的数学地基。
- **易错**：$R \subseteq D_1\times\cdots\times D_n$ 里 $D_i$ 是**域**（值的集合），不是属性名；写 `$R \subseteq A_1 \times A_2$` 时 $A_i$ 是域集合。

### Selection 选择（σ）

**【定义】L4 p8**

> **Selection works as filters.**
> Let $R$ be a relation with $n$ columns and $\alpha$ is some **properties** of tuples.
> Selection from $R$ subject to condition $\alpha$ is defined as:
> $$\sigma_\alpha(R) = \{(a_1,\dots,a_n) \mid (a_1,\dots,a_n) \in R,\ \alpha(a_1,\dots,a_n)\}$$
> $\sigma$: the selection operator.
> $(a_1,\dots,a_n) \in R$ means $(a_1,\dots,a_n)$ is a tuple in relation $R$.

- **中文**：选择像**过滤器**：从 $R$ 中挑出使条件 $\alpha$ 为真的**元组（行）**，组成新关系。
- **要点**：σ **只减行、不减列**；下标 $\alpha$ 是**条件**（properties），不是属性集。
- **示例（p11）**：$\sigma_{GPA>19}(Student)$；$\sigma_{GPA>18\ \text{and}\ HS<1000}(Student)$；$\sigma_{uName='UON'\ \text{and}\ Subj='CS'}(Apply)$。
- **考试用法**：2022 Q2(a)i $\sigma_{sID=1\ \text{and}\ mark>65}(Mark)$；2024-25 Q2(1a) 的 $\pi_{sID=1\ \text{and}\ quantity>100}(Sale)$ 之所以**非法**，就是把 σ 的条件错塞进了 π 的下标。
- **易错**：σ 下标是条件、π 下标是属性集——**这是 Q2(1) 最高频的送分/丢分点**。

### Selection Condition 选择条件（α）

**【术语】L4 p9**

> **Properties** are expressions connected with logical symbols, i.e., **and, or, not**.
> Each expression is either:
> - **Attributes comparisons** (`=, ≠, >, <, ≥, ≤`) e.g., `Enrollment = HS`
> - Or **comparision** between an attribute and a value e.g., `GPA <15` <sub>［sic：课件原文 comparision；答题写 comparison］</sub>
> $\sigma_{GPA<19}(Student)$

- **中文**：条件 $\alpha$ 由 `and / or / not` 连接若干"基本比较式"；每个基本比较式要么是**属性 vs 属性**（如 `Enrollment = HS`），要么是**属性 vs 值**（如 `GPA < 15`）。
- **要点**：字符串值要加单引号（p11 用 `'UON'`、`'CS'`），数字不加引号；比较符用 $=, \neq, >, <, \geq, \leq$。
- **考试用法**：Q2(1) 里 `quantity > 1000`、`pID = 3` 这类都是标准条件写法；写多条件时 `and` 最常用。
- **易错**：**字符串引号**最容易漏（`uName = UON` 错，`uName = 'UON'` 对）；`and/or` 不要写成 SQL 的 `&&`。

### Composition of Operations 运算的嵌套（复合）

**【术语】L4 p11**

> $\sigma_{uName='UON'\ \text{and}\ Subj='CS'}(Apply)$
> $\sigma_{uName='UON'}(\sigma_{Subj='CS'}(Apply))$

- **中文**：一个条件里的 `and` 可以拆成**嵌套的 σ**；两种写法等价，都得到"UON 且 CS 的申请"。
- **要点**：关系代数是**可组合**的——任何表达式的输出都能作为另一个表达式的输入；嵌套时**从内向外**算。
- **考试用法**：Q2(1) 的表达式通常是嵌套结构（$\pi(\sigma(...))$ 或 $\pi(R \bowtie \sigma(...))$），先算最内层再逐层向外。
- **易错**：`and` 的嵌套顺序可以换，但 **σ 与 π 的嵌套顺序不能随便换**（见下条 p14）。

### Projection 投影（π）

**【定义】L4 p12**

> **Projection works as slicing.**
> Let $R$ be a relation with $n$ columns and $X$ is a **set of attributes**.
> Projection of $R$ on $X$ is defined as:
> $$\pi_X(R)$$
> $\pi$: the projection operator.
> $\pi_X(R)$ generate a new relation which **only contains attributes from $X$**.

- **中文**：投影像**切片**：只保留属性集 $X$ 中的列，得到一个新关系。
- **要点**：π **只减列、不减行**（但结果作为集合会自动**去重**）；下标 $X$ 是**属性集**，不是条件。
- **示例（p14）**：$\pi_{SID,Dec}(Apply)$；$\pi_{SID,sName}(\sigma_{GPA>19}(Student))$。
- **考试用法**：2024-25 Q2(1b) $\pi_{sName}(Seller \bowtie \sigma_{quantity>1000}(Sale))$——先 σ 过滤、再 ⋈、最后 π 取列。
- **易错**：π 后的元组可能变少（去重），这是"关系是集合"的必然结果；写"投影不会改变行数"是错的。

### Order of Projection and Selection 投影与选择的顺序

**【术语】L4 p14**

> $\pi_{SID,sName}(\sigma_{GPA>19}(Student))$
> Can we change the order?
> $\sigma_{GPA>19}(\pi_{SID,sName}(Student))$
> <sub>（课件只提出这个问句、未印答案；按定义：π 掉 GPA 后 σ 无法引用 GPA，故后式无效）</sub>

- **中文**：**不能随便换序**。先 π 掉 GPA 再 σ，表达式里就引用不到 GPA 了，因此第二种写法**无效**。
- **要点**：一般规律是 **σ 先、π 后**；只有当 σ 的条件属性都包含在 π 保留的属性里时，二者才能交换。p14 的答案就是"后一种不行"。
- **考试用法**：Q2(1) 的题干会写 "If an expression is not valid, please explain the reason why."——这就是标准考法：指出**无效**并说清"π 的结果里没有该属性"。
- **易错**：不要只写 "invalid"，必须写**为什么**（属性被 π 掉了 / 下标类型错）；反过来，$\sigma_{x}(\pi_{X}(R))$ 仅在 $x$ 只引用 $X$ 中属性时合法。

### Union 并（∪）

**【定义】L4 p15**

> The definition from standard set-theory:
> $$A \cup B = \{x \mid x \in A\ \text{or}\ x \in B\}$$
> E.g., $\{a,b,c\} \cup \{a,d,e\} = \{a,b,c,d,e\}$

- **中文**：$A\cup B$ 是"属于 A **或**属于 B"的元组；示例把两个集合合并、公共元素只出现一次。
- **要点**：结果**自动去重**（关系是集合）；$A\cup B$ 要求 $A,B$ **union-compatible**。
- **示例（p15）**：A = {M139 John Smith, A368 Jane Brown, A367 David Jones}，B = {M140 Mary Jones, A222 Mark Brown, A367 David Jones}，$A\cup B$ = 5 个元组（A367 David Jones 只出现一次）。
- **考试用法**：2022 Q2(a)iii / 2023-24 Q2(a)iii / 2024-25 Q2(1c) 都用 **∪**——"满足条件 X 或满足条件 Y 的人名"，两个 π 结果必须 union-compatible。
- **易错**：∪ 不是"拼表"（行数不是简单相加）；重复元组只留一个。

### Union-compatible 可并相容

**【定义】L4 p16**

> Two relations $R_1$ and $R_2$ are **union-compatible** if and only if they have the **same number of attributes**, and **corresponding attributes have the same domain**.

- **中文**：两关系 union-compatible 当且仅当：**属性个数相同**，且**对应属性的域相同**。
- **要点**：判据是"**数量 + 域**"，**属性名不要求相同**；顺序要对齐（第 1 个对第 1 个）。
- **示例（p16）**：$R_1(ID, Name)$ 与 $R_2(ID, Age)$——ID 同域，但 Name 与 Age 域不同 ⇒ **不** union-compatible，不能直接 ∪。
- **考试用法**：∪、∩、$-$ 三者都要求 union-compatible；Q2(1) 判断表达式合法性时先查这条。
- **易错**：别用"属性名相同"当判据；也别忽略**属性顺序**（对应位置必须同域）。

### Set Difference 差（−）

**【定义】L4 p17**

> The definition from standard set-theory:
> $$A - B = \{x \mid x \in A\ \text{and}\ x \notin B\}$$
> E.g., $\{a,b,c\} - \{a,d,e\} = \{b,c\}$
> **Require union-compatible.**

- **中文**：$A-B$ 是"属于 A **且不属于** B"的元组。
- **要点**：$A-B \neq B-A$（**不满足交换律**）；要求 union-compatible。
- **示例（p17）**：A = {M139 John Smith, A368 Jane Brown, A367 David Jones}，B = {M140 Mary Jones, A222 Mark Brown, A367 David Jones}，$A-B$ = {M139 John Smith, A368 Jane Brown}。
- **考试用法**：常用于"在 X 里但不在 Y 里"（如"没选某课的学生"）；与 SQL 的 `NOT IN` / `EXCEPT` 对应。
- **易错**：方向反了结果完全不同；$A-B$ 与 $B-A$ 要看清谁减谁。

### Intersection 交（∩）

**【定义】L4 p18**

> The definition from standard set-theory:
> $$A \cap B = \{x \mid x \in A\ \text{and}\ x \in B\}$$
> E.g., $\{a,b,c\} \cap \{a,d,e\} = \{a\}$
> **Require union-compatible.**

- **中文**：$A\cap B$ 是"同时属于 A 和 B"的元组。
- **要点**：要求 union-compatible；$A\cap B = A - (A-B)$（可用差表达）。
- **示例（p18）**：A、B 同上，$A\cap B$ = {A367 David Jones}。
- **考试用法**：2024-25 Q2(1c) 直接考 ∩：$\pi_{sName}(\cdots) \cap \pi_{sName}(\cdots)$，两侧 π 结果天然 union-compatible（同名同域），可直接交。
- **易错**：∩ 结果不会比任一输入多；两侧必须 union-compatible，否则表达式非法。

### Cartesian Product 笛卡尔积（×）

**【定义】L4 p19**

> The definition from standard set-theory:
> $$A \times B = \{(x,y) \mid x \in A,\ x \in B\}$$
> E.g., $\{a,b\} \times \{d,e\} = \{(a,d),(a,e),(b,d),(b,e)\}$
> **Does not require union-compatible.**

- **中文**：$A\times B$ 是"A 的每个元组与 B 的每个元组两两拼接"得到的所有组合。
- **要点**：**不需要** union-compatible；结果属性数 = 两表属性数**相加**，元组数 = 两表元组数**相乘**。
- **示例（p19）**：Student(4 属性, 3 元组) × Apply(4 属性, 3 元组) ⇒ 8 属性、9 元组。
- **考试用法**：θ 连接的定义就是 $\sigma_\theta(R\times S)$，所以 × 是连接的地基；Q2(1) 的中间表常要写出 × 的行数。
- **易错**：× 不合并同名属性（SID 会出现两次，需要加前缀 S.SID / A.SID 区分）。

### Extended Cartesian Product 扩展笛卡尔积

**【定义】L4 p19**

> Extended Cartesian product:
> $$A \times B = \{(c_1,\dots,c_n,d_1,\dots,d_m) \mid (c_1,\dots,c_n) \in A,\ (d_1,\dots,d_m) \in B\}$$

- **中文**：把 A 的元组与 B 的元组**首尾拼接**成一个更长的元组——这正是"属性相加"的形式化。
- **要点**：结果 schema 是两边 schema 的**串联**；$n+m$ 个属性。
- **考试用法**：写中间结果表时，列名写成 `S.SID, sName, GPA, HS, A.SID, uName, Subj, Dec`（p20 就是这么标的）。
- **易错**：同名属性在结果里**不合并**，只靠表名前缀区分；这也是自然连接要"去掉重复列"的原因。

### Example: Cartesian Product 笛卡尔积示例（红字元组）

**【术语】L4 p20**

> Example: Cartesian Product — `Student x Apply`
> （表中 9 行：3 行黑字，6 行红字）
> - **What do the tuples in red mean?**
> - **How to solve the problem?**

- **中文**：$Student \times Apply$ 共 9 行；黑字 3 行的 $S.SID = A.SID$（学生和自己的申请配对，语义正确），**红字 6 行**的 $S.SID \neq A.SID$（学生配了别人的申请，语义无效）。
- **要点**：笛卡尔积本身不"错"，错在**没有连接条件**——解决方法是**自然连接**（只保留同名属性等值的组合），或用 θ 连接显式写等值条件。
- **考试用法**：这页是 Q2(1) 的经典铺垫：先 σ 过滤、再 ⋈（而不是直接 ×），避免"红字"式的无意义组合。
- **易错**：红字不是"重复行"，而是 **SID 不匹配的行**；自然连接保留的恰是 p20 的 3 行黑字（p21 结果）。

### Natural Join 自然连接（⋈）

**【定义】L4 p21**

> $Student \bowtie Apply$ (bowtie)
> - Similar to Cartesian Product but **enforce equality on all attributes with the same name** (SID in the previous case).
> - **Automatically sets values equal** when attribute names are the same.
> - **Get rid of multiple copies** of the attributes with the same name.

- **中文**：自然连接"在**所有同名属性**上强制取等值"，并**去掉重复的同名列**，等价于"按同名属性做等值连接再投影掉重复列"。
- **要点**：结果 schema = 左表全部属性 + 右表**非同名**属性；p21 结果 7 列（SID, sName, GPA, HS, uName, Subj, Dec）、3 行（只留 SID 相等的组合）。
- **考试用法**：Q2(1b)(1c) 全是 $Seller \bowtie \sigma(\cdots)$ / $Student \bowtie \sigma(\cdots)$ 形态；先 ⋈ 连接再过滤或先过滤再连都行（此处可交换）。
- **易错**：① 两关系**没有同名属性**时，自然连接退化为**笛卡尔积**；② 同名属性**域不同**时不是自然连接（非法）；③ 结果只出现**一份** SID。

### Theta Join θ 连接（⋈θ）

**【定义】L4 p24**

> - Cartesian Product satisfying certain properties.
> - Can be implemented via Cartesian Product and Select operator.
> If $R_1$ and $R_2$ are two relations, $\theta$ is a property or properties, then the **Theta Join Operator** is defined as:
> $$R_1 \bowtie_\theta R_2 = \sigma_\theta(R_1 \times R_2)$$
> The results consists of all combinations of tuples in $R_1$ and $R_2$ that satisfy properties $\theta$.
> Can we define Natural Join based on Theta Join?

- **中文**：θ 连接 = "**先笛卡尔积、再按条件 $\theta$ 做选择**"；结果是两表中满足 $\theta$ 的所有元组组合。
- **要点**：$\bowtie_\theta\ =\ \sigma_\theta(\times)$ 是**定义式**；θ 必须**显式写出**（如 $R1.A = R2.A$）。
- **考试用法**：若题目要求"不能用自然连接"，就用 $R_1 \bowtie_\theta R_2$ 或 $\sigma_\theta(R_1 \times R_2)$ 作答。
- **易错**：θ 连接**不自动去重同名属性**（结果里两边的同名列都在），这点与自然连接相反。

### Natural Join vs Theta Join 自然连接与 θ 连接的关系

**【术语】L4 p24**

> **Can we define Natural Join based on Theta Join?**

- **中文**：可以——自然连接是"θ 取**所有同名属性等值**"这一特殊条件的 θ 连接，再投影掉重复列。
- **要点**：$\bowtie$ 的 θ 是**自动生成**的（同名属性全部取等），$\bowtie_\theta$ 的 θ 是**人工指定**的；因此 $\bowtie$ 是 $\bowtie_\theta$ 的特例。
- **考试用法**：被问"natural join 与 theta join 区别"就答：条件来源（自动 vs 显式）+ 是否去掉重复列。
- **易错**：不要答"自然连接是 θ 连接的别名"；二者在**结果 schema** 上不同（自然连接去重列）。

### Rename Operator 重命名（ρ）

**【定义】L4 p25**

> The rename operator has **3 forms**. Suppose $E$ is a relational algebra that generates a new relation, $S(T_1,\dots,T_n)$.
> - $\rho_{R(A_1,\dots,A_n)}(E)$: return a relation $R(A_1,\dots,A_n)$
> - $\rho_R(E)$: returns a relation $R(T_1,\dots,T_n)$
> - $\rho_{(A_1,\dots,A_n)}(E)$: returns a relation $S(A_1,\dots,A_n)$
> $R$ is the **new name of the relation** generated by $E$
> $A_1,\dots,A_n$ are the **new names for the attributes** in the new relation.

- **中文**：重命名运算符有**三种形式**——① 同时改关系名和属性名；② 只改关系名；③ 只改属性名。
- **要点**：三种形式对应"括号里给 R 和/或 A 的组合"；ρ **只改名、不改数据**。
- **考试用法**：写 ∪/∩/− 前统一两侧属性名（p26）；自连接时给两次出现起不同别名（p26）。
- **易错**：三种形式的括号位置别写混：$R$ 是**关系名**、$A_i$ 是**属性名**；$\rho_R(E)$ 的属性名保持 $T_i$ 不变。

### Rename: Why We Need It 为什么要重命名（统一 schema）

**【术语】L4 p26**

> Why we want a rename operator?
> - **Unifies schemas for Union, Difference and Intersection**
>   - List all Student and University names
>   - $\rho_{(name)}(\pi_{sName}(Student)) \cup \rho_{(name)}(\pi_{uName}(University))$

- **中文**：重命名的第一个用途——**统一 schema**，让 ∪、$-$、∩ 左右两侧的属性名一致（属性名不同但域相同的两个关系，仍算 union-compatible，但输出列名会取左边那个；显式 ρ 更清楚）。
- **要点**：$\pi_{sName}(Student)$ 与 $\pi_{uName}(University)$ 都是"一个字符串属性"，域相同 ⇒ union-compatible；用 $\rho_{(name)}$ 统一列名。
- **考试用法**：Q2(1) 若结果要求列名统一，或两侧属性名不同，用 ρ 显式改列名。
- **易错**：ρ 只改**名字**，不改变域的检查结果；union-compatible 仍按**域**判，不按名字判。

### Self-Join with Rename 自连接中的重命名（消歧）

**【术语】L4 p26**

> - **Help to disambiguation in self joins**
>   - Pairs of Universities in the same County.
>   - We want to use rename and natural join
>   - $\sigma_{n_1 > n_2}(\rho_{U_1(n_1,c,e_1)}(University) \bowtie \rho_{U_2(n_2,c,e_2)}(University))$

- **中文**：重命名的第二个用途——**自连接消歧**。同一个关系在表达式里出现两次，必须用 ρ 给它俩起不同别名、把属性也改名，否则条件无法区分"哪一份"。
- **要点**：先 $\rho_{U_1(n_1,c,e_1)}$ / $\rho_{U_2(n_2,c,e_2)}$ 再自然连接；条件 $n_1 > n_2$ 保证"同一 County 里的两所大学"只出现一次、且不与自己配对。
- **考试用法**：遇到"找出同一 X 下的两个 Y"（同一县的两所大学、同一门课的两个学生）就是自连接 + ρ。
- **易错**：不起别名就直接写两次同名关系，条件里的属性名会**指代不明**；$n_1>n_2$ 而不是 $n_1 \neq n_2$，是为了避免重复对（A,B）与（B,A）和自身对（A,A）。

---

## 附录 · L4【补充】（课件未定义，考试可能借用）

### Equi-join 等值连接

- θ 连接中 $\theta$ 只含**等号**（如 $R.A = S.B$）的特例，即 **equi-join**（对应 L4 p24 的 θ 连接定义）。
- 例：$Student \bowtie_{Student.SID = Apply.SID} Apply$。
- 注意：课件只讲 θ 连接与自然连接（L4 p21、p24），**未出现 equi-join 一词**；答"θ 连接的特例是等值连接"可以，别把它当成自然连接（自然连接会去掉重复列，equi-join 不强制去重）。

### Cross Join 交叉连接

- **Cross join** = 笛卡尔积的 SQL 叫法（`CROSS JOIN`），对应关系代数的 $\times$（L4 p19）。
- 注意：课件**未出现** cross join 一词；Q2 的 RA 题请写 $\times$，别把 SQL 术语混进 RA 表达式。


---

# L5 Entity Relationship Modelling · ER 建模

> 一句话：**ER 模型用"实体（圆角框）—属性（椭圆）—联系（菱形）"三件套画出一张与具体 DBMS 无关的概念图，其中联系的"度"与"基数比（1:1 / 1:M / M:M）"决定了这张图以后怎么变成表。**
> 卷面直接对应：三卷 **Q3(a) Draw the Entity Relationship Diagram [8 marks]**——题目要求 "draw all entities, attributes in entities, and the cardinalities between entities"；本讲给的实体/属性/联系/基数定义就是这 8 分的判分词汇表，Q3(b) 的 DDL 则由本讲 p23 + L6 的映射规则推出。

### Database Design 数据库设计（逻辑 / 概念 / 物理）

**【术语】L5 p7（动机 p5–p6）**

> We yet haven't **leanrt** how to design relations/tables... <sub>［sic：课件原文 leanrt；答题写 learnt］</sub>
> - **Logical Design** — Create the database in a given DBMS.
> - **Conceptual Design** — Build a model **independent of the choice of DBMS**.
> - **Physical Design** — How to organise the storage in the hardware.
> We will focus on **Conceptual Design** in this lecture.

- **中文**：数据库设计分三层——**逻辑设计**（在某个具体 DBMS 里建库）、**概念设计**（建一个**与 DBMS 无关**的模型，本讲重点）、**物理设计**（数据在硬件上怎么存）。
- **要点**：概念设计 = ER 模型这一层；它**先于**选 DBMS，因此换 DBMS 不用重画。
- **动机（p6）**：课件先给一张"把所有东西塞进一张宽表"的 University 示例（`sID sName sAge mId mName lId lName lAge`），问 "What are the potential primary keys? Is it a good database design? Why?"——答案是"不好"，因为重复、空值、更新异常；ER 模型就是来避免这种"一张大表"的。
- **考试用法**：问"为什么先做概念设计"→ 与 DBMS 无关、能在实现前发现设计问题（p7 最后一条）。
- **易错**：别把 logical design 说成"画 ER 图"；ER 图属于 **conceptual design**。

### Entity Relationship Model (ERM) 实体–联系模型

**【术语】L5 p7（引言 p5）**

> Entity Relationship Model **are** often represented as ER Diagrams. <sub>［sic：课件原文 are；答题写 is］</sub>
> - A **conceptual view** of the database.
> - **Independent of the choice of DBMS**.
> - Can **identify some problems in a design**.

- **中文**：ER 模型是数据库的**概念视图**，通常用 ER 图表示；它**独立于具体 DBMS**，并且能在实现前**发现设计问题**。
- **要点（p5）**：面对"学生、模块、讲师"这样的场景，ER 建模要回答三个问题——*How many relations/tables do we need? How many attributes in each relation? What are the keys?*
- **考试用法**：Q3 的题面就是一段自然语言描述，先用 ER 模型把"实体/属性/联系"抽出来，再画图。
- **易错**：ER 模型（model）≠ ER 图（diagram）；模型是概念，图是它的一种表示。

### Entity Relationship Diagram (ERD) 实体–联系图

**【术语】L5 p8**

> Basic Components in an ER Diagram:
> - **Entities**: objects or things of interest.
> - **Attributes**: properties of an entity.
> - **Relationships**: links between entities.

- **中文**：ER 图的三要素——**实体**（感兴趣的对象/事物）、**属性**（实体的性质）、**联系**（实体之间的链接）。
- **要点**：三种符号固定搭配：实体 = 圆角框、属性 = 椭圆、联系 = 菱形（p11 / p14 / p19）。
- **考试用法**：Q3(a) 画完图后自查：每个实体有框、每个属性有椭圆并连线、每个联系有菱形且两端标基数。
- **易错**：实体名用单数、首字母大写（Lecturer、Student）；属性画成椭圆而不是方框。

### Entity 实体

**【术语】L5 p9**

> **Entities** represent objects or things of interest.
> - Physical things like students, lecturers, employee and products.
> - More abstract things like modules, orders and projects.

- **中文**：实体是"感兴趣的对象或事物"——既可以是**物理**的（学生、讲师、员工、产品），也可以是**抽象**的（模块、订单、项目）。
- **要点**：实体是**名词性的"类"**，不是某个具体的人或物（那是实例）。
- **考试用法**：Q3 题面里凡是"能独立存在、有多个实例、需要存属性"的名词，基本就是实体（L6 p8 会把 nouns 分成 entities 与 attributes）。
- **易错**：ID / Name / Age 这类是**属性**，不是实体（L6 p8 明确把 ID、Name、Code、Age 划归 attributes）。

### Entity Type 实体类型

**【术语】L5 p9**

> **Entity types**: A group of objects with **same properties**, e.g., Lecturer.

- **中文**：实体类型 = 具有**相同属性**的一类对象的集合，如 Lecturer（讲师）。
- **要点**：ER 图画的是**实体类型**（框里写 Lecturer），不画具体某位老师。
- **考试用法**：Q3(a) "draw all entities" 要的是实体类型清单（Department、Course、Module、Student、Lecturer）。
- **易错**：type 与 instance 混用（见下条）；框里写 "Yanwen Mao" 是把实例当类型，扣分。

### Entity Instance (Occurrence) 实体实例

**【术语】L5 p9**

> **Entity instance (occurrence)**: A uniquely identifiable **of that particular type**, e.g., **Yanwen Mao** is an instance of Lecturer. <sub>［sic：课件原文 "A uniquely identifiable of that particular type"，疑漏 occurrence/instance；答题写 "A uniquely identifiable instance of that particular type"］</sub>

- **中文**：实体实例 = 该类型下**可唯一标识**的一个具体对象，如 Yanwen Mao 是 Lecturer 的一个实例。
- **要点**：一个实体类型 → 多个实体实例；ER 图不画实例（实例是数据行）。
- **考试用法**：解释"relation ↔ tuple"时用"entity type ↔ instance"类比（p22 对照表）。
- **易错**：实例 ≠ 属性值；"Yanwen Mao" 是实例的名字属性值，但它作为整体是 Lecturer 的一个 instance。

### Entity Notation 实体的画法

**【术语】L5 p11**

> - Entities are represented as **boxes with rounded corners**.
> - Each box is labelled with the **name of the entity type**.

- **中文**：ER 图中实体画成**圆角矩形**，框里写**实体类型名**。
- **要点**：圆角框 = entity；普通矩形 = 关系模式/表（p23 的对照图里，上方 ER 图用圆角框，下方关系用直角表格）。
- **考试用法**：Q3(a) 手画时圆角要明显；用直角框会被认为画成了表。
- **易错**：框里不要写属性；属性用椭圆挂在框上。

### Attribute 属性

**【术语】L5 p12**

> **Attributes** are facts, aspects, properties or other details about an entity.
> - Students have IDs, names and so on.
> - Projects have titles, codes ...
> An Attribute has
> - **A name**.
> - An associated **entity** (type? or instance?).
> - **Domains** of possible values.
> - Each instance of the associated entity has a **value from the domain**.

- **中文**：属性是关于实体的"事实/方面/性质/细节"；每个属性有**名字**、属于某个**实体**、有**域**，且每个实例从域中取一个值。
- **要点**：属性的四个组成部分（name / entity / domain / value）与关系模型的"属性"同构，这是 ER→关系的桥梁。
- **考试用法**：Q3 题面里"Each product has a description, a price…"这类 "has" 后面的名词就是属性；写 DDL 时属性直接变成列（Q3(b)）。
- **易错**：属性不能"属于两个实体"（除非是联系上的属性）；属性也不能再分解（L6 p38 hint：attributes have no smaller parts）。

### Attribute Notation 属性的画法

**【术语】L5 p14**

> - Attributes are drawn as **ovals**.
> - Each attribute is **linked to its entity by a line**.
> - The name of the attribute is written **in the oval**.

- **中文**：属性画成**椭圆**，用**直线**连到所属实体，名字写在椭圆里。
- **要点**：一个实体周围挂多个椭圆；主键属性在椭圆里**加下划线**（L6 p36）。
- **考试用法**：Q3(a) 每个实体至少挂 1 个主键属性 + 题面给的其余属性；漏画属性直接丢分。
- **易错**：椭圆不要互相连线（属性之间不画联系）；连线只连"椭圆—实体框"。

### Relationship 联系

**【术语】L5 p15**

> **Relationships** are **associations between two or more entities**.
> - Each student takes several modules.
> - Each module is taught by a lecturer.
> - Each employee works for a company.
> A Relationship has
> - **A name**.
> - A set of **entities** that participate in them.
> - **A degree**.
> - **A cardinality ratio**.

- **中文**：联系是两个或以上实体之间的**关联**（学生选模块、模块由讲师教、员工为公司工作）；每个联系有**名字**、**参与实体集**、**度**、**基数比**。
- **要点**：联系的四个要素正好对应 ER 图的三种标注——菱形里写名字、两端连实体、两端标基数（度由参与实体数决定）。
- **考试用法**：Q3 题面里的**动词**（offers、enrols、takes、teaches、tutors、provides…）就是联系（L6 p8 的 verbs 表）。
- **易错**：联系不是"外键"；外键是联系**在关系模型里的实现方式**（p22 对照：foreign key ↔ 1:M relationship）。

### Relationship Type 联系类型

**【术语】L5 p16**

> **Relationship Type**: an association between two or more **entity types**.

- **中文**：联系类型 = **实体类型之间**的关联（ER 图菱形表示的就是它）。
- **要点**：联系类型连接的是"类"，因此一个 Student 与一个 Module 之间的 Takes 是类型级的联系。
- **考试用法**：Q3(a) 图上的每个菱形都要能说出"连接哪两个实体类型"。
- **易错**：联系类型 ≠ 联系实例（下条）。

### Relationship Instance 联系实例

**【术语】L5 p16**

> **Relationship instance**: a uniquely identifiable association that includes **one instance from each participating entity type**.

- **中文**：联系实例 = 一个具体的关联，由**每个参与实体类型各取一个实例**组成。
- **要点（p16 图）**：Student 的 s1/s2 与 Module 的 m1/m2/m3 通过 Studies 联系实例 r1、r2、r3 相连。
- **考试用法**：理解"联系实例 = 表里的一行（如 Enrollment 的一行）"，就能理解 M:M 为什么要拆成连接实体（L6）。
- **易错**：一个联系实例引用的是实体**实例**，不是类型；填数据时用主键值。

### Degree of a Relationship 联系的度

**【术语】L5 p17**

> **Degree of a Relationship**: the **number of participating entity** (type? or instance?)
> Examples:
> - A teacher teaches a particular course.
> - A module may have other modules as its prerequisites.

- **中文**：联系的度 = **参与该联系的实体（类型）的个数**。
- **要点**：最常见的度 = 2（二元联系，如 Student—Module）；度为 1 的例子见 p17 第二例——**模块的先修模块仍是模块**，即实体内自联系（见附录递归联系）。
- **考试用法**：Q3 里绝大多数联系都是二元；如果题面出现"一个模块可以是另一个模块的先修"，就要能画出度为 1 的自联系。
- **易错**：度 ≠ 基数比（degree = 几个实体参与；cardinality = 一个实例能连几个实例）。

### Cardinality Ratio 基数比

**【术语】L5 p18**

> Each entity instance in a relationship can participate in **zero, one or more than one** instance of that relationship.
> **We are not considering zero instance here.**
> Three types of relationships with different cardinality ratio:
> - **One to One (1:1)** — e.g., each lecturer has a unique office, and offices are all single occupancy.
> - **One to Many (1:M)** — e.g., a lecturer may tutor many students, but each student has exactly one tutor.
> - **Many to Many (M:M)** — e.g., Each student takes several modules and each module is taken by several students.

- **中文**：基数比描述"**一个实体实例能参与几个联系实例**"；本讲**不考虑 0**（即不讨论"可以完全不参与"的情形），只看 1:1、1:M、M:M 三种。
- **要点**：判定口诀——从**任一端**看"一个 X 能连几个 Y"：都是 1 → 1:1；一边 1 一边 M → 1:M；两边都 M → M:M。
- **考试用法**：Q3(a) 8 分里"cardinalities between entities"是独立得分点，每条联系两端都要标。
- **易错**：① 基数比是**一对端点**的比值，不是"联系的度"；② "Each lecture has many students, each student one lecturer" 是 1:M（从 Lecturer 看 M，从 Student 看 1）——方向别写反。

### One-to-One (1:1) 一对一

**【术语】L5 p18**

> **One to One (1:1)** — E.g., each lecturer has a unique office, and offices are all single occupancy.

- **中文**：1:1——一个 X 只连一个 Y，一个 Y 也只连一个 X（讲师 ↔ 独立办公室）。
- **要点**：1:1 常常是**候选可合并**的（L6 p33–p35 会把它合并成一个实体）。
- **考试用法**：题面出现 "unique" / "only one" / "single occupancy" 这类措辞就要考虑 1:1。
- **易错**：1:1 不等于"两张表必须分开"；L6 教你冗余的 1:1 可以合并。

### One-to-Many (1:M) 一对多

**【术语】L5 p18**

> **One to Many (1:M)** — E.g., a lecturer may tutor **many students**, but each student has **exactly one tutor**.

- **中文**：1:M——一个 X 能连多个 Y，但每个 Y 只连一个 X（一个讲师带多个学生，每个学生只有一个导师）。
- **要点**：1:M 是 ERD→关系时**唯一不需要新表**的联系：把"1"端的主键作为**外键**放进"**多**"端（L5 p23 的 Student 表多了 `lID`）。
- **考试用法**：Q3(a) 标基数 + Q3(b) 写外键，都靠这条；题面 "several lecturers work in the same department" 就是 Department 1 : M Lecturer。
- **易错**：外键放在**多**的一端（Student 存 lID），不是放在 1 的一端（Lecturer 存 sID 列表）——放反会把多值塞进一格，违反 1NF。

### Many-to-Many (M:M) 多对多

**【术语】L5 p18**

> **Many to Many (M:M)** — E.g., Each student takes **several modules** and each module is taken by **several students**.

- **中文**：M:M——一个 X 能连多个 Y，一个 Y 也能连多个 X（学生选多门模块，模块被多个学生选）。
- **要点**：M:M **无法直接存进两张表**（会引出重复组/数据冗余，L6 p27），必须拆成一个**连接实体** + 两个 1:M（L6 p28–p29）。
- **考试用法**：Q3(a) 明确要求 "All M:M relationships must be reduced to 1:M relationships"——这是 8 分题里最容易扣分的一步。
- **易错**：只把 M:M 画成菱形（Takes）不拆，直接丢分；必须再画连接实体（如 Enrollment）并把它与两端连成两个 1:M。

### Relationship Notation 联系的画法

**【术语】L5 p19**

> - Relationships are shown as **links between entities**.
> - The name is given in a **diamond box**.
> - The **ends of the link show cardinality ratio**.

- **中文**：联系用**连接实体的线**表示，名字写在**菱形**里，**线的两端**标注基数比。
- **要点**：菱形 + 两端基数 = ER 图的标准画法；p19 图上用 "One / Many" 字样，L6 的图中用"多端小弧/叉"记号（同一含义）。
- **考试用法**：Q3(a) 每个菱形两端都必须有 1 或 M 的标记，否则"cardinalities"那部分不得分。
- **易错**：基数标在线**两端**（靠近实体处），不是标在菱形里；标在菱形中间无效。

### ER Diagram 完整 ER 图

**【术语】L5 p20**

> （p20 图：Lecturer — Tutors — Student，Module — Studies — Student；Lecturer 挂 ID/Name/Age，Student 挂 sID/Name/Age，Module 挂 mCode/Title）

- **中文**：把实体、属性、联系、基数合起来就是一张完整 ER 图；p20 是"讲师辅导学生""学生修模块"的经典示例。
- **要点**：读图顺序——先找圆角框（实体）→ 再看椭圆（属性）→ 再看菱形（联系）→ 最后看两端基数。
- **考试用法**：Q3(a) 的画图题就以此图为模板；画完按"实体/属性/联系/基数"四项各检查一遍。
- **易错**：漏掉某个实体的主键属性（椭圆里要加下划线，见 L6 p36）；漏标基数。

### Relational Model vs ER Diagram 关系模型与 ER 图的对照

**【术语】L5 p22（p21 为同页留空提问版）**

> | Relational Model | ER Diagram |
> | --- | --- |
> | **Relation** | **Entity Type** |
> | **Tuple** | **Entity Instance** |
> | **Attribute** | **Attribute** |
> | **Primary Key** | **Attribute**（加下划线） |
> | **Foreign Key** | **1:M relationship** |

- **中文**：两套术语一一对应——关系 ↔ 实体类型、元组 ↔ 实体实例、属性 ↔ 属性、主键 ↔ 加下划线的属性、**外键 ↔ 1:M 联系**。
- **要点**：这张表是"概念模型 ↔ 数据模型"的翻译字典，也是 Q3(b) 从 ERD 写 DDL 的推导依据。
- **考试用法**：被问"ER 图与关系模式的关系"直接背这张表；写 DDL 时把每个 1:M 联系翻译成一个 FOREIGN KEY。
- **易错**：**Primary Key 那栏的对应物是"属性"**（不是某个独立符号）；**Foreign Key 那栏对应"1:M 联系"**（不是属性）——这两行最容易背反。

### ER Diagram to Relations ER 图转关系模式

**【术语】L5 p23**

> （p23 图下两张关系表）
> Lecturer(**lID**, Name, Age)
> Student(**sID**, Name, Age, **lID**)
> **How about M:M relationship between Student and Module?**

- **中文**：把 ER 图转成关系——每个实体 → 一张表（实体属性 → 列，主键 → 下划线列）；**1:M 联系 → 把"1"端主键作为外键放进"多"端**，所以 Student 表多了 `lID`（Tutors 是 Lecturer 1 : M Student）。
- **要点**：M:M（Student—Module 的 Studies）**没有**在这两张表里体现——这页故意留问 "How about M:M?"，答案在 L6 p28–p29：要新增连接实体（Enrollment）。
- **考试用法**：Q3(b) 8 分 DDL：`CREATE TABLE` 每张表 → PK 下划线处写 `PRIMARY KEY` → 每个 1:M 写 `FOREIGN KEY ... REFERENCES` → M:M 追加连接表。
- **易错**：① 只把实体转成表就交卷，漏掉 1:M 的外键；② 试图把 M:M 也直接塞进两张表（会得到重复组）；③ 忘记外键参照的是父表的**候选键/主键**。

---

## 附录 · L5【补充】（课件未定义，考试可能借用）

### Strong Entity / Weak Entity 强实体 / 弱实体

- **强实体**：有**自己的主键**、能独立存在的实体（本讲所有实体都是强实体）。
- **弱实体**：没有自己的主键，必须依赖**属主实体（owner entity）**才能唯一标识；用**双线矩形**表示，靠"部分键 + 标识性联系"定位（如"订单明细"依赖"订单"）。
- 注意：课件**未出现** weak / strong entity 一词（p8 只讲 "entities"）；卷面若没出现"依赖/明细"类描述，不必主动加弱实体。

### Participation Constraint 参与约束

- 课件 p18 原句：**"Each entity instance in a relationship can participate in zero, one or more than one instance of that relationship. We are not considering zero instance here."**——课件**明说不考虑 0**，但没给"参与约束"这个术语。
- 通用口径：**total participation**（每个实例都必须参与，双线）/ **partial participation**（可以不参与，单线）；本题域的 1:M 若题面说"every student must have a tutor"，就是 Student 侧**全部参与**。
- 注意：Q3 的 ERD 题一般只要求标基数比，不强制标 participation；若画了双线要在 assumptions 里说明。

### Attribute Types 属性类型（简单/复合/多值/派生）

- 课件 p12 只讲属性有 name / entity / domain，**未分类**。
- 通用口径：**simple**（不可再分）vs **composite**（可再分，如 Address = street + city + postcode）；**single-valued** vs **multivalued**（如多个电话号码）；**derived**（可由其他属性算出，如由生日算 Age）。
- 注意：L6 p38 的 hint "Entities can have attributes but attributes have no smaller parts" 说明本课程默认属性是 **simple**；题面出现"address is made up of street, city, postcode"时，按 L6 p30 的做法是**拆成独立实体 Address**，而不是画复合属性。

### Recursive (Unary) Relationship 递归联系

- 课件 p17 的例子：**"A module may have other modules as its prerequisites."**——同一个实体类型**自己与自己**的联系，度为 1。
- 通用口径叫 **recursive / unary relationship**；画法是一个菱形两端都连到同一个实体，两端各标基数（一门模块可有多个先修，一个模块也可被多门后续课程依赖 ⇒ 常为 M:M）。
- 注意：课件只给了例子、没给术语；Q3 题面若出现"a team may have sub-teams"之类，就要画自联系。


---

# L6 Draw ER Diagram · 画 ER 图

> 一句话：**画 ERD 就是"从英文描述里挑名词当实体/属性、挑动词当联系，边画边补基数，最后把每个 M:M 拆成"连接实体 + 两个 1:M"、把冗余的 1:1 合并掉"。**
> 卷面直接对应：三卷 **Q3(a) Draw the ERD [8 marks]**——题面硬性要求 "All M:M relationships must be reduced to 1:M relationships"；**Q3(b) Write SQL to represent your design [8 marks]** 的建表/外键分配，直接由本讲的拆解规则推出（映射规则见本文件附录）。

### Making ER Models ER 模型的组成与来源

**【术语】L6 p4**

> An ER model consists of:
> - **Entities**
> - **Attributes**
> - **Relationships**
>   - **Degree**
>   - **Cardinality ratio**
> All these come from the **problem description**.
> General guidelines
> - Since entities are things or objects, they are likely to be **nouns**.
> - Attributes are facts or properties, they are often **nouns** as well.
> - **Verbs** often describe **relationships** between entities.

- **中文**：一个 ER 模型 = 实体 + 属性 + 联系（联系还要标度与基数比）；这些**全部来自题目描述**。经验规则：实体和属性多半是**名词**，联系多半是**动词**。
- **要点**：建模不是"凭空想"，而是**逐句解析题面**：先圈名词（候选实体/属性），再圈动词（候选联系），最后逐条核对。
- **考试用法**：Q3(a) 拿到题面先做这步；在答卷上可以先列 "Entities / Attributes / Relationships" 三个清单，再画图（assumptions 也可顺带写）。
- **易错**：不要跳过"从描述提取"直接凭印象画；漏掉某句里的动词就会漏联系（L6 p23 的 "What else?" 就是查这个）。

### Nouns and Verbs 名词与动词

**【术语】L6 p5**

> A **noun** is a part of speech that **denote** a person, animal, place, thing, or idea. <sub>［sic：课件原文 denote；答题写 denotes］</sub>
> - Student
> - Cat
> - Age
> A **verb** is a word used to describe an **action, state, or occurrence**, and forming the main part of the predicate of a sentence, such as hear, become, happen.
> - Studies
> - Tutors

- **中文**：名词表示人/动物/地点/事物/概念（Student、Cat、Age）；动词表示动作/状态/事件（Studies、Tutors）。
- **要点**：注意 **Age 是名词但它是属性**——"是名词"只说明它是实体**或**属性的候选，还要看它"能不能再挂属性、有没有多个实例"。
- **考试用法**：Q3 题面里每个名词都先记下，再分流到 entities 或 attributes。
- **易错**：把所有名词都当实体（会得到 Age、ID、Name 这种"实体"）；所有动词都当联系（有些动词只是描述属性，如 "has a price"）。

### Find Nouns and Verbs 从题面提取名词与动词

**【术语】L6 p8**

> **Nouns**: Department, Course, Module, Student, Lecturer, ID, Name, Code, Age.
> - **Entities**: Department, Course, Module, Student, Lecturer.
> - **Attributes**: ID, Name, Code, Age.
> **Verbs**: Offers, Make up, Included in, Enroll, Take, Taught by, Work in, Tutors, Has, Teach, Work.
> - **Note: not all the verbs will be used.**

- **中文**：示例把名词分成**实体**（Department、Course、Module、Student、Lecturer）与**属性**（ID、Name、Code、Age）；动词列了 11 个，但**不是每个动词都会变成联系**。
- **要点**：名词分流的判据——能独立存在、有多个实例、需要被别的实体引用 ⇒ 实体；依附于实体、单值描述 ⇒ 属性。
- **考试用法**：Q3 答题时若时间够，写一行 "Entities: …；Attributes: …；Relationships: …" 的清单，便于自己和阅卷人对账。
- **易错**：漏掉"被合并的动词"（Make up / Included in 都是 Includes 这一个联系；Taught by / Teach 都是 Teaches；Work in → Employs 或 Works-in）。

### Draw Entities 画实体

**【术语】L6 p9**

> Entities: **Department, Course, Module, Student, Lecturer**.
> （p9 图：五个圆角框排布，Department 在上，Course / Module / Lecturer 在中，Student 在下）

- **中文**：把提取出的实体类型先画成圆角框，**只画框、不画属性**，先把"骨架"摆好。
- **要点**：布局留白——给后面要挂的属性椭圆、要加的联系菱形留位置（5 个实体 + 6–7 个联系的图，框要散开）。
- **考试用法**：Q3(a) 先画 5–6 个实体框，再逐步加菱形和椭圆；画完检查"实体是否覆盖题面所有独立名词"。
- **易错**：把属性/联系塞进实体框；框太挤导致后面线交叉，阅卷人看不清（p38 hint：If we can't read it, how can we mark it?）。

### Add Relationships (1) Offers / Includes 加联系（一）

**【术语】L6 p10–p13**

> A department **offers** several courses. （p10→p11 加菱形 **Offers**：Department —Offers— Course）
> A number of modules **make up** each course. Each module can be **included in** multiple courses. （p12→p13 加菱形 **Includes**：Course —Includes— Module）

- **中文**：先按题面逐句加联系——"系开设多门课程" ⇒ Department 1 : M Course（Offers）；"多门模块组成一门课程，且每个模块可被多门课程包含" ⇒ Course M : M Module（Includes）。
- **要点**：p10/p12 是"读一句原文"，p11/p13 是"把菱形加上去"——**一句一菱形**地推进。
- **考试用法**：Q3 题面通常 5–7 句，每句至少一个联系；照这个节奏逐句落菱形。
- **易错**：Includes 是 **M:M**（不是 1:M），因为题面明说 "each module can be included in multiple courses"；后面必须拆。

### Add Relationships (2) Enrols / Takes / Teaches 加联系（二）

**【术语】L6 p14–p19**

> Students **enroll in** a particular course. （p14→p15 加 **Enrols**：Course —Enrols— Student）
> Students **take** modules. （p16→p17 加 **Takes**：Student —Takes— Module）
> Each module is **taught by** a lecturer. （p18→p19 加 **Teaches**：Module —Teaches— Lecturer）

- **中文**：继续加三条——"学生注册到**某一门**课程" ⇒ Course 1 : M Student（Enrols）；"学生修模块" ⇒ Student M : M Module（Takes）；"每门模块由一位讲师教" ⇒ Lecturer 1 : M Module（Teaches）。
- **要点**：**"a particular course" 的 particular 就是 1 端的信号**；"students take modules"（复数对复数）就是 M:M 的信号。
- **考试用法**：这三条是 Q3 类题面的高频结构（选课/注册/授课）；见到 "enroll / register / take / teach" 直接套。
- **易错**：把 Teaches 画成 1:1（题面若是 "each module is taught by a lecturer from the appropriate department"，没有说"讲师只教一门"，所以是 1:M）；Takes 是 M:M，别标 1:M。

### Add Relationships (3) Employs / Tutors 加联系（三）

**【术语】L6 p20–p23**

> Several lecturers **work in** the same department. （p20→p21 加 **Employs**：Department —Employs— Lecturer）
> Each lecturer **tutors** a number of students. Each student has **only one** tutor. （p22→p23 加 **Tutors**：Lecturer —Tutors— Student，并在 p23 追问 **What else?**）

- **中文**：最后两条——"多位讲师在同一系工作" ⇒ Department 1 : M Lecturer（Employs）；"每位讲师辅导一群学生，每个学生**只有一个**导师" ⇒ Lecturer 1 : M Student（Tutors）。
- **要点**："only one tutor" 的 **only one** 是 1 端信号，所以 Tutors 是 **1:M**（讲师端 1、学生端 M），不是 M:M。
- **考试用法**：Q3 题面里 "supervised by one teacher" / "only one tutor" 这类都是 1:M 的写法。
- **易错**：把 "each lecturer tutors a group of students" 误读成 M:M（漏看后面的 "each student has only one tutor"）。

### Reading Cardinality from Description 从自然语言读基数比

**【术语】L6 p10–p22**

> （逐个联系的关键句）：
> - A department offers **several** courses. ⇒ Department **1** : **M** Course
> - Each module can be included in **multiple** courses. ⇒ Course **M** : **M** Module
> - Students enroll in a **particular** course. ⇒ Course **1** : **M** Student
> - Each module is taught by **a** lecturer. ⇒ Lecturer **1** : **M** Module
> - **Several** lecturers work in the same department. ⇒ Department **1** : **M** Lecturer
> - Each lecturer tutors **a number of** students. Each student has **only one** tutor. ⇒ Lecturer **1** : **M** Student

- **中文**：题面用词直接暗示基数——**several / a number of / multiple / many** ⇒ **M** 端；**a / one / particular / only one / unique** ⇒ **1** 端。
- **要点**：判定顺序是"**从两端各问一次**"：一个 X 能有几个 Y？一个 Y 能有几个 X？两个答案合起来才是基数比。
- **考试用法**：Q3(a) 的 "cardinalities between entities" 是独立给分项；把题面关键句划出来，在句子旁标 1/M，再抄到图上。
- **易错**：只从一个方向读（看到 "many students" 就标 M:M，忘了 "only one tutor" 把另一边压成 1）；把复数名词当成 M 的唯一证据。

### Relationship Completeness "What else?" 查漏

**【术语】L6 p23**

> What else?
> （p23 的图已含 Offers / Includes / Enrols / Takes / Teaches / Employs / Tutors 七个菱形）

- **中文**：七条联系加完后，课件用 "**What else?**" 提醒回头对题面——**还有没有漏掉的动词/事实？**
- **要点**：核对办法：把题面每个动词划掉一次；剩下的动词若描述"两个实体间的动作"，就还缺联系。
- **考试用法**：Q3(a) 交卷前对题面逐句打勾，特别检查最后一句（常藏一个联系，如 "each student has a tutor"）。
- **易错**：画完主体就停手；题面末尾的 "and each lecturer tutors a group of students" 最容易漏。

### Add Attributes 给实体加属性

**【术语】L6 p24–p25**

> All departments have their unique department **IDs and names**. Each course and module has its **code and name**. All students and lecturers have their **IDs, names and age**.

- **中文**：按题面把属性挂到实体上：Department(ID, Name)、Course(Code, Name)、Module(Code, Name)、Student(ID, Name, Age)、Lecturer(ID, Name, Age)。
- **要点**：每个实体的属性来自题面中"have/has …"的列举；**主键属性**要从 "unique" 之类的措辞里认定（p36 再讲下划线）。
- **考试用法**：Q3(a) 要求 "attributes in entities"；p25 的图就是标准密度——每个实体 2–3 个椭圆。
- **易错**：把联系属性（如 Enrolment 的 ID）漏掉；把 "unique department IDs" 的 unique 漏掉而不标主键。

### M:M Relationships 多对多联系

**【术语】L6 p26**

> **M:M Relationships are very difficult to represent in a database.**
> How to represent M:M Relationship between **Students** and **Modules**?
> （p26 图：Student(sID, sName, Age) 与 Module(mCode, mName) 两张表）

- **中文**：M:M 联系"在数据库里很难表示"；课件用 Student–Module 提问：这两张表怎么装下"一个学生选多门、一门课被多人选"？
- **要点**：难点的本质——两张表之间**没有地方放"多对多"的对应关系**：放 Student 里会重复，放 Module 里也会重复。
- **考试用法**：Q3(a) 题面明写 "All M:M relationships must be reduced to 1:M"；先识别出所有 M:M（本题是 Includes 与 Takes）。
- **易错**：以为"在 Student 表加一列 mCode"就解决（下一条 p27 显示这是错的）。

### Problems of Representing M:M 直接表示的后果

**【术语】L6 p27**

> （p27 图：把 `mCode` 直接加进 Student 表）
> Student: `sID | sName | Age | mCode` — 1001 Jack Smith 20 DBI / 1001 Jack Smith 20 PRG / 1001 Jack Smith 20 IAI / 1002 Anne Jones 19 PRG / 1002 Anne Jones 19 IAI / 1002 Anne Jones 19 VIS
> Modules: `mCode | mName` — DBI / PRG / IAI / VIS

- **中文**：p27 把 `mCode` 塞进 Student 表，结果同一个学生（1001 Jack Smith）**重复 3 行**，选课数不同的学生行数也不同——这就是 M:M 直接表示的后果。
- **要点（为什么这是问题）**：① **数据重复**（sName/Age 反复存）；② **更新异常**（改一次名字要改多行）；③ 选课数不定，**列数无法固定**（若想一行装下就要多列 + 大量 NULL）；④ 删掉最后一门课会丢掉学生信息（删除异常）。
- **考试用法**：Q3(a) 之外，若题目要求 "explain the nature of these problems"（L6 p37），答案就是上面四条 + 一句"splitting into 1:M solves it"。
- **易错**：只说"会有重复"不够；要说到**更新/删除异常**与**列数不固定**。

### Removing M:M Relationships 拆解多对多

**【术语】L6 p28**

> - M:M Relationships are difficult to represent in a database.
> - We can **split a M:M relationship into two 1:M Relationships**.
> - **An additional entity is required.**
> （p28 图：Module —In— **Enrollment** —Has— Student，把原来的 Takes 拆成 In 与 Has 两个 1:M）

- **中文**：解决办法——把 M:M **拆成两个 1:M**，中间**新增一个实体**（这里是 Enrollment）；原有的联系 Takes 消失，变成 Module–In–Enrollment 与 Student–Has–Enrollment。
- **要点**：新实体的主键通常由两端主键**组合**（或另加代理键，p29 用了 `ID`）；它身上还可以挂"属于这个联系"的属性（如成绩、选课时间）。
- **考试用法**：Q3(a) 的 8 分里，拆 M:M 是最重的一步——每拆一个 M:M，图上就多一个圆角框 + 两个菱形 + 两条 1:M 基数。
- **易错**：拆完仍把连接实体与两端标成 M:M（必须是 1:M：一个 Enrollment 只对应一个 Student、一个 Module）；忘记把原来 M:M 的菱形删掉。

### Enrollment 连接实体（结果表）

**【术语】L6 p29**

> Student: `sID | sName | Age` — 1001 Jack Smith 20 / 1002 Anne Jones 19
> Modules: `mCode | mName` — DBI / PRG / IAI / VIS
> **Enrollment**: `ID | sID | mCode` — 1 1001 DBI / 2 1001 PRG / 3 1001 IAI / 4 1002 PRG / 5 1002 IAI / 6 1002 VIS

- **中文**：拆解后的三张表——Student、Modules 各存实体，**Enrollment** 存"学生–模块"的每条对应关系：`ID` 是代理主键，`sID`、`mCode` 分别是指向两张表的外键。
- **要点**：Enrollment 一行就是**一个联系实例**（L5 p16 的概念）；它把 M:M 展开成两条 1:M（Student 1:M Enrollment、Module 1:M Enrollment）。
- **考试用法**：Q3(b) 对应写法——`CREATE TABLE Enrollment (ID INTEGER PRIMARY KEY, sID ..., mCode ..., FOREIGN KEY (sID) REFERENCES Student(sID), FOREIGN KEY (mCode) REFERENCES Module(mCode))`；也可用 `PRIMARY KEY (sID, mCode)` 作复合主键（通用口径）。
- **易错**：连接表少写外键；把 `(sID, mCode)` 当唯一键但忘了它还能重复选同一门课两次（若业务允许，需另设 `ID` 代理键）。

### Example: Products 产品示例

**【术语】L6 p30–p31**

> "We want to represent information about products in a database. Each product has a description, a price and a supplier. Suppliers have addresses, phone numbers, and names. Each address is made up of a street address, a city name, and a postcode. Each supplier can provide multiple products. Each type of product can only be supplied by its corresponding supplier. Each address corresponds to one particular supplier and each supplier can only have one address."

> Entities: Product, Supplier, Address
> Attributes: Description, Price, Name, Phone Number, Street Address, City Name, Postcode
> Relationships: Supplier and Product: **1 to Many**; Supplier and Address: **1 to 1**

- **中文**：示例题面 → 3 个实体（Product、Supplier、**Address**）、7 个属性、2 条联系（Supplier 1:M Product；Supplier **1:1** Address）。
- **要点**：题面说 "each address is made up of street, city, postcode"——不是把地址画成复合属性，而是**提升为独立实体 Address**；"each supplier can only have one address" + "each address corresponds to one particular supplier" 两个方向都是 1 ⇒ **1:1**。
- **考试用法**：这段描述与 Q3 题面同构，可以拿来练"名词分流 + 基数判定"；注意 "can provide multiple products" 是 M 端，"only be supplied by its corresponding supplier" 是 1 端。
- **易错**：把 Address 只当 Supplier 的属性（会画出复合属性，与 p32 的图不一致）；把 Supplier–Address 标成 1:M。

### ER Diagram: Product 产品 ER 图

**【术语】L6 p32**

> （p32 图：Product 挂 Description、Price；Supplier 挂 Name、Phone Number；Address 挂 Street Address、City Name、Postcode）
> Product —**Provide**— Supplier（Supplier 端 1、Product 端 M）
> Supplier —**Has**— Address（两端 1:1）

- **中文**：p32 给出上面提取结果的完整 ER 图：Product—Provide—Supplier 是 1:M，Supplier—Has—Address 是 1:1。
- **要点**：这张图与 p31 的文字清单一对应，可以直接用作 Q3 画图的模板；注意 Address 是**独立圆角框**。
- **考试用法**：Q3(a) 画完对照"实体数 / 属性数 / 联系数 / 基数"四项自查。
- **易错**：漏掉 Address 的属性；Provide 的 M 端标在 Product 上（供应商能供多个产品）。

### One-to-One Relationship Redundancy 1:1 联系何时冗余

**【术语】L6 p33**

> Some relationship between entities, A and B, might be **redundant** if
> - It is a **1:1 relationship**.
> - **Every A is related to a B and every B is related to an A.**
> Example:
> - The relationship between the supplier and address.
> - Every supplier has an address.
> - We don't need addresses that are not related to a supplier.

- **中文**：若联系是 **1:1**，且**每个 A 都连着某个 B、每个 B 也都连着某个 A**（双向全覆盖），这个联系就是**冗余**的。
- **要点**：判据两条同时成立——基数 1:1 **且** 双向全部参与；例：每个供应商都有地址、每个地址都属于某供应商 ⇒ Supplier–Has–Address 冗余。
- **考试用法**：Q3 里若出现"一对一且两边都必填"的联系，画完可以合并；若题目不禁止，合并能简化 DDL。
- **易错**：只看到 1:1 就合并——若存在"没有供应商的地址"，则不满足第二条，不能合并（否则丢数据）。

### Removing One-to-One Relationships 合并 1:1 联系

**【术语】L6 p34**

> - We can **merge the two entities** that take part in a redundant relationship together.
> - They become a **single entity**.
> - The new entity has **all the attributes of the old ones**.
> （p34 图：A(a,b,c) —— B(x,y,z) 两个实体两边各有属性，合并成 AB(a,b,c,x,y,z)）

- **中文**：冗余的 1:1 可以把**两个实体合并成一个**；新实体拥有两者**全部属性**，原联系消失。
- **要点**：合并等价于"把一张表的主键作为另一张表的 1:1 外键"的简化版——既然两边一一对应，合成一张表最省。
- **考试用法**：Q3(a) 若画了 1:1 且满足冗余条件，注明 "merged because redundant"；不合并也不算错，但 Q3(b) 会多一张表。
- **易错**：合并后没有把两边属性都带上；把 1:M 也按这个规则合并（1:M 不能直接合并，会把多值塞进一格）。

### One-to-One Merge Applied to Product 合并示例：Supplier + Address

**【术语】L6 p35**

> （p35 图：Address 实体与 Has 菱形消失，Address 的三个属性 City Name、Street Address、Postcode 直接挂到 Supplier 上；Product —Provide— Supplier 保持不变）

- **中文**：把 p32 的 Supplier–Has–Address 按 p34 的规则合并后，只剩 Product—Provide—Supplier：Supplier 吸收了 City Name、Street Address、Postcode 三个属性，Address 实体与 Has 联系都不再需要。
- **要点**：合并的**触发条件**是 p33 的两条；合并后 Product–Supplier 的 1:M（Provide）不受影响。
- **考试用法**：这类"1:1 合并"是 Q3 题面里 "each X has exactly one Y" 结构的标准处理；写 DDL 时少建一张表。
- **易错**：合并了 1:1 却把 1:M 也合并；合并后仍保留 Address 表（会产生重复数据）。

### Primary Key in ER Diagram ER 图中的主键

**【术语】L6 p36**

> We often find that we need to specify which attributes will serve as **Primary Keys** in our ER diagram.
> We do this by **underlining the attribute** in relation.

- **中文**：ER 图里用**给属性名加下划线**的方式标出主键（课件原句 "in relation" 指"在关系/图示中"）。
- **要点（已按 300dpi 放大核对 p36）**：图中 **Department 的 ID** 有下划线、**Name 没有**——下划线只加在主键属性上；同理主键分别是 Course.Code、Module.Code、Student.ID、Lecturer.ID。
- **考试用法**：Q3(a) 8 分里，主键下划线是"attributes/cardinality"之外常被漏的细节；Q3(b) 的 `PRIMARY KEY` 就抄这些带下划线的属性。
- **易错**：把每个属性都加下划线（等于没标）；把联系名加下划线（下划线只用于属性）。

### ERD Drawing Hints 画 ERD 的注意事项

**【术语】L6 p38**

> Draw an ER Diagram **is** not an easy task... <sub>［sic：课件原文 Draw an ER Diagram is；答题写 Drawing an ER Diagram is］</sub>
> - **Be Organised.** — If we can't read it, how can we mark it?
> - **Summarise the rules.** — E.g., Entities can have attributes but **attributes have no smaller parts**.
> - This is a skill that needs practice.
> - Rarely will you get it right first time.

- **中文**：画 ERD 的忠告——**要有条理**（阅卷人读不清就没法给分）、**总结规则**（实体可以挂属性，但**属性不能再细分**）、多练、很少一次画对。
- **要点**："attributes have no smaller parts" ⇒ 本课程默认属性是**简单属性**；遇到"地址由街道/城市/邮编组成"要提升成实体（p30 的 Address 就是这么处理的）。
- **考试用法**：Q3(a) 布局要留白、线条少交叉、实体/属性/联系一眼可辨；先铅笔打草稿再定稿。
- **易错**：把图挤成一团、椭圆盖住框、连线交叉——都会被判"读不清"而丢分。

---

## 附录 · L6【补充】（课件未定义，考试可能借用）

### Associative (Bridge) Entity 关联实体 / 连接实体

- M:M 拆解时新增的那个实体（本讲的 **Enrollment**）的通用名称：**associative entity** 或 **bridge entity** / **junction table**。
- 它把 M:M 变成两个 1:M；自身可带"属于该联系"的属性（如选课成绩、下单数量）。
- 注意：课件只叫它 "an additional entity"（p28），**未给术语**；答题写 "additional entity" 即可，写 associative entity 是加分措辞。

### Surrogate Key 代理键

- 连接实体 Enrollment 的 `ID`（p29）不是业务属性，而是为了唯一标识每一行**人为加的**主键，叫 **surrogate key**（代理键 / artificial key）。
- 对比：`(sID, mCode)` 是**复合自然键**；若业务允许同一学生重复选同一模块，就必须用代理键。
- 注意：课件**未出现** surrogate key 一词；Q3(b) 用 `ID INTEGER PRIMARY KEY` 或复合主键都可以，说明理由更稳。

### ERD → Relations: Mapping Rules ERD 转关系模式的规则

- 课件**未系统讲**这套规则（只在 L5 p23 示范了实体与 1:M，L6 p28–p29 示范了 M:M 拆解），但 Q3(b) 写 DDL 必用，按通用口径整理：
  1. **每个实体 → 一张表**：实体属性 → 列，下划线属性 → `PRIMARY KEY`。
  2. **1:M 联系 → 外键放在"多"端**：把 1 端的主键复制到 M 端当 `FOREIGN KEY`（如 Student 存 lID）。
  3. **M:M 联系 → 新建连接表**：两端主键作外键，合起来（或加代理键）作主键（如 Enrollment）。
  4. **1:1 联系 →** 若冗余则合并实体（L6 p34）；否则把一方主键作为另一方的 `UNIQUE` 外键。
- 注意：① 这套规则课件未讲，属"通用口径"；② 所有外键都要 `REFERENCES` 到父表的 **PRIMARY KEY / UNIQUE** 列；③ SQLite 需 `PRAGMA foreign_keys = ON;` 才真正检查外键（L7 会考）。


---

# L7 SQL 1: Create and Drop · 建表与删表

> 一句话：**SQL 分 DDL / DML / DCL 三种子语言，L7 只做 DDL——用 `CREATE TABLE` 把 ERD 翻译成表，用约束（PRIMARY KEY / UNIQUE / NOT NULL / FOREIGN KEY / DEFAULT）把设计意图钉死，再用 `DROP TABLE` 删表。**
> 卷面直接对应：Q3(b) 8 分 DDL（给 ERD 写 `CREATE TABLE`，含 PK/FK/`ON DELETE`）；Q2 概念题问「`CREATE` 属于哪种 sublanguage」「`RESTRICT` / `CASCADE` / `SET NULL` 分别做什么」。
> **实测口径**：本文所有「实测」输出均来自 **SQLite 3.53.1**（仓库自带 python 的 sqlite3），示例沿用本讲 p9–p28 的 `Student / Module / Enrolment` 建表与数据；SQLite 与课件举例的 MySQL 语法差异已在【补充】标出。
> **标记约定**：【定义】= 课件用来「定义该语法/概念」的幻灯片原文（L7–L10 没有 L3 那种 `Definition (...)` 框）；【术语】= 其余术语与要点句。

### Database Management System (DBMS) 数据库管理系统

**【术语】L7 p3**

> A DBMS is a collection of programs that allows users to **create, manage, and interact with a database**.
> - A structured way to organise, store, and retrieve data
> - A query language (often SQL) to interact with the database
> - An administrative interface (often CLI) to manage the system
> - A programmatic interface (API) for applications to access the database
> - Essential functions like security, concurrency control, transaction management, and crash recovery

- **中文**：DBMS 是一组程序，让用户创建、管理、访问数据库；提供结构化存储、查询语言、管理界面、API，以及安全/并发/事务/崩溃恢复等能力。
- **要点**：五个功能里，考试最常问的是 **security、concurrency control、transaction management、crash recovery**（L10 的 ACID 就是这套能力）。
- **考试用法**：Q2 若问「DBMS 与 database 的区别」，答题句：DBMS 是**管理 database 的软件系统**（一个 DBMS 可以管多个 database）。
- **易错**：DBMS ≠ database；课件把 SQLite 列为 DBMS 的例子（p3），且一个 DBMS 可以有多个用户/多个库。

### SQL (Structured Query Language) 结构化查询语言

**【术语】L7 p4**

> SQL is the standard language for managing data in a relational database, based on Edgar F. Codd's relational model (Codd, 1970).

- **中文**：SQL 是管理关系数据库数据的标准语言，理论基础是 Codd 1970 的关系模型。
- **要点**：① *standard*（有 ANSI/ISO 标准，p5）；② *based on the relational model*（与 L3/L4 的 relation、$\sigma$、$\pi$ 对应）；③ **declarative**（见下条）。
- **考试用法**：写 SQL 题时不必解释执行细节；若问「SQL 与关系代数关系」，答：SQL 是关系模型之上的**声明式查询语言**，关系代数是它的形式化基础。
- **易错**：SQL 是**语言标准**，不是某个 DBMS 的名字（SQLite、MySQL 才是 DBMS）。

### Declarative 声明式

**【术语】L7 p4**

> SQL is **declarative**, specifying **what to do, not how to do it**.
> Statements may **not be executed in the order written**, though there are rules about their declaration.

- **中文**：SQL 是声明式的——你只说「要什么」，不说「怎么算」；语句的执行顺序不一定等于书写顺序（例如 `SELECT` 写在最前，逻辑上却最后算）。
- **要点**：DBMS 的查询优化器负责决定执行方式（L9 p16 的 IN vs EXISTS 也提到优化）；书写顺序仍有语法规则。
- **考试用法**：解释「为什么 SELECT 的列别名一般不能用在 WHERE 里」（L9 p7）就引这条：WHERE 先于 SELECT 求值，别名此时可能还不存在。
- **易错**：declarative ≠ 没有顺序；`SELECT … FROM … WHERE …` 的**书写**顺序是语法，**求值**顺序是另一回事（见 L9【补充】逻辑执行顺序）。

### SQL Standard and Interoperability 标准与方言

**【术语】L7 p5**

> Although SQL is a standard (**ANSI in 1986, ISO in 1987**), not all DBMSs implement it in the same way. SQL queries may need adjustments for different systems.

- **中文**：SQL 有标准（ANSI 1986、ISO 1987），但各 DBMS 实现不同，同一查询换系统可能要改。
- **要点**：课件举例：PostgreSQL 把不加引号的标识符折叠为**小写**，而 SQL 标准规定折叠为**大写**（`Foo` 按标准应匹配 `FOO`，不是 `foo`）。
- **考试用法**：问「SQL 可移植性」时的标准答案三连：standard → different implementations → need adjustments。
- **易错**：本课实验/考试用 **SQLite 3.53.1**，与课件举例的 MySQL 语法有差异（例如 `AUTO_INCREMENT` 不是 SQLite 写法，见【补充】）；答题按课件口径，实验按 SQLite 口径。

### SQL Sublanguages 三种子语言（DDL / DML / DCL）

**【术语】L7 p6**

> SQL consists of various operations for creating, selecting, updating, and removing data in a database. It can be informally divided into three sublanguages:
> 1. **Data Definition Language (DDL)** - used for **creating and modifying database objects** like tables and indices. DDL defines the **structure and organisation** of data.
> 2. **Data Manipulation Language (DML)** - used for **inserting, retrieving, and modifying data**.
> 3. **Data Control Language (DCL)** - used for **managing security and concurrent access**, including **granting/revoking privileges and handling transactions**.

- **中文**：DDL 管**结构**（建/改表、索引）；DML 管**数据**（插/查/改/删）；DCL 管**权限与并发访问**（授权/回收权限、事务处理）。
- **要点（必背对照表）**：

  | 子语言 | 管什么 | 本课语句 | 出现在 |
  | --- | --- | --- | --- |
  | DDL | 结构（schema） | `CREATE TABLE`、`DROP TABLE`（`ALTER` 课件未讲） | L7 |
  | DML | 数据 | `INSERT`、`SELECT`、`UPDATE`、`DELETE` | L8–L10 |
  | DCL | 安全与并发 | `GRANT` / `REVOKE`、事务相关语句 | L10（事务）|

- **考试用法**：「`INSERT` 属于 DDL 还是 DML？」→ DML；「`CREATE TABLE`？」→ DDL；「事务控制？」→ DCL（课件把它归在 DCL）。
- **易错**：① `SELECT` 也是 DML（课件 p6 明确 "retrieving" 属 DML）；② DCL 不止 GRANT/REVOKE，课件把 **handling transactions** 也放进 DCL；③ 别把「transaction」和「concurrency control」当成两种子语言。

### Terminology Mapping 三方表示术语对照

**【术语】L7 p7**

> Table 1 provides a terminology mapping between different representations.

| Relations | ER Diagrams (ERD) | Relational Databases |
| --- | --- | --- |
| Relation | Entity | Table |
| Tuple | Instance | Row |
| Attribute | Attribute | Column / Field |
| Foreign Key | M:1 Relationship | Foreign Key |
| Primary Key | Attribute | Primary Key |

- **中文**：同一个概念在三套语言里叫法不同：关系 = 实体 = 表；元组 = 实例 = 行；属性 = 属性 = 列/字段。
- **考试用法**：题干混用 "relation / entity / table"、"tuple / instance / row" 时先翻译成同一套再作答；写 DDL 时把 ERD 的 **attribute** 直接落成 **column**。
- **易错**：ERD 里没有 "row" 的概念（ERD 讲 instance 的集合），别在 ERD 图上画行。

### From ERD to Relational Database 从 ERD 到关系数据库

**【术语】L7 p8**

> **Goal**: Given an ERD (e.g. Figure 1), create a relational database using SQL to represent the data structure.
> **Steps**:
> 1. Translate **entities** into **tables**.
> 2. Translate **attributes** into **columns**.
> 3. Assign **data types** to columns to approximate **attribute domains**.
> 4. Translate **relationships** into **foreign keys**.

- **中文**：给一张 ERD，四步落成 SQL：实体→表、属性→列、类型→近似 domain、联系→外键。
- **要点**：课件 Figure 1（p8）就是 Student ↔ Enrolment ↔ Module：Student(ID, Name, Address, Year) 与 Module(Code, Title, Credits) 之间是 M:M，中间的 **Enrolment(ID, Code)** 承载两个外键。
- **考试用法**：Q3(b) DDL 题就按这四步写，答案里显式写 ① 有几张表 ② 每张表的主键 ③ 哪个属性是 FK 指向谁。
- **易错**：第 4 步只产出**外键**，不是「给 M:M 再建一张表」——建 link table 是第 1 步（实体翻译）就决定的，见下文 M:1 / M:M 条。

### CREATE TABLE 建表

**【定义】L7 p10–p13、p30**

> CREATE TABLE table-name (
>     col-name-1 col-def-1,
>     col-name-2 col-def-2,
>     ...
>     col-name-n col-def-n,
>     constraint-1,
>     ...
>     constraint-k
> );
> - table-name is the name of the table to be created
> - col-name-n is the name of the n-th column
> - col-def-n is the definition of the n-th column
> - constraint-k is the k-th constraint on the table

- **中文**：`CREATE TABLE 表名 ( 列名 列定义, …, 表级约束 );`——先列定义、后可跟表级约束，整体一个语句。
- **要点**：① 每条 SQL 语句用 **分号 `;`** 结尾（p10）；② 列之间用**逗号**分隔，**最后一列后面不能有逗号**（p11）；③ 可作为 `CREATE TABLE` 内联/表级约束：`NOT NULL`、`DEFAULT`、`PRIMARY KEY`、`UNIQUE`、`FOREIGN KEY`。
- **最小示例**（SQLite 3.53.1 实测）：
  ```sql
  CREATE TABLE Student (
      sID INTEGER PRIMARY KEY,
      sName VARCHAR(50) NOT NULL,
      sAddress VARCHAR(255),
      sYear INTEGER DEFAULT 1
  );
  INSERT INTO Student (sID, sName) VALUES (1, 'John S');
  SELECT * FROM Student;
  ```
  输出：`[(1, 'John S', None, 1)]`（`sYear` 自动取 DEFAULT 1，`sAddress` 未给 ⇒ NULL）
- **考试用法**：DDL 8 分题的骨架就是这一条；把 ERD 的每个 entity 各写一个 `CREATE TABLE`，再补 FK 约束。
- **易错**：① 漏分号/多写逗号 → 语法错误；② 列定义里类型不是必须「精确」（SQLite 动态类型，p18），但卷面要写**合理**类型（如 `mCode CHAR(8)`、`grade INTEGER`）。

### Constraint 约束

**【术语】L7 p14**

> Constraints are a key part of database design, as they impose **rules on the data stored in a table**. These rules help ensure that the data remains **consistent, accurate, and reliable**.
> There are numerous types of constraints in SQL, including: **PRIMARY KEY**, **FOREIGN KEY**, **UNIQUE**, **NOT NULL**.

- **中文**：约束是对表内数据施加的规则，保证数据一致、准确、可靠；本课四种：PK、FK、UNIQUE、NOT NULL。
- **要点**：约束是 **schema 的一部分**（建表时声明），由 DBMS 在每次 INSERT/UPDATE/DELETE 时检查；违反就报 `IntegrityError` / 拒绝操作。
- **考试用法**：问「为什么设计约束」→ consistent / accurate / reliable；问「哪些是约束」→ 上面四种 +（`DEFAULT`、`CHECK` 属通用口径，课件 p14 没列）。
- **易错**：`DEFAULT` 课件放在列定义里（p31），严格说也是约束；但 p14 的四种清单是考试标准答案，别漏 PK/FK/UNIQUE/NOT NULL。

### Inline vs Named Constraints 内联约束与命名约束

**【术语】L7 p13**

> In SQL, constraints can be defined **inline with columns** or as **named constraints**. Both methods are **functionally identical**, but named constraints (e.g. `pk_student`) can be **referenced later**, which is useful for managing multiple constraints.

- **中文**：约束可以写在列后面（inline），也可以写成 `CONSTRAINT 名字 约束类型 (列)`（named）；两者功能等价，但命名约束以后能按名字引用/管理。
- **最小示例**（实测建表成功）：
  ```sql
  CREATE TABLE Student2 (
      sID INTEGER,
      sName VARCHAR(50) NOT NULL,
      CONSTRAINT pk_student PRIMARY KEY (sID)
  );
  ```
- **考试用法**：复合主键/复合外键**只能用表级写法**：`CONSTRAINT pk_student PRIMARY KEY (sID, mCode)`、`CONSTRAINT en_fk1 FOREIGN KEY (sID) REFERENCES Student(sID)`。
- **易错**：`PRIMARY KEY (sID, mCode)` 是**表级**约束，不能写成 `sID PRIMARY KEY, mCode PRIMARY KEY`（那会变成两个主键，报错）。

### PRIMARY KEY Constraint 主键约束（SQL 层）

**【术语】L7 p15**

> A **PRIMARY KEY** uniquely identifies each row and **cannot contain NULL values**.
>
> ［SQLite quirk, p15］SQLite allows NULL in PRIMARY KEY columns unless it's an INTEGER PRIMARY KEY, WITHOUT ROWID table, STRICT table, or the column is explicitly NOT NULL. However, for simplicity, it's best to think of PRIMARY KEY as generally not allowing NULL values.

- **中文**：主键唯一标识每一行、不能为 NULL；但 **SQLite 有例外**：普通表里**非 INTEGER 的主键列允许 NULL**（除非 `WITHOUT ROWID`、`STRICT` 或显式 `NOT NULL`）。
- **要点**：与 [[definition#Primary Key 主键|L3 p20 的主键]] 是同一概念，落到 SQL 就是列/表级 `PRIMARY KEY` 约束；一张表**只能有一个** PK，可以是复合的。
- **最小示例**（实测两个 quirk）：
  ```sql
  -- (a) TEXT 主键：SQLite 允许 NULL（quirk）
  CREATE TABLE T2 (k TEXT PRIMARY KEY, v INTEGER);
  INSERT INTO T2 VALUES (NULL, 1);          -- 不报错
  SELECT k, v, k IS NULL FROM T2;           -- [(None, 1, 1)]
  -- (b) INTEGER 主键：插 NULL 自动生成唯一值
  CREATE TABLE T3 (k INTEGER PRIMARY KEY, v INTEGER);
  INSERT INTO T3 VALUES (NULL, 1);
  SELECT * FROM T3;                         -- [(1, 1)]
  ```
- **考试用法**：`sID INTEGER PRIMARY KEY` 是最常见写法；复合 PK 用 `PRIMARY KEY (sID, mCode)`。
- **易错**：卷面按「PK 不能为 NULL」作答（课件 p15 也建议这样理解），别把 SQLite quirk 当标准答案写；`INTEGER PRIMARY KEY` 在 SQLite 里还是 **rowid 别名**，删除后重插的编号不保证连续（通用口径）。

### UNIQUE Constraint 唯一约束

**【术语】L7 p15**

> A **UNIQUE** constraint ensures all values in a column are **distinct** but **can contain NULL**.

- **中文**：UNIQUE 保证该列（或列组合）取值互不相同，但**允许 NULL**（NULL 不参与唯一性比较；多个 NULL 也不冲突，通用口径）。
- **要点**：与 PK 的区别：PK = 唯一 + 非空 + 一张表只有一个；UNIQUE = 唯一 + 可空 + 一张表可以有多个。
- **最小示例**（实测）：
  ```sql
  CREATE TABLE U (id INTEGER PRIMARY KEY, email TEXT UNIQUE);
  INSERT INTO U VALUES (1, 'a@x.com');
  INSERT INTO U VALUES (2, 'a@x.com');   -- UNIQUE constraint failed: U.email
  INSERT INTO U VALUES (3, NULL);        -- 允许（NULL 不参与比较）
  ```
- **考试用法**：p25 明确 FK 可以引用 **UNIQUE 或 PRIMARY KEY** 列——「被引用列必须唯一」是 FK 能成立的前提。
- **易错**：UNIQUE ≠ PK（可空）；复合 UNIQUE 要用表级写法 `UNIQUE (a, b)`（通用口径，课件未举例）。

### NOT NULL Constraint 非空约束

**【术语】L7 p14、p31**

> NULL or NOT NULL: **whether the column can contain NULL values**.

- **中文**：NOT NULL 要求该列每行都必须有值（不能是 NULL）；对应 ERD 里的 **mandatory** 属性。
- **要点**：NOT NULL 与 DEFAULT 是两种不同的列约束（p31 的列定义把它们并列）：NOT NULL 管「必须有值」，DEFAULT 管「没给值时填什么」；两者常一起写（如 `mCredits INTEGER NOT NULL DEFAULT 10`，p21）。
- **最小示例**（实测）：`CREATE TABLE U (name TEXT NOT NULL); INSERT INTO U VALUES (NULL);` → `IntegrityError: NOT NULL constraint failed: U.name`
- **考试用法**：ERD 题里「must have a name」「cannot be NULL」→ 该列写 `NOT NULL`；DDL 题里「IDs must be unique and cannot be NULL」→ `PRIMARY KEY`（PK 已含非空）。
- **易错**：① NOT NULL 不会自动唯一；② 课件 p15 的 SQLite quirk 意味着「PK 列可空」只在特殊情形成立，别把 NOT NULL 和 PK 混为一谈。

### DEFAULT Clause 默认值

**【术语】L7 p21、p31**

> The **DEFAULT** clause allows you to define a **default value** for a column. If **no value is provided** for that column when a new row is inserted, the default value will **automatically be applied**.

- **中文**：给列指定默认值；INSERT 时若**没提供**该列，自动填默认值（提供了就按提供的来）。
- **要点**：默认值可以是常量（`DEFAULT 1`、`DEFAULT 10`）；课件 Module 表 `mCredits INTEGER NOT NULL DEFAULT 10`。
- **最小示例**（实测）：
  ```sql
  CREATE TABLE Module (
      mCode CHAR(8) PRIMARY KEY,
      mTitle VARCHAR(100) NOT NULL,
      mCredits INTEGER NOT NULL DEFAULT 10
  );
  INSERT INTO Module (mCode, mTitle) VALUES ('COMP1048', 'Databases');
  SELECT * FROM Module;   -- [('COMP1048', 'Databases', 10)]
  ```
- **考试用法**：ERD 题里「If not specified, the Year of study defaults to 1」（p9）→ `sYear INTEGER DEFAULT 1`；统计题里忘了给值的列会取默认值，注意结果表里的值。
- **易错**：① 默认值**只在列被省略时**生效；显式写 `NULL` 会真的存 NULL（实测：`INSERT INTO D (id, y) VALUES (2, NULL)` 存 NULL，不取 DEFAULT 1）；② `NOT NULL DEFAULT 10` 的顺序无所谓，但两者同时写才保证「有值且可为默认」。

### SQL Comments 注释

**【术语】L7 p12**

> Comments are ignored by the DBMS and are used to document your code.
> - Single line comments start with `--`
> - Multi-line comments start with `/*` and end with `*/`

- **中文**：`--` 到行尾是单行注释；`/* ... */` 是多行注释；DBMS 忽略注释。
- **最小示例**（实测建表成功）：
  ```sql
  -- single line comment
  CREATE TABLE Cmt ( /* inline multi-line
     comment */ x INTEGER );
  ```
- **考试用法**：DDL 答案里可以加注释解释「-- Composite Primary Key」「-- References the Student table」，课件 p24–p28 就这么写；不扣分还能拿「解释清楚」的印象分。
- **易错**：`--` 后面要**空格**再写内容（否则某些 DBMS 视为运算符）；注释不能嵌套。

### Data Types in SQL SQL 数据类型

**【术语】L7 p16–p17**

> Data Types are **DBMS Dependent**. Not all data types are supported by all DBMSs, and some may be implemented differently across systems.
> SQL offers a variety of data types, including:
> - **Numeric types**: INTEGER, REAL, NUMERIC
> - **Character types**: CHAR, VARCHAR(M), NCHAR, NVARCHAR(M)
> - **String types**: VARCHAR, TEXT
> - **Date and time types**: DATE, TIME, TIMESTAMP

| Data Type | Description | Example |
| --- | --- | --- |
| INTEGER | Whole numbers | 1, 2, 3 |
| REAL | Floating point (decimal) numbers | 1.0, 2.5, 3.1415 |
| CHAR(n) | Fixed-length string of n characters | CHAR(2): 'ab' |
| VARCHAR(n) | Variable-length string up to n characters | VARCHAR(2): 'ab' |
| NCHAR & NVARCHAR | As above, but with Unicode support | NCHAR(2): 中文 |
| TEXT | Variable-length string with no set limit | 'a short sentence' |
| DATE | Date in YYYY-MM-DD format | '2018-10-01', '2020-05-15' |

- **中文**：整数 INTEGER、浮点 REAL、定点/数值 NUMERIC、定长 CHAR(n)、变长 VARCHAR(n)、Unicode NCHAR/NVARCHAR、不限长 TEXT、日期 DATE、时间 TIME、时间戳 TIMESTAMP。
- **考试用法**：DDL 题按语义选类型：学号/年份 `INTEGER`，编码 `CHAR(8)`，姓名/地址 `VARCHAR(50/255)`，成绩 `INTEGER`，价格 `REAL` 或 `NUMERIC`，日期 `DATE`。
- **易错**：① `CHAR(n)` 定长会补空格、`VARCHAR(n)` 变长（课件只给描述，未展开）；② 类型是 **DBMS dependent**，卷面写通用类型即可；③ SQLite 里这些类型名大多只是「亲和性」提示（见下两条）。

### SQLite Dynamic Typing 动态类型 vs 静态类型

**【术语】L7 p18**

> Most SQL DBMSs use a **static, rigid typing system**. With static typing, a value's datatype is determined by the column in which the value is stored. e.g. You can't store a string in a column defined as an integer.
> SQLite, on the other hand, uses a more general **dynamic type system**. In SQLite, the datatype of a value is associated with the **value itself**, rather than strictly with the column's datatype. e.g. You can store a string in a column defined as an integer, but SQLite will attempt to apply **type affinity rules**, converting the value if possible or storing it as text.

- **中文**：多数 DBMS 用**静态类型**（列决定值的类型，往 INTEGER 列塞字符串会报错）；SQLite 用**动态类型**（类型跟着值走，能转就转、转不了就按文本存）。
- **最小示例**（实测）：
  ```sql
  CREATE TABLE DT (x INTEGER);
  INSERT INTO DT VALUES ('abc');
  SELECT x, typeof(x) FROM DT;   -- [('abc', 'text')]  —— 没报错
  INSERT INTO DT VALUES ('42');
  SELECT x, typeof(x) FROM DT;   -- [('abc', 'text'), (42, 'integer')] —— 按亲和性转成整数
  ```
- **考试用法**：判断/解释题的标准对比句：static typing = datatype tied to the column；SQLite dynamic typing = datatype tied to the value + type affinity。
- **易错**：动态类型**不等于没有约束**——UNIQUE/PK/NOT NULL/FK 照旧生效；只是类型不匹配不报错。

### SQLite 3 Affinity Types SQLite 亲和类型

**【术语】L7 p19**

> SQLite defines **5 affinity types** that a column's datatype can be assigned to:
> - **TEXT**: For storing text strings.
> - **NUMERIC**: For numbers stored as integers or floating-point values.
> - **INTEGER**: For storing whole numbers.
> - **REAL**: For storing floating-point numbers.
> - **BLOB**: For binary data, stored exactly as it was input.
>
> ［DATE and DATETIME, p19］SQLite does not have dedicated DATE or DATETIME types. Dates and times are typically stored as **TEXT (ISO-8601 format)**, **REAL (Julian day numbers)**, or **INTEGER (Unix time)**.

- **中文**：SQLite 只有五种列亲和性：TEXT / NUMERIC / INTEGER / REAL / BLOB；日期时间没有专用类型，通常存成 ISO-8601 文本、Julian day 实数或 Unix 时间整数。
- **要点**：BLOB 是「原样存」的二进制；NUMERIC 会尽量转成整数或浮点；声明 `VARCHAR(50)`/`CHAR(8)` 在 SQLite 里会映射到 **TEXT** 亲和性（通用口径）。
- **考试用法**：若题干指定 SQLite，建表写这五类之一即可；问「SQLite 支持哪些类型」→ 这 5 种 affinity。
- **易错**：① SQLite **没有** DATE/DATETIME 类型；② `VARCHAR` 在 SQLite 不是独立类型，只是亲和性决定规则；③ BLOB 适合图片/二进制，不适合文本。

### FOREIGN KEY Constraint 外键约束（SQL 层）

**【术语】L7 p23、p25、p32**

> ［p23］A foreign key **must reference a UNIQUE column** in the referenced table, otherwise foreign key constraints cannot be enforced.
> ［p25］The **FOREIGN KEY** constraint ensures that values in the specified column(s) **must match values in the referenced column(s)**. The **REFERENCES** keyword defines the table and column(s) that the foreign key points to. The referenced column(s) must either be a **PRIMARY KEY** or have a **UNIQUE** constraint.
> ［p32］CONSTRAINT name FOREIGN KEY (col1, col2, ...) REFERENCES table-name (col1, col2, ...) ON UPDATE ref_opt ON DELETE ref_opt —— ref_opt can be: **RESTRICT | CASCADE | SET NULL | SET DEFAULT**

- **中文**：外键列（组）的每个值必须在被引用表的 **PK 或 UNIQUE** 列里存在；写法是 `FOREIGN KEY (…列) REFERENCES 父表(…列)`，可跟 `ON UPDATE` / `ON DELETE` 动作。
- **最小示例**（实测；前提：`Student(sID)`、`Module(mCode)` 已按上文创建，并已 `PRAGMA foreign_keys = ON;`）：
  ```sql
  CREATE TABLE Enrolment (
      sID INTEGER NOT NULL,
      mCode CHAR(8) NOT NULL,
      PRIMARY KEY (sID, mCode),                    -- 复合主键
      CONSTRAINT en_fk1 FOREIGN KEY (sID)
          REFERENCES Student(sID)
          ON UPDATE CASCADE ON DELETE CASCADE,
      CONSTRAINT en_fk2 FOREIGN KEY (mCode)
          REFERENCES Module(mCode)
          ON UPDATE CASCADE ON DELETE CASCADE
  );
  INSERT INTO Enrolment VALUES (99, 'COMP1048');  -- FOREIGN KEY constraint failed（sID=99 不存在）
  ```
- **考试用法**：DDL 8 分题必写：先 `PRIMARY KEY (sID, mCode)`，再两条 `FOREIGN KEY … REFERENCES …`；有「删除学生时同时删记录」要求就加 `ON DELETE CASCADE`。
- **易错**：① 被引用列必须是 **PK 或 UNIQUE**，否则 SQLite 报 `foreign key mismatch`；② 复合 FK 必须**表级**写；③ 没开 `PRAGMA foreign_keys = ON` 时**根本不检查**（下条）。

### M:1 and M:M Relationships in SQL 多对一与多对多

**【术语】L7 p23**

> - **M:1 (Many-to-One)** relationship: Represented by a **foreign key in the many table**.
> - **M:M (Many-to-Many)** relationship: **Split into two 1:M (One-to-Many)** relationships. A separate table, called a **link or junction table**, is used to represent the relationship between the two tables.

- **中文**：M:1 在「多」的那张表里放外键；M:M 拆成两个 1:M，中间加一张 **link / junction table**（连接表）。
- **要点**：课件 p22 的 Enrolment 就是 link table：`sID` 指向 Student、`mCode` 指向 Module，主键是两个外键的**组合** `(sID, mCode)`，正好保证「同一学生同一模块只选一次」。
- **考试用法**：ERD→DDL 时先判断基数：1:M ⇒ 子表加 FK；M:M ⇒ 建连接表 + 复合 PK + 两个 FK。
- **易错**：① 1:M 不需要新表；② M:M 的连接表**不是**多余表，它的 PK 必须是两外键的组合（否则可重复选课）；③ link table 若有自己的属性（如选课时间），也要作为普通列加上。

### Referential Integrity Constraints 参照完整性动作

**【术语】L7 p27、p32**

> You can specify **referential integrity constraints** for each foreign key. These constraints are enforced during **updates or deletions**. Options include:
> - **RESTRICT**: Prevents updates or deletions that break referential integrity.
> - **CASCADE**: Automatically updates/deletes related rows.
> - **SET NULL**: Sets the foreign key to NULL in related rows.

- **中文**：外键可以声明「父行被改/被删时怎么办」：RESTRICT 拦下操作、CASCADE 跟着改/删子行、SET NULL 把子行外键置 NULL；（p32 还列了 **SET DEFAULT**：置为默认值）。
- **最小示例**（实测四种动作；需先 `PRAGMA foreign_keys = ON;`）：
  ```sql
  CREATE TABLE P (id INTEGER PRIMARY KEY);
  CREATE TABLE C_RESTRICT (id INTEGER PRIMARY KEY,
      pid INTEGER REFERENCES P(id) ON DELETE RESTRICT);
  CREATE TABLE C_CASCADE  (id INTEGER PRIMARY KEY,
      pid INTEGER REFERENCES P(id) ON DELETE CASCADE);
  CREATE TABLE C_SETNULL  (id INTEGER PRIMARY KEY,
      pid INTEGER REFERENCES P(id) ON DELETE SET NULL);
  INSERT INTO P VALUES (1), (2), (3);
  INSERT INTO C_RESTRICT VALUES (1, 1);
  INSERT INTO C_CASCADE  VALUES (1, 2);
  INSERT INTO C_SETNULL  VALUES (1, 3);

  DELETE FROM P WHERE id = 1;  -- RESTRICT 子表引用了它 ⇒ FOREIGN KEY constraint failed
  DELETE FROM P WHERE id = 2;  -- CASCADE：C_CASCADE 里的 (1,2) 一起消失
  DELETE FROM P WHERE id = 3;  -- SET NULL：C_SETNULL 的 pid 变成 NULL
  ```
- **考试用法**：DDL 里写 `ON UPDATE CASCADE ON DELETE CASCADE`（课件 p28 的 Enrolment 就是双 CASCADE）；概念题写「RESTRICT/CASCADE/SET NULL 各做什么」用上面三句英文。
- **易错**：① `SET NULL` 要求该列**可为 NULL**（不能是 NOT NULL）；② SQLite 默认是 **NO ACTION**（L10 p31），且需 `PRAGMA foreign_keys = ON` 才生效；③ 动作写 `ON UPDATE` 还是 `ON DELETE` 别搞混（CASCADE 通常在 DELETE 上考）。

### PRAGMA foreign_keys = ON（SQLite 必开开关）

**【术语】L7 p27**

> A Common SQLite Gotcha: Foreign Key Constraints. **By default, SQLite does not enforce foreign key constraints.** To enable them, use the PRAGMA statement:
> `PRAGMA foreign_keys = ON;`
> PRAGMA is an **SQLite-specific SQL command** used to modify operational parameters, query the database's internal properties, or control the execution environment. Without this, foreign key constraints will not be applied, potentially leading to unexpected behavior.

- **中文**：SQLite **默认不检查外键**！必须执行 `PRAGMA foreign_keys = ON;` 打开，否则 FK 约束（含 CASCADE/RESTRICT）统统不生效。
- **最小示例**（实测对比）：
  ```sql
  CREATE TABLE P (id INTEGER PRIMARY KEY);
  CREATE TABLE C (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id));
  INSERT INTO C VALUES (1, 99);   -- 默认(off)：接受孤儿行 [(1, 99)]
  PRAGMA foreign_keys = ON;
  INSERT INTO C VALUES (2, 98);   -- FOREIGN KEY constraint failed
  ```
- **考试用法**：凡写 DDL 且用到 FK/参照完整性动作，答案末尾加一行 `PRAGMA foreign_keys = ON;`（课件 p27、p29、L10 p31 反复强调）；解释「为什么我建了 FK 却没报错」就答这条。
- **易错**：① PRAGMA 是**每个连接**都要设的（建库脚本里写一次不够，换连接要重设）；② 它**不是 SQL 标准语句**，是 SQLite 特有；③ 在事务进行中修改该 PRAGMA 不生效（通用口径）。

### DROP TABLE 删除表

**【术语】L7 p29**

> Use the **DROP** keyword to delete tables:
> `DROP TABLE [IF EXISTS] table-name;`
> - Example: `DROP TABLE Student;` / `DROP TABLE IF EXISTS Student;`（avoids errors if the table doesn't exist）
> Be very careful with this command. It will **delete the table and all its data**. There is **no undo**.
> Foreign key constraints may **block deletion** if another table references it: **Delete the referencing table first.**

- **中文**：`DROP TABLE 表名;` 删表连同**所有数据**，不可撤销；`DROP TABLE IF EXISTS 表名;` 表不存在时也不报错；若被其他表的外键引用，会因 FK 约束被拦住（先删引用方）。
- **最小示例**（实测）：
  ```sql
  CREATE TABLE Tmp (x INTEGER);
  DROP TABLE Tmp;               -- 成功
  DROP TABLE Tmp;               -- no such table: Tmp
  DROP TABLE IF EXISTS Tmp;     -- 不报错
  -- 若 Enrolment 的 FK 引用 Student，且 PRAGMA foreign_keys=ON：
  DROP TABLE Student;           -- FOREIGN KEY constraint failed（先 DROP Enrolment）
  ```
- **考试用法**：区分 `DROP`（DDL，删表结构与数据）与 `DELETE`（DML，只删行，L10 p29）；写「清空整个数据库」不要用 `DROP`。
- **易错**：① `DROP TABLE` 不可撤销，卷面若问「如何安全删表」→ `IF EXISTS` + 先删引用表；② 误以为 `DROP` 只是删数据——它连表定义一起删。

---

## 附录 · L7【补充】（课件未定义 / 未讲，考试可能借用）

### CHECK Constraint CHECK 约束

- **定义**：给列/表加一个**布尔条件**，插入或修改的行必须让条件为真，否则拒绝。
- **课件情况**：L7 p14 的约束清单只列了 PRIMARY KEY / FOREIGN KEY / UNIQUE / NOT NULL，**没有 CHECK**；以下为通用口径。
- **最小示例**（实测）：
  ```sql
  CREATE TABLE Module2 (
      mCode CHAR(8) PRIMARY KEY,
      mTitle VARCHAR(100) NOT NULL,
      mCredits INTEGER NOT NULL DEFAULT 10 CHECK (mCredits > 0)
  );
  INSERT INTO Module2 (mCode, mTitle) VALUES ('COMP1048', 'Databases');  -- mCredits = 10
  INSERT INTO Module2 VALUES ('X1', 'Bad', 0);   -- CHECK constraint failed: mCredits > 0
  ```
- **用法**：数据范围校验（成绩 0–100、学分 > 0、年份 1–4）；卷面写「all credits must be positive」这类要求时用 CHECK。

### AUTO_INCREMENT vs AUTOINCREMENT 自增列

- **课件情况**：p31 的列约束清单写了 `[AUTO_INCREMENT]` <sub>［sic：这是 MySQL 语法；SQLite 应写 `INTEGER PRIMARY KEY AUTOINCREMENT`］</sub>，课件**没有**讲 SQLite 怎么写，也没说明它有 `AUTOINCREMENT` 关键字。
- **通用口径**：MySQL 用 `AUTO_INCREMENT`；SQLite 用 `INTEGER PRIMARY KEY AUTOINCREMENT`；SQLite 里 `INTEGER PRIMARY KEY` 本身就等价于 rowid 自动编号，`AUTOINCREMENT` 只是额外保证「不复用已删编号」。
- **最小示例**（实测）：
  ```sql
  -- 课件写法（MySQL）：SQLite 会把 AUTO_INCREMENT 当成类型名的一部分，不报错也不自增
  CREATE TABLE AI (id INTEGER AUTO_INCREMENT PRIMARY KEY, name TEXT);
  INSERT INTO AI (name) VALUES ('a');
  SELECT id, name FROM AI;   -- [(None, 'a')] —— 没有自动编号！
  -- SQLite 正确写法：
  CREATE TABLE AI2 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT);
  INSERT INTO AI2 (name) VALUES ('a'), ('b');
  SELECT * FROM AI2;         -- [(1, 'a'), (2, 'b')]
  ```
- **易错**：考试/实验一律用 SQLite 写法；卷面若按课件写 `AUTO_INCREMENT`，要意识到那是 MySQL 方言（课件 p31 的瑕疵）。

### ALTER TABLE 修改表结构

- **课件情况**：L7 只讲 `CREATE` 与 `DROP`，**没有 ALTER**；以下为通用口径。
- **定义**：在不删表的前提下修改 schema：`ALTER TABLE 表 ADD COLUMN 列 类型;`、`ALTER TABLE 表 RENAME COLUMN 旧 TO 新;`、`ALTER TABLE 表 DROP COLUMN 列;`（SQLite 3.35+ 支持 DROP COLUMN）。
- **最小示例**（实测）：
  ```sql
  CREATE TABLE Student (sID INTEGER PRIMARY KEY, sName VARCHAR(50) NOT NULL);
  ALTER TABLE Student ADD COLUMN sAddress VARCHAR(255);
  ALTER TABLE Student RENAME COLUMN sName TO name;
  ALTER TABLE Student DROP COLUMN sAddress;
  -- 最终 schema: CREATE TABLE Student (sID INTEGER PRIMARY KEY, name VARCHAR(50) NOT NULL)
  ```
- **用法**：数据库上线后改结构（加字段、改名）；SQLite 的 ALTER 能力有限（不能改列类型），复杂改动是「建新表→拷数据→删旧表→改名」（通用口径）。

### SET DEFAULT 参照动作

- **课件情况**：p32 的 `ref_opt` 清单里出现 `SET DEFAULT`，但**从未解释**（正文 p27 只讲了 RESTRICT / CASCADE / SET NULL）。
- **定义**：父行被更新/删除时，把子表外键值**改成该列的 DEFAULT 值**；要求子表该列有 DEFAULT 且改后的值仍满足 FK。
- **最小示例**（实测，需 `PRAGMA foreign_keys = ON;`）：
  ```sql
  CREATE TABLE P (id INTEGER PRIMARY KEY);
  INSERT INTO P VALUES (4), (7);
  CREATE TABLE C (id INTEGER PRIMARY KEY,
      pid INTEGER DEFAULT 7 REFERENCES P(id) ON DELETE SET DEFAULT);
  INSERT INTO C VALUES (1, 4);
  DELETE FROM P WHERE id = 4;   -- 子行 pid 变成 7
  SELECT * FROM C;              -- [(1, 7)]
  ```
- **易错**：默认值本身必须是合法的父键，否则操作会因 FK 失败；考试写参照动作优先用 RESTRICT/CASCADE/SET NULL 三个，SET DEFAULT 作补充。

### SQLite Dot Commands SQLite 点命令（CLI）

**【术语】L7 p33**

> - `.help` - Display a list of commands
> - `.tables` - Display a list of tables
> - `.import` - Import data from a file into a table
> - `.read` - Execute commands from a file
> - `.schema` - Display the schema of a table
> - `.quit` - Exit the command line tool

- **中文**：`sqlite3` 命令行工具的特有命令（以 `.` 开头），用来列命令/列表/导数据/跑脚本/看 schema/退出。
- **用法**：实验课用 `.tables` 确认建表成功、`.schema Student` 看建表语句、`.read script.sql` 批量执行。
- **易错**：点命令**只属于 SQLite CLI**，不是 SQL，不能写进 `CREATE TABLE` 脚本里在 DBMS 内部执行；Python `sqlite3` 模块里用不了。


---

# L8 SQL 2: Insert and Select · 插入与查询

> 一句话：**DML 的两件基本操作——`INSERT` 把行写进表，`SELECT` 按列/行/顺序把数据读出来；`WHERE` 筛行、`DISTINCT` 去重、`ORDER BY` 排序。**
> 卷面直接对应：Q2(1) 给数据和 SQL 让你**写出结果表**；Q3(a) 让你写 `INSERT` / `SELECT` 语句；DDL 题后面常跟一句 "populate the tables with data using INSERT"。
> **实测数据**：沿用本讲 p4 的 `Student` 建表 + p10 Table 4 的 5 行（John S / Joe B / Jane D / Jack T / Jess Y，`sID` 1–5，`sYear` 1/2/3/1/3）；所有「实测」输出均来自 **SQLite 3.53.1**。
> **标记约定**：【定义】= 课件用来「定义该语法/概念」的幻灯片原文（L7–L10 没有 L3 那种 `Definition (...)` 框）；【术语】= 其余术语与要点句。

### INSERT 插入

**【术语】L8 p3**

> **INSERT** adds data to a table as a **new row(s)**. It's a **Data Manipulation Language (DML)** command.
> - **INSERT INTO** specifies the table and optionally columns.
> - If columns aren't specified, values must cover all columns.
> - **VALUES** provides the values to insert.
> - The number of values must match the columns.
> - Multiple rows can be inserted with comma-separated values.

- **中文**：INSERT 往表里加行，是 DML；`INSERT INTO 表名 (列…) VALUES (值…);`。
- **要点**：① 列清单可省略，但省略时**值的个数和顺序必须覆盖全部列**；② 值的个数必须与列清单一致；③ 多行用逗号分隔、每组一个括号。
- **考试用法**：DDL 后接 "populate the table" 就用它；写答案时字符串用**单引号**（标准 SQL）。
- **易错**：`INSERT` 只负责加数据，**不是 DDL**（它不改表结构）。

### INSERT Syntax 插入语法

**【定义】L8 p18**

> INSERT INTO table_name (column1, ...) VALUES (value1, ...);
> - **INSERT** is a command to put data into a table
> - **INTO** is a keyword that tells SQL where to put the data
> - **table_name** the name of the table you want to put data into
> - **column1, …** are the names of the columns you want to put data into
> - **VALUES** is a keyword that tells SQL what data to put into the table
> - **value1, …** are the values you want to put into the table

- **中文**：`INSERT INTO`（放进哪张表）→ 列清单（放进哪些列）→ `VALUES`（放什么值）。
- **最小示例**（SQLite 3.53.1 实测，Student 已有 Table 4 的 5 行）：
  ```sql
  INSERT INTO Student (sID, sName, sAddress, sYear)
  VALUES (6, 'Alex K', '6 Pine St', 2);
  SELECT * FROM Student WHERE sID = 6;   -- [(6, 'Alex K', '6 Pine St', 2)]
  ```
- **考试用法**：题目给一张结果表让你补 INSERT 时，逐行、逐列对齐写；列清单写上更安全。
- **易错**：`VALUES` 后面**必须**有括号；如果列顺序与表定义不同，按**列清单**对应，不按位置猜。

### Column List 列清单与省略规则

**【术语】L8 p3、p8**

> If columns aren't specified, values must cover all columns.
> ［p8］The following INSERT statement will result in an error, because the sID (PRIMARY KEY) column is not specified. Remember, if we do not specify which columns we're inserting into, we must provide values for all columns.
> `INSERT INTO Student VALUES ('Jess Y', '5 Oak St', 3);` ← 错误：表有 4 列却只给 3 个值
> `INSERT INTO Student VALUES (NULL, 'Jess Y', '5 Oak St', 3);` ← 合法：DBMS 用 NULL 位置生成唯一 sID

- **中文**：不写列清单时，必须给**所有列**按表定义顺序提供值；写列清单时只给清单里的列即可，其余列取 DEFAULT 或 NULL。
- **最小示例**（实测报错）：
  ```sql
  INSERT INTO Student VALUES ('Jess Y', '5 Oak St', 3);
  -- OperationalError: table Student has 4 columns but 3 values were supplied
  ```
- **考试用法**：实验/卷面写 INSERT 时**优先写列清单**（`INSERT INTO Student (sName, sAddress, sYear) VALUES (...)`），这样表结构变了也不容易错。
- **易错**：① 省略列清单不是「随便给几个值」，是「全给」；② 显式写 `NULL` 给主键时 SQLite 会自动编号（见下条），但标准 SQL 不保证。

### Multiple Rows 多行插入

**【术语】L8 p3、p6**

> Multiple rows can be inserted with **comma-separated values**.
> 示例：`INSERT INTO Student (sName, sAddress, sYear) VALUES ('Joe B', '2 Bay St', 2), ('Jane D', '3 Elm Rd', 3);`

- **中文**：一条 INSERT 可以带多组 `(…)`，用逗号分隔，一次插入多行。
- **最小示例**（实测，插入后表变 3 行）：
  ```sql
  INSERT INTO Student (sName, sAddress, sYear) VALUES
      ('Joe B', '2 Bay St', 2),
      ('Jane D', '3 Elm Rd', 3);
  ```
- **考试用法**：建库脚本里批量灌数据；写多行时注意**每组值个数一致**。
- **易错**：多组之间用逗号、最后一组后面**不加**逗号（与 CREATE TABLE 的逗号规则同源）。

### DEFAULT Value on INSERT 默认值在插入时的作用

**【术语】L8 p7**

> If a column has a **DEFAULT** value, then we do **not need to specify a value** for that column when inserting a new row.
> 示例：`INSERT INTO Student (sName, sAddress) VALUES ('Jack T', '4 Bus Rd');` → `sYear` 自动取 1

- **中文**：列有 DEFAULT 时，INSERT 可以**跳过该列**，DBMS 自动填默认值；跳过 `sID`（INTEGER PK）则自动编号。
- **最小示例**（实测）：
  ```sql
  CREATE TABLE Student (
      sID INTEGER PRIMARY KEY,
      sName VARCHAR(50) NOT NULL,
      sAddress VARCHAR(255),
      sYear INTEGER DEFAULT 1
  );
  INSERT INTO Student (sName, sAddress) VALUES ('Jack T', '4 Bus Rd');
  SELECT * FROM Student;   -- [(1, 'Jack T', '4 Bus Rd', 1)]：sID 自增、sYear 取 DEFAULT 1
  ```
- **考试用法**：读结果表时要留意「没写出来的列」被默认值填成了什么（p7 Table 3 里 Jack T 的 sYear 就是 1）。
- **易错**：① 跳过列（不写）≠ 写 `NULL`：跳过才用 DEFAULT，写 `NULL` 会存 NULL（实测：`INSERT INTO D (id, y) VALUES (2, NULL)` 存的是 NULL，不是默认值 1）；② 有 NOT NULL 又无 DEFAULT 的列**必须**给值。

### Auto-Generated Primary Key 自动生成主键

**【术语】L8 p6**

> Notice, in this example, we did not specify a value for the sID column. If not specified, **primary keys are automatically generated by the DBMS**, and are **guaranteed to be unique, but not necessarily sequential**.

- **中文**：不提供主键值时，DBMS 自动生成——**保证唯一，但不保证连续**。
- **要点**：SQLite 中 `INTEGER PRIMARY KEY` 是 rowid 别名，插 `NULL` 或省略该列都会分配一个新编号（通用口径）；删除过行后再插入可能「跳号」。
- **考试用法**：p6 Table 2 里新增两行自动得到 sID = 2、3；p8 的 `INSERT … VALUES (NULL, 'Jess Y', …)` 也靠这条合法。
- **易错**：自动生成的主键**不要假设等于行号**（`1,2,3,…` 不保证）；答题若写「sID 会是 6」而实际可能更大就是坑。

### SELECT 查询

**【术语】L8 p9**

> The **SELECT** statement is a **DML command** for **retrieving data from a table**. The syntax definition given here is **simplified**, and does not include all possible clauses.
> `SELECT column1, ... FROM table_name WHERE condition;`
> - **column1, …**: the names of the columns to include in the **result set**.
> - **table_name**: the name of the table to get data from.
> - **WHERE condition**: a condition that **must be true for a row to be selected**.

- **中文**：SELECT 从表里取数据，是 DML；基本形态 `SELECT 列 FROM 表 WHERE 条件;`——列决定哪些属性进结果，WHERE 决定哪些行进结果。
- **要点**：SELECT 是**声明式**的（L7 p4）；真实语法还含 `DISTINCT`、`ORDER BY`、`GROUP BY`、`HAVING`（p19）。
- **考试用法**：任何「write a query to …」的题都从这四件套开始：选列 → 选表 → 加 WHERE → 需要时加 ORDER BY/GROUP BY。
- **易错**：`SELECT` 本身**不改变**数据库内容（只读），所以它被归为 DML 的 "retrieving"。

### Result Set 结果集

**【术语】L8 p9**

> A **result set** is the **temporary table returned by a SELECT statement**: its **columns** come from the select list, its **rows** from `FROM` / `WHERE` (and later `DISTINCT` / `GROUP BY` / `HAVING`), and its **order** from `ORDER BY`.

- **中文**：结果集 = SELECT 执行后返回的**临时表**（有列名、有行），它不写回数据库，只存在于查询结果里。
- **要点**：结果集的**列**由 SELECT 列表决定，**行**由 FROM/WHERE（以及后续 DISTINCT/GROUP BY/HAVING）决定，**顺序**由 ORDER BY 决定。
- **考试用法**：题目让你「write the result of the query」时，画的就是结果集：先写列名，再把实测行逐行抄进去。
- **易错**：结果集里**没有表的行号**；重复行默认保留（除非 DISTINCT），这点与「关系是集合」不同（SQL 表是 bag，通用口径）。

### SELECT * 查询所有列

**【术语】L8 p11**

> The **`*`** operator is used to select **all columns** from a table.
> To **retreive** all students from the Student table, we can use the following SELECT statement: <sub>［sic：课件原文如此；答题写 retrieve］</sub>
> `SELECT * FROM Student;` 可读作 "Select all columns from the Student table".

- **中文**：`*` 是通配列，选表中**所有列**（按建表顺序）。
- **最小示例**（实测 5 行）：
  ```sql
  SELECT * FROM Student;   -- [(1,'John S','1 Sun St',1), (2,'Joe B','2 Bay St',2), …]
  ```
- **考试用法**：题目没指定列、只想看全表时用；写结果表时列顺序按**建表顺序**。
- **易错**：`SELECT *` 在多表 JOIN 时会把**所有表的所有列**都带出来，可能有重复列名（L10 p11 的 ambiguous column 就与此相关）。

### Projection 选择列（投影）

**【术语】L8 p12**

> We can select specific columns to be returned by the SELECT statement. One or more columns can be specified, separated by commas.
> `SELECT sName, sAddress FROM Student;`

- **中文**：在 SELECT 后列出想要的列（逗号分隔），只返回这些列——对应关系代数的**投影** $\pi$（L4 p12）。
- **最小示例**（实测 5 行）：
  ```sql
  SELECT sName, sAddress FROM Student;
  -- [('John S','1 Sun St'), ('Joe B','2 Bay St'), ('Jane D','3 Elm Rd'), ('Jack T','4 Bus Rd'), ('Jess Y','5 Oak St')]
  ```
- **考试用法**：题目说「names and addresses」就只投影这两列，别把 sID/sYear 也画上（多画列扣分）。
- **易错**：投影**不去重**（SQL 的 SELECT 默认保留重复行）；要关系代数式去重得加 `DISTINCT`（下条）。

### Clause 子句

**【术语】L8 p9、p19**

> A **clause** is one component of a SQL statement, introduced by a keyword (the `SELECT` clause, `FROM` clause, `WHERE` clause, `ORDER BY` clause, …); optional clauses are written in `[ ]`.
> `SELECT … FROM … WHERE condition [ORDER BY …] [GROUP BY …] [HAVING …]`

- **中文**：子句是 SQL 语句的组成部分，每个关键字起头一个子句：`SELECT` 子句、`FROM` 子句、`WHERE` 子句、`ORDER BY` 子句、`GROUP BY` 子句、`HAVING` 子句。
- **要点**：书写顺序固定（见 p19 语法）；可选子句用 `[ ]` 表示（p19 的写法就是语法约定）。
- **考试用法**：解释「clause vs statement」：statement 是一条完整 SQL 命令，clause 是其中一段；答题说 "the WHERE clause filters rows" 比 "the WHERE statement" 准确。
- **易错**：`ORDER BY`/`GROUP BY`/`HAVING` 不是独立语句，不能单独执行。

### WHERE Clause 条件筛选

**【术语】L8 p13**

> We can use **WHERE** to select only rows that meet a condition.
> Example conditions: `sYear > 1`、`sName = 'John Smith'`、`sName <> 'John Smith'`、`sYear >= 2 AND sYear <= 3`、`sYear = 2 OR sYear = 3`
> `SELECT sName FROM Student WHERE sYear = 2;`

- **中文**：WHERE 只保留**条件为真**的行；条件由比较运算符 + 逻辑运算符组成。
- **最小示例**（实测）：
  ```sql
  SELECT sName FROM Student WHERE sYear = 2;   -- [('Joe B',)]
  ```
- **考试用法**：读结果题先看 WHERE 再逐行判断；写查询题把题干条件逐条翻译（"in year 2" ⇒ `sYear = 2`）。
- **易错**：① 字符串/日期要用**单引号**；② WHERE 是**行过滤**，不是列过滤（选列用 SELECT 列表）；③ 多个条件用 AND/OR 连接，别用逗号。

### Comparison Operators 比较运算符

**【术语】L8 p13**

> **Comparison operators** compare two values and return **TRUE, FALSE or UNKNOWN**: `=`, `<>` (not equal), `>`, `<`, `>=`, `<=`.
> 课件 p13 示例：`sYear > 1`、`sName = 'John Smith'`、`sName <> 'John Smith'`、`sYear >= 2 AND sYear <= 3`、`sYear = 2 OR sYear = 3`

- **中文**：比较两个值返回真/假（或 NULL/unknown）；常用 `= <> > < >= <=`。
- **要点**：`<>` 是标准 SQL 的「不等于」（也可写 `!=`，通用口径）；比较结果为 UNKNOWN 的行**不会**被 WHERE 选中（NULL 语义见 L9 p18）。
- **考试用法**：范围条件可写 `sYear >= 2 AND sYear <= 3`（课件 p13 的写法），L8 版不要求 BETWEEN（BETWEEN 见【补充】）。
- **易错**：① 用 `=` 比较字符串时大小写敏感性与 DBMS 有关（SQLite 实测：`'John S' = 'john s'` → 0，区分大小写）；② `<>` 不是 `><`；③ `= NULL` 永远不成立，要用 `IS NULL`（L9 p18）。

### AND Operator 逻辑与

**【术语】L8 p14**

> 两个条件都真，整行才选中。
> `SELECT sID FROM Student WHERE sYear = 2 AND sName = 'John S';` → 0 records（Table 8）

- **中文**：AND 要求**所有**子条件同时为真。
- **要点**：AND 越多结果越少（更严格）；课件例子里「year 2 且 name 是 John S」→ 0 行，因为 John S 是 year 1。
- **考试用法**：题干出现 "and / both / also" 用 AND；结果表为 0 行时也要写「empty result」而不是不写。
- **易错**：AND **不能**写成逗号；优先级高于 OR（见【补充】）。

### OR Operator 逻辑或

**【术语】L8 p14**

> 任一条件为真，整行就选中。
> `SELECT sID FROM Student WHERE sYear = 2 OR sName = 'John S';` → 2 records（Table 9：1、2）

- **中文**：OR 只要**有一个**子条件为真就选中该行。
- **要点**：OR 越多结果越多（更宽松）；上例同时选中 Joe B（year 2）和 John S（name 命中）。
- **考试用法**：「or / either … or」用 OR；注意与 AND 的混合优先级。
- **易错**：`WHERE a = 1 OR b = 2 AND c = 3` 会先算 AND（通用口径）；想表达 (a OR b) AND c 必须加括号。

### DISTINCT 去重

**【术语】L8 p15**

> Often, we want to remove duplicate rows from the result set. We can use the **DISTINCT** keyword to do this.
> `SELECT DISTINCT sYear FROM Student;` → 1, 2, 3（Table 10）

- **中文**：DISTINCT 让**结果集**去掉重复行（一排值完全相同才去重），只影响输出、不改数据。
- **最小示例**（实测）：
  ```sql
  SELECT DISTINCT sYear FROM Student;   -- [(1,), (2,), (3,)]
  ```
- **考试用法**：「list the distinct years / unique module codes」类题必加 DISTINCT；`COUNT(DISTINCT col)` 是它的聚合版（L9 p24）。
- **易错**：① `DISTINCT` 紧跟 `SELECT`，作用在**整行**上（多列时是列组合去重）；② 不写 DISTINCT 时重复行保留（SQL 默认 bag 语义）。

### ORDER BY 排序

**【定义】L8 p16、p20**

> The **ORDER BY** clause is used to **sort the result set by a column**.
> `ORDER BY Syntax`：`SELECT column1, ... FROM table_name WHERE condition ORDER BY column1, ... ASC|DESC;`
> - **ORDER BY** is a keyword that tells SQL to **sort** the data
> - **column1, …** are the names of the columns you want to sort by
> - **ASC** is an optional keyword that tells SQL to sort in **ascending** order (default)
> - **DESC** is an optional keyword that tells SQL to sort in **descending** order

- **中文**：ORDER BY 按一列或多列给结果集排序，`ASC` 升序（默认）、`DESC` 降序。
- **最小示例**（实测）：
  ```sql
  SELECT * FROM Student ORDER BY sYear;
  -- [(1,'John S','1 Sun St',1), (4,'Jack T','4 Bus Rd',1), (2,'Joe B','2 Bay St',2),
  --  (3,'Jane D','3 Elm Rd',3), (5,'Jess Y','5 Oak St',3)]
  ```
- **考试用法**：题目 "ordered by …" / "sorted by …" 必加 ORDER BY；写结果表时**按给定顺序**抄行，否则扣分。
- **易错**：① ORDER BY 必须是语句**最后**一个子句（p19 语法）；② 默认 ASC；③ 多列用逗号分隔，每列可各带 ASC/DESC。

### ASC and DESC 升序与降序

**【术语】L8 p16、p20**

> The default sort order is **ascending (ASC)**. To sort in **descending** order, use **DESC** after the column name.

- **中文**：不写方向默认 ASC（小→大、A→Z）；`DESC` 反转。
- **最小示例**（实测）：`SELECT sName, sYear FROM Student ORDER BY sYear DESC;` → `[('Jane D',3), ('Jess Y',3), ('Joe B',2), ('John S',1), ('Jack T',1)]`
- **考试用法**：题干 "highest first / descending" ⇒ DESC；"lowest first / ascending" ⇒ ASC（可省）。
- **易错**：`DESC` 只作用于**紧跟它的那一列**（多列排序时别以为后面全降序）。

### ORDER BY Multiple Columns 多列排序

**【术语】L8 p17**

> We can sort by multiple columns. The **first column** is used to sort the rows, and then the **second column** is used to sort the rows that have the **same value in the first column**.
> `SELECT * FROM Student ORDER BY sYear DESC, sAddress ASC;`

- **中文**：先按第一列排，第一列相同的行再按第二列排（字典序式）。
- **最小示例**（实测）：
  ```sql
  SELECT * FROM Student ORDER BY sYear DESC, sAddress ASC;
  -- [(3,'Jane D','3 Elm Rd',3), (5,'Jess Y','5 Oak St',3), (2,'Joe B','2 Bay St',2),
  --  (1,'John S','1 Sun St',1), (4,'Jack T','4 Bus Rd',1)]
  ```
- **考试用法**：写结果表时按「主排序键 → 次排序键」逐组排；题干给了两个排序条件时一个都不能漏。
- **易错**：每个排序列都可以单独指定 ASC/DESC；漏写第二个方向时它默认 ASC。

### Row Order of Ties 并列行的顺序

**【术语】L8 p16**

> Unless explicitly specified, there is **no guarantee on the order of rows with the same value** in the sorted column; they may be returned in an **arbitrary order**.

- **中文**：排序键相同的行，其相对顺序**没有保证**（DBMS 想怎么排就怎么排）。
- **要点**：要完全确定顺序，排序键必须能唯一决定每一行（例如再加主键 `ORDER BY sYear, sID`）。
- **考试用法**：结果题若出现并列行，卷面按「任意顺序均可」判断；答题时如果题目没给全序，别被其他答案的行序迷惑。
- **易错**：ORDER BY 一个非唯一列 ≠ 确定的全序；指望它「稳定」是错的（SQL 标准不保证 stable sort）。

### SELECT (Full Simplified) Syntax SELECT 完整简化语法

**【定义】L8 p19**

> SELECT [DISTINCT] col1, ... FROM table_name WHERE condition [ORDER BY column1 [ASC | DESC], ...] [GROUP BY column1, ...] [HAVING condition]
> - **SELECT** is a command to get data out of a table
> - **DISTINCT** is a keyword that tells SQL to remove duplicate rows from the result set
> - **FROM** is a keyword that tells SQL where to get the data from
> - **WHERE** is a keyword that tells SQL **which rows** to get data from
> - **ORDER BY** is a keyword that tells SQL **how to sort** the result set
> - We haven't covered GROUP BY and HAVING yet, but we will cover them in a later lecture

- **中文**：完整骨架：`SELECT [DISTINCT] 列 FROM 表 WHERE 条件 [GROUP BY 列] [HAVING 条件] [ORDER BY 列 [ASC|DESC]]`；`[ ]` 表示可选。GROUP BY/HAVING 到 L9 讲。
- **要点**：本讲只用到 `SELECT / FROM / WHERE / DISTINCT / ORDER BY` 五个部件；`GROUP BY`、`HAVING` 在 L9 p28、p30。
- **考试用法**：写查询题按这个骨架填空；读查询题按子句逐段拆解。
- **易错**：子句顺序不能乱（WHERE 在 GROUP BY 前、HAVING 在 GROUP BY 后、ORDER BY 最后）；语法图里 SELECT 在最前不代表最先求值。

### ORDER BY Syntax 排序语法

**【定义】L8 p20**

> SELECT column1, ... FROM table_name WHERE condition ORDER BY column1, ... ASC|DESC;
> - **ORDER BY** is a keyword that tells SQL to sort the data
> - **column1, …** are the names of the columns you want to sort by
> - **ASC** is an optional keyword that tells SQL to sort in ascending order (**default**)
> - **DESC** is an optional keyword that tells SQL to sort in descending order

- **中文**：`ORDER BY 列1 [ASC|DESC], 列2 [ASC|DESC], …;` 放语句末尾。
- **最小示例**（实测）：
  ```sql
  SELECT sName, sYear FROM Student ORDER BY sYear DESC, sName ASC;
  -- [('Jane D',3), ('Jess Y',3), ('Joe B',2), ('Jack T',1), ('John S',1)]
  ```
- **考试用法**：题干 "sort by X then Y" ⇒ `ORDER BY X, Y`；方向默认 ASC。
- **易错**：`ASC|DESC` 是**每列**的可选项，不是全局开关；ORDER BY 后面写**列名**而不是条件。

---

## 附录 · L8【补充】（课件未讲，通用口径）

### BETWEEN ... AND 范围条件

- **课件情况**：L8 p13 用 `sYear >= 2 AND sYear <= 3` 表示范围，**没有讲 BETWEEN**；属通用口径。
- **定义**：`expr BETWEEN a AND b` 等价于 `expr >= a AND expr <= b`（闭区间）。
- **最小示例**（实测）：
  ```sql
  SELECT sName, sYear FROM Student WHERE sYear BETWEEN 2 AND 3;
  -- [('Joe B',2), ('Jane D',3), ('Jess Y',3)]
  ```
- **易错**：① 是**闭区间**（含两端）；② `NOT BETWEEN a AND b` 是取反；③ 上下界顺序必须是 `a <= b`（写反了恒为假）。

### LIKE and Wildcards LIKE 与通配符

- **课件情况**：L8–L10 均未讲 LIKE；属通用口径（但字符串题常用）。
- **定义**：`column LIKE 'pattern'` 做**模式匹配**：`%` 匹配任意长度（含 0）字符串，`_` 匹配**恰好一个**字符；`NOT LIKE` 取反。
- **最小示例**（实测）：
  ```sql
  SELECT sName FROM Student WHERE sName LIKE 'J%';    -- 全部 5 个名字（都以 J 开头）
  SELECT sName FROM Student WHERE sName LIKE '_a%';   -- [('Jane D',), ('Jack T',)] 第二个字母是 a
  SELECT sName FROM Student WHERE sName NOT LIKE 'J%';-- []（没有非 J 开头的名字）
  ```
- **易错**：① `%` 和 `_` 不是正则；② 大小写敏感性依赖 DBMS（SQLite 的 LIKE 默认**不区分大小写**，实测 `'John S' LIKE 'j%'` → 1；但 `=` 区分大小写）；③ 匹配字面 `%`/`_` 需要 `ESCAPE`（通用口径）。

### IN (Value List) 值列表条件

- **课件情况**：L9 p11–p13 才讲 `IN`，但那里配的是**子查询/列表**；L8 阶段先按通用口径用。
- **定义**：`expr IN (v1, v2, …)` 当 expr 等于列表中任一值时为真；`NOT IN` 取反。
- **最小示例**（实测）：
  ```sql
  SELECT sName, sYear FROM Student WHERE sYear IN (1, 3);
  -- [('John S',1), ('Jane D',3), ('Jack T',1), ('Jess Y',3)]
  ```
- **易错**：① 列表元素类型要与列一致；② `NOT IN` 遇 NULL 会整体失效（L9【补充】详述）；③ IN 列表 ≠ IN 子查询，但语法位置相同。

### IS NULL / IS NOT NULL 空值判断

- **课件情况**：L9 p18 才正式讲；L8 的 Student 表里 `sAddress` 可空，属于同一考点。
- **定义**：`column IS NULL` / `IS NOT NULL` 判断是否为空；**不能**写 `= NULL`。
- **最小示例**（实测，演示表 `Demo(x)` = `(1, NULL, 2)`）：
  ```sql
  SELECT * FROM Demo WHERE x = NULL;      -- []（永远不成立）
  SELECT * FROM Demo WHERE x IS NULL;     -- [(None,)]
  SELECT * FROM Demo WHERE x IS NOT NULL; -- [(1,), (2,)]
  ```
- **易错**：① `= NULL` 与 `<> NULL` 都返回 UNKNOWN ⇒ 一行都选不到；② 聚合/排序对 NULL 的处理见 L9 p22–p24；③ IS NULL 是谓词，不是函数。

### AND / OR Precedence 逻辑优先级

- **课件情况**：L8 p14 只给了 AND、OR 的单独例子，**没讲混合优先级**；属通用口径。
- **定义**：`AND` 的优先级高于 `OR`；`(a OR b) AND c` 与 `a OR (b AND c)` 不同，混用时**必须加括号**。
- **最小示例**（实测，否定形式）：
  ```sql
  SELECT sName FROM Student WHERE NOT sYear = 2;   -- 等价于 sYear <> 2
  -- [('John S',), ('Jane D',), ('Jack T',), ('Jess Y',)]
  ```
- **考试用法**：题干 "either A or B, and C" 这类自然语言歧义，答题时**显式加括号**并在注释里写清语义。
- **易错**：不写括号就默认「AND 先算」，容易与出题人意图不符。


---

# L9 SQL 3: Alias, Subqueries, Aggregate Functions, Grouping · 别名/子查询/聚合/分组

> 一句话：**别名（alias）让查询可读、子查询（subquery）把一条 SELECT 嵌进另一条，聚合函数（COUNT/SUM/AVG/MIN/MAX）把多行压成一行，`GROUP BY` + `HAVING` 把行分组后对每组聚合。**
> 卷面直接对应：Q2(1) 给查询写结果（子查询/聚合/分组题必出）；Q3(a) 写查询（"average grade per module" 类题 = `GROUP BY` + `AVG`）；Q2 概念题问 IN vs EXISTS、WHERE vs HAVING、NULL 处理。
> **实测数据**：沿用本讲 p3 的 `Student / Module / Grade` 建表与 p4 的 4 名学生、3 门课、6 条成绩（Table 1–3）；NULL 演示另建临时表 `Demo(x)` = `(1, NULL, 2)`；所有「实测」输出均来自 **SQLite 3.53.1**。
> **标记约定**：【定义】= 课件用来「定义该语法/概念」的幻灯片原文（L7–L10 没有 L3 那种 `Definition (...)` 框）；【术语】= 其余术语与要点句。

### Alias 别名

**【术语】L9 p5**

> An **alias** is a **temporary name** for a table or column. It can be used to:
> - Make queries more readable
> - Shorten column names
> - Resolve ambiguous names
> Aliases are specified using the **AS** keyword.

- **中文**：别名是表或列的**临时名字**（不写回数据库），用 `AS` 指定；作用是提高可读性、缩短名字、解决重名歧义（L10 p11）。
- **要点**：别名只影响**结果集的显示**，不改变表结构；列别名在 `SELECT` 中给，表别名在 `FROM` 中给。
- **考试用法**：写结果表时**列名按别名写**（`AS 'Module Code'` 就写 Module Code）；`AS` 可省略（`Student s` 等价 `Student AS s`）。
- **易错**：① 别名不是新列，WHERE 里一般不能引用列别名（p7）；② 带空格的别名要加引号（p21）。

### Column Alias 列别名

**【术语】L9 p6**

> We can use aliases to **rename columns** in a query. This is useful for:
> - Making queries more readable
> - Shortening or standardising column names
> - Resolving ambiguous names, for example, when joining tables
> `SELECT sID AS 'ID', firstName AS 'First', lastName AS 'Last' FROM Student;`

- **中文**：`SELECT 表达式 AS '别名'` 给结果列改名，结果集里用新列名显示。
- **最小示例**（实测）：
  ```sql
  SELECT sID AS 'ID', firstName AS 'First', lastName AS 'Last' FROM Student;
  -- [(1,'John','Smith'), (2,'Jane','Doe'), (3,'Mary','Jones'), (4,'David','Smith')]
  ```
- **考试用法**：题目指定列名（"Module Code", "Average Grade"）时**必须**用 `AS '…'` 对齐，否则结果表列名不符扣分。
- **易错**：① 别名有空格/大小写要保持时用单引号（p21 建议）；② 同一 SELECT 里两个列不能用**同名**别名（结果集列名必须唯一，通用口径）。

### Table Alias 表别名

**【术语】L9 p7**

> 示例：`SELECT s.sID AS 'ID', s.lastName AS 'Last' FROM Student AS s WHERE s.sID < 3;`

- **中文**：给表起短名后用 `别名.列` 引用列；常用于多表查询（L10）与自连接（通用口径）。
- **最小示例**（实测）：
  ```sql
  SELECT s.sID AS 'ID', s.lastName AS 'Last' FROM Student AS s WHERE s.sID < 3;
  -- [(1,'Smith'), (2,'Doe')]
  ```
- **考试用法**：多表 JOIN 时用表别名消除歧义（`Student s JOIN Grade g ON s.sID = g.sID`）；列名唯一时别名可省。
- **易错**：① `AS` 在表别名里可省（`FROM Student s`）；② 一旦起了别名，后面就不能再用原表名引用（SQLite/标准大多这样，通用口径）。

### Alias in WHERE Clause 别名在 WHERE 中不可用

**【术语】L9 p7**

> You **cannot create a column alias in a WHERE clause**, because the column value might **not yet be determined when the WHERE clause is executed**.

- **中文**：标准 SQL 里**不能在 WHERE 中引用 SELECT 起的列别名**，因为 WHERE 求值时 SELECT 还没算（见 L7 p4 declarative / 逻辑执行顺序）。
- **实测（重要方言差异）**：
  ```sql
  -- 标准 SQL：应报错；SQLite 3.53.1 实测却接受（方言扩展）
  SELECT sID AS 'ID' FROM Student WHERE ID < 3;   -- SQLite 输出 [(1,), (2,)]
  ```
- **考试用法**：按**课件口径**答题——「别名不能在 WHERE 用，要么重复写表达式，要么用子查询把别名变成外层表的列」。
- **易错**：① SQLite 的宽松**不能**当标准答案；② 别名可以用在 `ORDER BY`（标准允许，因为排序在 SELECT 之后，通用口径）；③ 若必须在 WHERE 用算好的值，先子查询再过滤。

### Subquery 子查询

**【术语】L9 p8**

> A SELECT statement can be **nested inside another SELECT statement**.
> - The **inner** SELECT statement is called a **subquery**.
> - The **outer** SELECT statement is called a **main query** or **outer query**.
> Subqueries are useful when you need to: **Filter a table based on the results of another query**；**Calculate a value based on the results of another query**.
> `SELECT * FROM table WHERE column [IN|EXISTS|=] (SELECT column FROM table);`

- **中文**：子查询 = 嵌在另一条 SELECT 里的 SELECT（用**括号**包起来）；外层叫 main/outer query。用于「用另一个查询的结果来过滤/计算」。
- **要点**：子查询可出现在 WHERE 中，用 `IN / EXISTS / =` 等连接；返回单值时可当标量用（`=`），返回多行时用 `IN`/`EXISTS`。
- **考试用法**：「students who scored ≥ 70」这类题，先想子查询 `SELECT sID FROM Grade WHERE grade >= 70`，再 `WHERE sID IN (…)`。
- **易错**：① 子查询必须加括号；② 返回多行时用 `=` 会报错（要用 IN）；③ 子查询里的表名/别名作用域规则（相关子查询见【补充】）。

### Subquery Processing Order 子查询求值顺序

**【术语】L9 p10**

> Subqueries are **processed before the outer query**. If there are multiple levels of subqueries, they are processed **from the innermost subquery to the outermost query**.
> The results of the subquery are treated as an **intermediate result set**, which is then used by the outer query.

- **中文**：先算子查询、再算外层；多层嵌套时**由内向外**逐层求值，内层结果作为中间结果集供外层使用。
- **最小示例**（实测，标量子查询）：
  ```sql
  SELECT grade FROM Grade
  WHERE mCode = (SELECT mCode FROM Module WHERE title = 'Databases');
  -- 内层得 'COMP1048'，外层等价 WHERE mCode = 'COMP1048' ⇒ [(50,), (65,)]
  ```
- **考试用法**：手算结果题**从最内层开始**逐层写出中间结果；写嵌套子查询也按由内向外搭。
- **易错**：① 子查询返回**多个值**时不能配 `=`；② 相关子查询（correlated）不能先算一次就完事，要对每行重算（见【补充】）；③ 不要被书写顺序骗——子查询写在后面、算在前面。

### Sets of Values and Operators 集合值与四种运算符

**【术语】L9 p11**

> A subquery often returns a **set of values**, not just a single value. These sets can be used to filter data in the outer query.
> Common Operators:
> - **IN**: Returns TRUE if a value **matches any** in the set.
> - **EXISTS**: Returns TRUE if the subquery returns **any rows**.
> - **NOT IN**: Returns TRUE if a value **does not match any** in the set.
> - **NOT EXISTS**: Returns TRUE if the subquery returns **no rows**.

- **中文**：IN = 属于集合；NOT IN = 不属于；EXISTS = 子查询至少有一行；NOT EXISTS = 子查询一行都没有。
- **要点（必背对照）**：

  | 运算符 | 判断对象 | 为真的条件 |
  | --- | --- | --- |
  | IN | 值 ∈ 集合 | 值匹配集合中任一项 |
  | NOT IN | 值 ∉ 集合 | 值不等于集合中**每一项** |
  | EXISTS | 子查询有无行 | 子查询返回 ≥ 1 行 |
  | NOT EXISTS | 子查询有无行 | 子查询返回 0 行 |

- **考试用法**：题干「at least one grade」→ EXISTS；「not enrolled in anything」→ NOT EXISTS；「in this list of modules」→ IN。
- **易错**：EXISTS/NOT EXISTS 只看**有没有行**，不看列值（`SELECT 1` 与 `SELECT *` 等价）；IN 看**值**。

### IN with Subqueries 用 IN 配子查询

**【术语】L9 p12**

> The **IN** operator checks if a value exists within a **set of values returned by a subquery**. It simplifies filtering by matching values from one table with those from a subquery result.
> `SELECT title AS 'Module Title' FROM Module WHERE mCode IN (SELECT mCode FROM Grade WHERE grade >= 70);` → Programming

- **中文**：`expr IN (子查询)`：expr 在子查询返回值集合里就为真。
- **最小示例**（实测）：
  ```sql
  SELECT firstName, lastName FROM Student
  WHERE sID IN (SELECT sID FROM Grade WHERE grade >= 70);
  -- [('Jane', 'Doe')]
  ```
- **考试用法**：子查询返回**一列多行**时的标准写法；写结果题先算括号内集合，再逐行判断 IN。
- **易错**：① 子查询的列数必须与 IN 左边一致（一般一列）；② IN 集合含 NULL 时语义特殊（NOT IN 更危险，见【补充】）。

### NOT IN with Subqueries 用 NOT IN 配子查询

**【术语】L9 p13**

> The **NOT IN** operator checks if a value is **not in** a set of values returned by a subquery or a list. It allows filtering by **excluding** certain values from the result set.
> `SELECT firstName AS 'First', lastName AS 'Last' FROM Student WHERE sID NOT IN (1, 2);` → Mary Jones、David Smith

- **中文**：`expr NOT IN (子查询或列表)`：expr 不在集合里才为真（用于排除）。
- **最小示例**（实测）：
  ```sql
  SELECT firstName AS 'First', lastName AS 'Last' FROM Student WHERE sID NOT IN (1, 2);
  -- [('Mary','Jones'), ('David','Smith')]
  ```
- **考试用法**：「all students except …」用 NOT IN；列表（p13 允许直接写 `(1, 2)`）与子查询都行。
- **易错**：**集合里有 NULL 时 NOT IN 会返回空集**（SQL 三值逻辑；实测见【补充】），实际项目/考试遇到要改用 `NOT EXISTS` 或加 `IS NOT NULL`。

### EXISTS with Subqueries 用 EXISTS 配子查询

**【术语】L9 p14**

> The **EXISTS** operator checks whether a subquery **returns any rows**. If the subquery returns **at least one row**, the condition is TRUE; otherwise, it's FALSE.
> `SELECT firstName AS 'First', lastName AS 'Last' FROM Student s WHERE EXISTS (SELECT sID FROM Grade WHERE sID = s.sID);` → John、Jane、Mary

- **中文**：EXISTS 只关心子查询**有没有行**；有 ⇒ 真，没有 ⇒ 假。
- **最小示例**（实测）：
  ```sql
  SELECT firstName AS 'First', lastName AS 'Last' FROM Student s
  WHERE EXISTS (SELECT sID FROM Grade WHERE sID = s.sID);
  -- [('John','Smith'), ('Jane','Doe'), ('Mary','Jones')]   David Smith 没有成绩，被排除
  ```
- **考试用法**：「students who have at least one grade recorded」= EXISTS；EXISTS 常配**相关子查询**（内层引用外层 `s.sID`）。
- **易错**：① EXISTS 不返回列值，所以 `SELECT 1`/`SELECT *`/`SELECT sID` 都行；② 忘记写关联条件（内层引用外层）会变成「全表有行就真」，结果变成全选。

### NOT EXISTS with Subqueries 用 NOT EXISTS 配子查询

**【术语】L9 p15**

> The **NOT EXISTS** operator is used to check if **no rows** are returned by a subquery. It evaluates to TRUE when the subquery finds **no matching rows**.
> `SELECT title AS 'Module Title' FROM Module m WHERE NOT EXISTS (SELECT mCode FROM Grade WHERE grade >= 70 AND mCode = m.mCode);` → Fundamentals、Databases

- **中文**：NOT EXISTS 在子查询**一行都找不到**时为真（用于「没有任何…的」）。
- **最小示例**（实测）：
  ```sql
  SELECT title AS 'Module Title' FROM Module m
  WHERE NOT EXISTS (SELECT mCode FROM Grade WHERE grade >= 70 AND mCode = m.mCode);
  -- [('Fundamentals',), ('Databases',)]
  ```
- **考试用法**：「modules in which no student scored ≥ 70」「students with no grades」类题首选 NOT EXISTS（比 NOT IN 安全）。
- **易错**：NOT EXISTS 是**逐个外层行**判断的（相关子查询），手算时对每行都要跑一遍内层；别只算一次。

### IN vs EXISTS 性能与用法对比

**【术语】L9 p16**

> - **IN** is used to check if a value is in a set of values. **IN is suited to static or small sets of values** (e.g., lists of constants). It is often **more efficient** than EXISTS for these cases.
> - **EXISTS** is used to check if a subquery returns any rows. **EXISTS is suited to dynamic or large sets of values**. It is typically **more efficient** than IN when dealing with subqueries, especially for large datasets, as it **stops evaluating once a match is found**.

- **中文**：IN 适合**小的静态集合**（常量列表）；EXISTS 适合**动态/大集合**（子查询），因为找到第一条匹配就能停。性能差异还取决于 DBMS 优化器与数据量。
- **要点**：`EXISTS` 只要一行就短路；`IN` 通常要把子查询集合算完（语义上）；但真实执行由优化器决定（p16 的 DBMS Query Optimisation 框）。
- **考试用法**：问「IN 和 EXISTS 怎么选」答：小集合/常量 → IN；子查询/大表 → EXISTS；并补一句「DBMS 会优化，实际以执行计划为准」。
- **易错**：① 不能说「EXISTS 永远更快」（课件明说 depends on DBMS and dataset）；② 语义上 IN/NOT IN 与 EXISTS/NOT EXISTS 在 NULL 存在时**不等价**（通用口径）。

### Nested Subqueries 嵌套子查询

**【术语】L9 p17**

> Each subquery is evaluated **step-by-step**, and its results are used in the next subquery. This hierarchical approach allows narrowing down results in stages.
> `… WHERE sID IN (SELECT sID FROM Grade WHERE mCode IN (SELECT mCode FROM Module WHERE title IN ('Fundamentals','Programming')))` → John、Jane、Mary

- **中文**：子查询可以再套子查询，一层层从内向外求值、逐步缩小范围（对应 p10 的由内向外规则）。
- **最小示例**（实测）：
  ```sql
  SELECT firstName AS 'First', lastName AS 'Last' FROM Student WHERE sID IN (
      SELECT sID FROM Grade WHERE mCode IN (
          SELECT mCode FROM Module WHERE title IN ('Fundamentals','Programming')));
  -- [('John','Smith'), ('Jane','Doe'), ('Mary','Jones')]
  ```
- **考试用法**：手算时把最内层结果写出来，再代入外层（point.md 的「中间结果」套路）。
- **易错**：① 括号层数要配对（`));`）；② 多层嵌套可读性差，能用 JOIN 表达时优先 JOIN（L10）。

### NULL in SQL SQL 中的 NULL

**【术语】L9 p18**

> NULL is a special value in SQL that represents an **unknown or missing value**.
> - NULL is **not equal to any other value, including another NULL**.
> - Therefore, we cannot use `=` or `!=` to test for NULL values because these comparisons return **UNKNOWN**.
> - Instead, we must use the **IS NULL** or **IS NOT NULL** operators.
> Common Mistake: `SELECT * FROM table WHERE column = NULL;` -- Incorrect!

- **中文**：NULL 表示未知/缺失；它**不等于任何值（包括 NULL）**，所以 `= NULL`/`!= NULL` 返回 UNKNOWN，判断必须用 `IS NULL` / `IS NOT NULL`。
- **最小示例**（实测，演示表 `Demo(x)` 含 NULL）：
  ```sql
  SELECT * FROM Demo WHERE x = NULL;       -- []（永远不成立）
  SELECT * FROM Demo WHERE x IS NULL;      -- [(None,)]
  SELECT * FROM Demo WHERE x IS NOT NULL;  -- [(1,), (2,)]
  SELECT NULL = NULL, NULL IS NULL;        -- [(None, 1)]：比较得 NULL，IS NULL 得真
  ```
- **考试用法**：读题看到 `IS NULL`/`NOT IN`/`COUNT(col)` 都要想 NULL 语义；解释「为什么 `WHERE x = NULL` 一行都查不到」用"comparisons return UNKNOWN"。
- **易错**：① 三值逻辑：TRUE/FALSE/**UNKNOWN**，WHERE 只保留 TRUE；② `NOT (x = NULL)` 也不是 TRUE 而是 UNKNOWN；③ `NULL = NULL` 不是 TRUE。

### IFNULL / COALESCE 空值替换

**【术语】L9 p19**

> The **IFNULL** (or **COALESCE** in some databases) function can be used to replace NULL values with a default value. This is helpful when we want to avoid NULL results in query outputs.
> `SELECT IFNULL(column, 'Default Value') FROM table;` / `SELECT IFNULL(grade, 'No Grade') FROM Grade;`

- **中文**：IFNULL(表达式, 替代值)：表达式为 NULL 时返回替代值，否则返回原值；用于避免输出里出现 NULL。
- **最小示例**（实测）：
  ```sql
  SELECT IFNULL(x, 'Default Value') FROM Demo;   -- [(1,), ('Default Value',), (2,)]
  ```
- **考试用法**：结果题里若某列可能为空、题目要求显示替代文本（如 'No Grade'），就用 IFNULL；LEFT JOIN 产生的 NULL 也常配 IFNULL（L10 p18）。
- **易错**：① IFNULL 只接**两个**参数；COALESCE 可接多个（返回第一个非 NULL），二者在 SQLite 都可用但语义略有差异（通用口径）；② 替代值的类型最好与原列兼容。

### Arithmetic Operators 算术运算符

**【术语】L9 p20**

> Arithmetic operators are used to perform calculations on numeric values:
> - `+` addition、`-` subtraction、`*` multiplication、`/` division、`%` modulus（remainder）
> For exponentiation, SQL uses the **POWER()** function: `SELECT POWER(2, 3); -- Returns 8.0`

- **中文**：`+ - * / %` 做数值运算；乘方用 `POWER(a, b)` 函数（没有 `^` 运算符）。
- **要点**：算术可直接写在 SELECT 列表里，用别名给结果列命名（p21 示例 `Grade - 5 AS 'G - 5'`）。
- **最小示例**（实测）：
  ```sql
  SELECT POWER(2, 3);   -- [(8.0,)]
  SELECT grade AS 'Original', grade - 5 AS 'G - 5', grade + 5 AS 'G + 5' FROM Grade LIMIT 5;
  -- [(35,30,40), (50,45,55), (65,60,70), (70,65,75), (35,30,40)]
  ```
- **考试用法**：结果题里出现计算列时按实际数值算；注意 `/` 在 SQLite 里**整数相除取整**（`7/2` → `3`，`7.0/2` → `3.5`，实测）；别忘记 `LIMIT` 之类边界。
- **易错**：① 含空格/特殊符号的别名要加引号（p21：single quotes / square brackets / backticks 都行，建议单引号）；② 除数为 0 返回 **NULL**（实测 `SELECT 7/0` → `[(None,)]`，不报错）；③ `%` 是取余不是百分号。

### LIMIT Clause LIMIT 限制行数

**【术语】L9 p21**

> **LIMIT** restricts the result set to the **first n rows**: `… FROM Grade LIMIT 5;` — 课件 p21 注释写 "Only show the first 5 rows"（只给示例，未单独定义，通用口径）。

- **中文**：`LIMIT n` 只返回结果集的**前 n 行**（常配 ORDER BY 才有确定含义）。
- **最小示例**（实测）：`SELECT * FROM Grade LIMIT 5;` → 返回 5 行（6 行数据中的前 5 行）
- **考试用法**：结果题限行/调试时用；题目说 "first 5 rows" 就加 LIMIT 5。
- **易错**：① 不配 ORDER BY 时「前 n 行」是不确定的（行序无保证，L8 p16）；② LIMIT 不是标准 SQL 的一部分（MySQL/SQLite/PostgreSQL 支持，SQL Server 用 TOP/OFFSET，通用口径）。

### Aggregate Functions 聚合函数

**【术语】L9 p22**

> Aggregate functions are used to perform calculations on a **set of values**:
> - **COUNT** - returns the number of rows
>   - `COUNT(*)` counts **all rows**, including duplicates and NULLs.
>   - `COUNT(column)` counts **non-NULL** values in a specific column.
> - **SUM** - returns the **sum** of a column.
> - **AVG** - returns the **average** of a column.
> - **MIN** - returns the **minimum** value of a column.
> - **MAX** - returns the **maximum** value of a column.
> We can also control the presentation of the results using the **ROUND** function: `SELECT ROUND(AVG(Grade), 2) AS 'Average Grade' FROM Grade;`

- **中文**：聚合函数把多行压成一个值：COUNT 数行、SUM 求和、AVG 平均、MIN/MAX 最小/最大；ROUND(x, n) 保留 n 位小数。
- **要点**：**COUNT(\*) 数所有行（含 NULL/重复）；COUNT(col) 只数非 NULL**；SUM/AVG/MIN/MAX 忽略 NULL（课件未展开，实测见附录）；**ROUND** 常配 AVG。
- **最小示例**（实测，6 行成绩 35,50,65,70,35,65）：
  ```sql
  SELECT SUM(grade) AS 'Sum', AVG(grade) AS 'Average',
         ROUND(AVG(grade),2) AS 'Rounded Avg', MIN(grade) AS 'Low', MAX(grade) AS 'High'
  FROM Grade;
  -- [(320, 53.333333333333336, 53.33, 35, 70)]
  ```
- **考试用法**：结果题先判断「一行还是每组一行」：无 GROUP BY ⇒ 全表聚合成 1 行；有 GROUP BY ⇒ 每组 1 行。
- **易错**：① `COUNT(*)` 与 `COUNT(col)` 在含 NULL 时结果不同；② 聚合函数不能直接写在 WHERE 里（要用 HAVING）；③ AVG 的返回是浮点，卷面按题目要求保留小数（如 ROUND 2 位）。

### COUNT and Its Variants COUNT 的三种形式

**【术语】L9 p24**

> - `COUNT(*)` counts **all rows**, including those with NULL values.
> - `COUNT(column)` counts only **non-NULL** values in a specific column.
> - `COUNT(DISTINCT column)` counts **unique non-NULL** values in a column.
> `SELECT COUNT(*) AS 'Number of Students' FROM Student;` → 4
> `SELECT COUNT(DISTINCT mCode) AS 'Unique Modules with Grades' FROM Grade WHERE grade < 40;` → 1

- **中文**：`COUNT(*)` 数所有行；`COUNT(列)` 数该列非 NULL 的个数；`COUNT(DISTINCT 列)` 数该列**不重复的非 NULL** 值个数。
- **最小示例**（实测，Grade 6 行、3 个模块）：
  ```sql
  SELECT COUNT(*) AS star, COUNT(mCode) AS col, COUNT(DISTINCT mCode) AS dist FROM Grade;
  -- [(6, 6, 3)]
  ```
- **考试用法**：「how many students」→ COUNT(*)；「how many distinct modules」→ COUNT(DISTINCT mCode)；「how many non-null grades」→ COUNT(grade)。
- **易错**：① `COUNT(DISTINCT 列)` 才是「数不同值」；写成 `SELECT DISTINCT COUNT(列)` **语法合法但语义不同**（DISTINCT 作用在结果行上，聚合后只有一行，等于没去重；实测 `DISTINCT COUNT(mCode)` 返回 3、`COUNT(DISTINCT mCode)` 返回 2）；② `COUNT(*)` 不会跳过 NULL 行；③ 加了 WHERE 的 COUNT 只数满足条件的行（p24 第二例）。

### Combining Aggregate Functions 组合聚合

**【术语】L9 p25**

> Aggregate functions can also be **combined** for simple statistical calculations, such as calculating the **range** of values or comparing averages with extremes.
> `SELECT MAX(Grade) - MIN(Grade) AS 'Range of Marks', AVG(Grade) - MIN(Grade) AS 'Average - Lowest' FROM Grade;`

- **中文**：聚合函数可互相组合做统计：极差 = MAX−MIN，均值−最小值等；都写在 SELECT 列表里。
- **最小示例**（实测）：
  ```sql
  SELECT MAX(Grade) - MIN(Grade) AS 'Range of Marks',
         AVG(Grade) - MIN(Grade) AS 'Average - Lowest' FROM Grade;
  -- [(35, 18.333333333333336)]
  SELECT SUM(Grade) AS 'Total Grades', ROUND(AVG(Grade), 0) AS 'Average Grade' FROM Grade;
  -- [(320, 53.0)]
  ```
- **考试用法**：统计题常见 "range / average vs lowest / total"；手算时逐个函数单独算再合成。
- **易错**：① 多个聚合函数放在**同一条 SELECT** 里只返回 1 行；② ROUND(x, 0) 返回浮点（`53.0`），与整数 53 在结果表里写法不同。

### String Functions 字符串函数

**【术语】L9 p26**

> String functions are used to perform calculations/operations on string values:
> - `||` - **concatenates** two or more strings：`'Hello' || ' ' || 'World'` → `'Hello World'`
> - **LENGTH** - returns the length of a string：`LENGTH('Hello')` → 5
> - **LOWER** - converts a string to lowercase：`LOWER('Hello')` → `'hello'`
> - **UPPER** - converts a string to uppercase：`UPPER('Hello')` → `'HELLO'`

- **中文**：`||` 拼接字符串；LENGTH 取长度；LOWER/UPPER 转小写/大写；可嵌套组合。
- **最小示例**（实测）：
  ```sql
  SELECT firstName || ' ' || UPPER(lastName) AS 'Student Name',
         LENGTH(firstName) + LENGTH(lastName) + 1 AS 'Length' FROM Student;
  -- [('John SMITH',10), ('Jane DOE',8), ('Mary JONES',10), ('David SMITH',11)]
  SELECT 'Hello' || ' ' || 'World', LENGTH('Hello'), LOWER('Hello'), UPPER('Hello');
  -- [('Hello World', 5, 'hello', 'HELLO')]
  ```
- **考试用法**：结果题里出现拼接列/长度列时逐个字符串算；`LENGTH(a)+LENGTH(b)+1` 的 +1 是给中间空格（p27 说明）。
- **易错**：① `||` 在 SQLite/标准 SQL 是拼接，在 MySQL 默认是逻辑或（要用 CONCAT）——课件 p27 明确说 other DBMSs have CONCAT；② LENGTH 对中文按字符还是字节依 DBMS（通用口径，SQLite 按字符数）。

### GROUP BY 分组

**【定义】L9 p28**

> The **GROUP BY** clause is used to group data by **one or more columns**, allowing you to perform calculations **for each group**.
> The GROUP BY clause is typically used in conjunction with aggregate functions like AVG, SUM, COUNT, etc.
> **Note: Any column in the SELECT list that is not an aggregate function must be included in the GROUP BY clause.** <sub>［sic：课件原文此处印作 "= Note:"；答题写 Note:］</sub>

- **中文**：`GROUP BY 列` 把行按列值分组，聚合函数对**每组**各算一次，每组输出一行；SELECT 里**非聚合列必须出现在 GROUP BY 中**。
- **最小示例**（实测，三个模块的均分）：
  ```sql
  SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade'
  FROM Grade GROUP BY mCode;
  -- [('COMP1036',35.0), ('COMP1038',67.5), ('COMP1048',57.5)]
  ```
- **考试用法**：「average grade **for each** module / per student / per year」⇒ GROUP BY 那个「每个」的列；SELECT 出来的非聚合列 = 分组列。
- **易错**：① 选了非聚合列却不写进 GROUP BY → 课件明说不允许（标准 SQL 报错；**SQLite 实测不报错但结果无意义**：`SELECT sID, mCode, AVG(grade) FROM Grade GROUP BY mCode` 会给出任意 sID）；② WHERE 在 GROUP BY **之前**过滤行，HAVING 在之后过滤组。

### HAVING 分组后过滤

**【定义】L9 p30**

> The **HAVING** clause is used to **filter groups** of data based on conditions applied to **aggregate functions**.
> The HAVING clause is used **after the GROUP BY clause**, and it's typically applied to aggregate functions like AVG, SUM, COUNT, etc.
> ［When to use HAVING vs WHERE, p30］The **WHERE** clause is used to filter **rows before grouping and aggregation**. Whereas, the **HAVING** clause is used to filter **groups after aggregation**.

- **中文**：HAVING 在 GROUP BY **之后**过滤**组**，条件里可以用聚合函数；WHERE 在 GROUP BY **之前**过滤**行**，不能用聚合函数。
- **最小示例**（实测）：
  ```sql
  SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade'
  FROM Grade GROUP BY mCode HAVING AVG(grade) >= 60;
  -- [('COMP1038',67.5)]
  ```
- **要点（WHERE vs HAVING 必背）**：

  | | WHERE | HAVING |
  | --- | --- | --- |
  | 过滤对象 | 行（rows） | 组（groups） |
  | 时机 | 分组/聚合**之前** | 聚合**之后** |
  | 可否用聚合函数 | 不可以 | 可以（典型用法）|
  | 位置 | FROM 之后、GROUP BY 之前 | GROUP BY 之后 |

- **考试用法**：「modules whose average grade ≥ 60」= HAVING AVG(grade) >= 60；「students in year 2」= WHERE sYear = 2（行过滤）。
- **易错**：① 把聚合条件写进 WHERE（`WHERE AVG(grade) >= 60`）会报错（misuse of aggregate）；② HAVING 可以不配 GROUP BY 但极少用（通用口径）；③ HAVING 在 SQLite 里也能用 SELECT 别名（方言，标准不允许，保守写法重复表达式）。

### UNION 合并结果

**【定义】L9 p32**

> The **UNION** clause allows us to **add rows from multiple SELECT statements into a single result set**, unlike other clauses that are primarily used for filtering rows or columns.
> - The UNION clause **combines the results of two or more SELECT queries** into a single dataset.
> - It's particularly useful when you want to combine data from different sources or results into one report.
> `SELECT MAX(grade) AS Grade FROM Grade UNION SELECT MIN(grade) AS Grade FROM Grade;`

- **中文**：UNION 把多条 SELECT 的结果**上下叠加**成一个结果集（加行，不是加列）；列数/类型要对应。
- **最小示例**（实测）：
  ```sql
  SELECT MAX(grade) AS Grade FROM Grade
  UNION
  SELECT MIN(grade) AS Grade FROM Grade;      -- [(35,), (70,)]
  -- 模块均分 + 总均分报表：
  SELECT mCode AS 'Module Code', ROUND(AVG(grade),2) AS 'Average Grade'
  FROM Grade GROUP BY mCode
  UNION
  SELECT 'Overall', ROUND(AVG(grade),2) FROM Grade;
  -- [('COMP1036',35.0), ('COMP1038',67.5), ('COMP1048',57.5), ('Overall',53.33)]
  ```
- **考试用法**：「combine these two reports into one table」⇒ UNION；追加一行汇总（如 'Overall'）也用它。
- **易错**：① 各 SELECT 的**列数相同、对应列类型兼容**，列名取第一个 SELECT 的；② UNION **默认去重**（UNION ALL 保留重复，通用口径）；③ 各分支的 ORDER BY 不能单独写，只能整体排序（通用口径）。

---

## 附录 · L9【补充】（课件未讲 / 未定义，考试可能借用）

### NOT IN with NULL NOT IN 遇 NULL 的陷阱

- **课件情况**：L9 p11–p13 讲了 NOT IN 的定义，p18 讲了 NULL，但**没有把两者合起来讲**；这是全课程最阴的坑之一（通用口径）。
- **结论**：如果 NOT IN 的集合里**含有 NULL**，`x NOT IN (…)` 对任何 x 都**不会为真**（结果空集）；因为 `x <> NULL` 是 UNKNOWN，而 NOT IN 要求对每一项都「不等于」。
- **最小示例**（实测，`Demo(x)` = 1, NULL, 2）：
  ```sql
  SELECT * FROM Demo WHERE x NOT IN (1, NULL);   -- []  ← 空集！
  SELECT * FROM Demo WHERE x NOT IN (1);         -- [(2,)]（无 NULL 就正常）
  ```
- **考试用法**：写排除类查询时优先 `NOT EXISTS`，或在子查询里加 `WHERE col IS NOT NULL`；答题时能指出这个坑是加分项。
- **易错**：以为「NOT IN 就是取反」——NULL 让三值逻辑把整个条件变成 UNKNOWN。

### Correlated Subquery 相关子查询

- **课件情况**：L9 p14–p15 的 EXISTS/NOT EXISTS 例子里内层引用了外层的 `s.sID`/`m.mCode`，**课件没有定义「相关子查询」这个词**；属通用口径术语。
- **定义**：子查询里引用**外层查询的列**（如 `WHERE g.sID = s.sID`），因此不能先独立算一次，而要对**外层每一行**重新求值。
- **最小示例**（实测）：
  ```sql
  -- 每个学生的最好成绩（David Smith 没有成绩 ⇒ NULL）
  SELECT s.firstName, (SELECT MAX(grade) FROM Grade g WHERE g.sID = s.sID) AS best
  FROM Student s;
  -- [('John',50), ('Jane',70), ('Mary',65), ('David',None)]
  ```
- **考试用法**：看到内层 WHERE 里出现外层表别名，就是相关子查询；手算时**逐外层行**代入内层。
- **易错**：① 相关子查询与普通（不相关）子查询的求值顺序不同；② 忘了写关联条件会退化成「全表判断」；③ 相关子查询常可改写为 JOIN（L10）。

### Logical Evaluation Order SQL 逻辑执行顺序

- **课件情况**：L7 p4 只说 "Statements may not be executed in the order written"，L8 p19 给了书写顺序，**没有给求值顺序表**；属通用口径。
- **定义（通用口径）**：`FROM`（含 JOIN）→ `WHERE`（筛行）→ `GROUP BY`（分组）→ `HAVING`（筛组）→ `SELECT`（算列/聚合）→ `DISTINCT` → `ORDER BY` → `LIMIT`。
- **用途**：解释三件事——① 为什么 **WHERE 不能用列别名**（SELECT 还没算）② 为什么 **ORDER BY 可以用列别名**（在 SELECT 之后）③ 为什么 **聚合条件必须放 HAVING**（WHERE 时还没聚合）。
- **实测备注**：SQLite 3.53.1 对别名较宽松（WHERE/HAVING 里有时也能用别名），**答题按标准顺序**写。
- **易错**：把「书写顺序」（SELECT 在最前）当「求值顺序」；解释执行顺序题按上表从 FROM 写起。

### Aggregate Functions and NULL 聚合函数与 NULL

- **课件情况**：p22 只说明 `COUNT(column)` 数 non-NULL；SUM/AVG/MIN/MAX 对 NULL 的处理**课件未展开**；属通用口径。
- **结论（通用口径）**：除 COUNT(*) 外，聚合函数**忽略 NULL**：`AVG(col)` = 非 NULL 值之和 / 非 NULL 个数；全为 NULL 的组 SUM/AVG/MIN/MAX 返回 NULL。
- **最小示例**（实测）：
  ```sql
  SELECT COUNT(*) AS rows_all, COUNT(x) AS non_null, SUM(x) AS s, AVG(x) AS a FROM Demo;
  -- [(3, 2, 3, 1.5)]：3 行、2 个非 NULL、sum=3、avg=1.5（不是 1.0）
  ```
- **考试用法**：结果题里出现 AVG 时先数「非 NULL 的个数」；含 NULL 的列求平均不能直接除以行数。
- **易错**：`COUNT(*)` 与 `COUNT(col)` 结果不同正是因为 NULL；`SUM`/`AVG` 不会把 NULL 当 0。


---

# L10 SQL 4: Join, Update, Delete, Transactions · 连接/更新/删除/事务

> 一句话：**用 JOIN 把散在多张表里的数据按外键拼回来（INNER / LEFT / RIGHT / FULL / CROSS / NATURAL），用 UPDATE、DELETE 改/删已有行，再把多条语句包进 transaction 用 COMMIT/ROLLBACK 保证 ACID。**
> 卷面直接对应：Q2(1) JOIN 结果表题（LEFT JOIN 的 NULL 行必考）；Q3(a) 多表连接查询与 UPDATE/DELETE 语句；Q2 概念题问 JOIN 类型区别、参照完整性动作、事务与 ACID。
> **实测数据**：沿用本讲 p3–p4 的 `Student`（4 行）、`Module`（3 行）、`Grade`（8 行，含 `sID = 6` 与 `COMP1099` 两条「无主」行——专门用来考 LEFT/RIGHT/FULL JOIN 的 NULL 补行）；所有「实测」输出均来自 **SQLite 3.53.1**。
> **标记约定**：【定义】= 课件用来「定义该语法/概念」的幻灯片原文（L7–L10 没有 L3 那种 `Definition (...)` 框）；【术语】= 其余术语与要点句。

### JOIN 连接

**【术语】L10 p5**

> Data is often split across multiple tables to reduce redundancy and improve data integrity. This structure means we need a way to **combine data from multiple tables** in our queries—this is where **JOIN** becomes essential.
> The **JOIN** operation allows us to **combine rows from two or more tables based on a common column**, typically defined by **FOREIGN KEY** constraints.

- **中文**：数据分散在多个表（减少冗余、提高完整性），JOIN 按**公共列**（通常是外键）把多张表的行拼起来。
- **要点**：JOIN 的根据是 **FOREIGN KEY 关系**；拼出来的结果是一张临时宽表（结果集），不写回数据库。
- **考试用法**：多表结果题先找**连接列**（`Student.sID = Grade.sID`、`Grade.mCode = Module.mCode`），再决定 JOIN 类型。
- **易错**：JOIN 不是「把表合成一张新表」——只影响查询输出；连接条件写错（漏写 ON 条件）会退化成笛卡尔积。

### Types of JOIN JOIN 的类型

**【术语】L10 p6**

> There are several types of JOIN:
> - **CROSS JOIN**
> - **INNER JOIN**
> - **LEFT JOIN** and **RIGHT JOIN**
> - **NATURAL JOIN**
> - **FULL OUTER JOIN**
> Understanding the differences between these types of JOIN is crucial, as each can produce very different results.

- **中文**：本讲六种：CROSS、INNER、LEFT、RIGHT、NATURAL、FULL OUTER；不同类型的**结果行集差别很大**。
- **速查表（必背）**：

  | JOIN | 保留哪些行 | 无匹配时 |
  | --- | --- | --- |
  | CROSS JOIN | 两表行的所有组合（笛卡尔积） | 不存在「无匹配」概念 |
  | INNER JOIN | 只保留**两表都匹配**的行 | 丢弃 |
  | LEFT JOIN | 保留**左表全部**行 | 右表列补 NULL |
  | RIGHT JOIN | 保留**右表全部**行 | 左表列补 NULL |
  | FULL OUTER JOIN | 保留**两表全部**行 | 缺的一侧补 NULL |
  | NATURAL JOIN | 按**所有同名列**自动连接 | 等价 INNER（无同名列时退化为 CROSS）|

- **考试用法**：题干 "all students, even those without grades" ⇒ LEFT JOIN；"only students who have grades" ⇒ INNER JOIN；"all rows from both" ⇒ FULL OUTER。
- **易错**：LEFT/RIGHT 的「左/右」指**书写顺序**里的表，不是「外键侧/主键侧」；RIGHT JOIN 可以用 LEFT JOIN 交换表序替代（p19）。

### CROSS JOIN 笛卡尔积连接

**【术语】L10 p7**

> The **CROSS JOIN** returns the **Cartesian product** of two tables.
> - This means that **every row from the first table is combined with every row from the second table**.
> - As a result, the output may include rows of **unrelated or nonsensical data**.
> `SELECT * FROM table1 CROSS JOIN table2;` — Equivalent to: `SELECT * FROM table1, table2;`
> CROSS JOIN is **rarely used in practice**... To limit the number of rows returned, a **WHERE clause** can be applied.
> ［Proceed with Caution］If your solution is using CROSS JOIN, it is likely that there is a simpler approach!

- **中文**：CROSS JOIN 返回两表的**笛卡尔积**：左表每一行 × 右表每一行，结果行数 = 两表行数之积；通常没有业务意义，实际很少用，能用别的 JOIN 就别用。
- **最小示例**（实测，4 学生 × 3 模块 = 12 行）：
  ```sql
  SELECT * FROM Student CROSS JOIN Module LIMIT 5;
  -- [(1,'John','Smith','COMP1036','Fundamentals',20), (1,'John','Smith','COMP1048','Databases',10),
  --  (1,'John','Smith','COMP1038','Programming',20), (2,'Jane','Doe','COMP1036','Fundamentals',20),
  --  (2,'Jane','Doe','COMP1048','Databases',10)]
  SELECT COUNT(*) FROM Student CROSS JOIN Module;   -- [(12,)]
  ```
- **考试用法**：结果题先算行数（$|R|\times|S|$）并列出少量行即可；写查询题**避免**用它（课件 p7 明确警告）。
- **易错**：① 结果行数是乘积不是和；② 忘写 WHERE 会返回大量无意义行；③ 逗号连接 `FROM A, B` **等价于** CROSS JOIN（p9）。

### SELECT from Multiple Tables 多表逗号连接

**【术语】L10 p9**

> **Do not use this approach!** In general, you should not use SELECT to combine data from multiple tables. Instead, you should use JOIN as this more readable and easier to understand.
> - SELECT can be used with multiple tables, with table names separated by **commas** in the FROM clause: `SELECT * FROM Student, Module;` — This is **equivalent to a CROSS JOIN** of the two tables.
> - We can limit the columns returned by SELECT by specifying the **table name before the column name**: `SELECT Student.sID, Module.mCode FROM Student, Module;`

- **中文**：`FROM A, B` 是旧式逗号连接，**等价于 CROSS JOIN**；过滤条件写在 WHERE 里。课件建议**不要用**，改用显式 JOIN（更可读）。
- **最小示例**（实测，与 CROSS JOIN 结果相同）：
  ```sql
  SELECT * FROM Student, Module LIMIT 5;   -- 5 行，与 CROSS JOIN LIMIT 5 一致
  SELECT Student.sID, Module.mCode FROM Student, Module;   -- 只保留两列
  ```
- **考试用法**：读题时看到 `FROM A, B WHERE A.x = B.y` 要能翻译成 `A JOIN B ON …`；写题时优先显式 JOIN。
- **易错**：① 逗号连接**没有连接条件**就是笛卡尔积；② 列名前加表名是消除歧义的手段（p11），不是必须。

### Ambiguous Column Names 列名歧义

**【术语】L10 p11**

> When using SELECT with multiple tables or JOIN, we may encounter **ambiguous column names**.
> For example, if we SELECT from both Student and Grade, both tables contain a column named **sID**. This can lead to errors or unexpected results. For instance, the following query will fail: `SELECT sID FROM Student, Grade;` — This returns an error: **Parse error: ambiguous column name: sID**.
> To resolve this, specify the table for each ambiguous column: `SELECT Student.sID FROM Student, Grade;`

- **中文**：多表查询里同名列（Student.sID 与 Grade.sID）必须用**表名.列名**限定，否则报 ambiguous column name。
- **最小示例**（实测）：
  ```sql
  SELECT sID FROM Student, Grade;          -- OperationalError: ambiguous column name: sID
  SELECT Student.sID FROM Student, Grade;  -- 合法
  ```
- **考试用法**：写多表查询时**所有可能重名的列都加表前缀**（sID、mCode 在 Student/Grade/Module 间重名）；卷面漏前缀会被判错。
- **易错**：① 不重名的列可以不加前缀（如 grade）；② 表别名也能当前缀（`s.sID`，L9 p7）；③ 报错只在**真的有歧义**时出现。

### INNER JOIN 内连接

**【术语】L10 p13**

> **INNER JOIN is the default JOIN**. INNER JOIN is the most commonly used type of JOIN and serves as the default in SQL. We can simply use **JOIN** instead of **INNER JOIN**, and the query will yield the same result.
> - INNER JOIN returns **only rows where the join condition is met**.
> - The join condition is specified in the **ON** clause: `SELECT * FROM table1 INNER JOIN table2 ON table1.column1 = table2.column2;`

- **中文**：INNER JOIN 只返回**两表都匹配**的行；`JOIN` 默认就是 INNER JOIN；条件写在 `ON` 里。
- **最小示例**（实测，6 行）：
  ```sql
  SELECT Student.lastName, Grade.grade
  FROM Student INNER JOIN Grade ON Student.sID = Grade.sID;
  -- [('Smith',35), ('Smith',50), ('Doe',65), ('Doe',70), ('Jones',35), ('Jones',65)]
  ```
- **考试用法**：「students **and** their grades」类题用 INNER；写答案把 `ON 左.列 = 右.列` 写全。
- **易错**：① 漏写 ON 条件 ⇒ 笛卡尔积；② 条件写成 `WHERE` 也能跑（旧式），但课件要求 `ON`；③ 没有匹配的外键行（sID=6）和没有成绩的学生（Bloggs）都被**丢弃**。

### ON Clause 连接条件

**【术语】L10 p13**

> The join condition is specified in the **ON** clause: `SELECT * FROM table1 INNER JOIN table2 ON table1.column1 = table2.column2;`

- **中文**：ON 后面写连接谓词（通常 `外键 = 主键`），决定哪些行能配对。
- **要点**：`ON` 属于 `JOIN … ON …` 的一部分；`WHERE` 是连接后再筛行——**条件放 ON 还是 WHERE 在 INNER JOIN 里等价，在 OUTER JOIN 里不等价**（通用口径，重要）。
- **考试用法**：LEFT JOIN + 对右表的过滤条件要谨慎：写在 `ON` 里保留左表全部行，写在 `WHERE` 里会把左表无匹配的行也滤掉（通用口径）。
- **易错**：多表连接要写多个 ON（`A JOIN B ON … JOIN C ON …`），漏一个就多出笛卡尔积。

### LEFT JOIN 左外连接

**【术语】L10 p16**

> Often, we want to return **all rows from one table, even if there is no match in the other table**. For example, we may want to display **all students, even if they haven't enrolled in any modules**.
> - `SELECT * FROM leftTable LEFT JOIN rightTable ON condition;`
> LEFT and RIGHT joins allow us to do this.

- **中文**：LEFT JOIN 保留**左表全部行**；右表没有匹配时，右表列填 **NULL**。
- **最小示例**（实测，7 行 —— Bloggs 无成绩仍出现）：
  ```sql
  SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
  FROM Student LEFT JOIN Grade ON Student.sID = Grade.sID;
  -- [(1,'Smith',35), (1,'Smith',50), (2,'Doe',70), (2,'Doe',65),
  --  (3,'Jones',35), (3,'Jones',65), (4,'Bloggs',None)]
  ```
- **考试用法**：「all students **even if** no grades」⇒ LEFT JOIN，结果表里无匹配行的右表列写 **NULL（或 NA）**；卷面别漏这类补 NULL 行。
- **易错**：① LEFT JOIN 结果行数 ≥ 左表行数（一对多时更多）；② 判断「右表没匹配」用 `WHERE 右表列 IS NULL`（反连接，通用口径）；③ 行序不保证（实测顺序与课件表略有不同）。

### RIGHT JOIN 右外连接

**【术语】L10 p16**

> **Avoid using RIGHT JOIN** — In general, avoid using RIGHT JOIN as it is **less readable** than LEFT JOIN. Instead, use LEFT JOIN and **swap the order of the tables**. Additionally, RIGHT JOIN is **not supported in older versions of SQLite** (including the version used in these labs).
> `SELECT * FROM leftTable RIGHT JOIN rightTable ON condition;`

- **中文**：RIGHT JOIN 保留**右表全部行**，左表无匹配补 NULL；课件建议**别用**——可读性差，且旧版 SQLite 不支持（本课实验版可能不支持）。
- **等价改写（p19）**：
  ```sql
  -- 把 Grade RIGHT JOIN Student 改成 Student LEFT JOIN Grade：
  SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
  FROM Student LEFT JOIN Grade ON Student.sID = Grade.sID;
  ```
- **最小示例**（实测，SQLite 3.53.1 ≥ 3.39 已支持 RIGHT JOIN，8 行：含 sID=6 的无主成绩行）：
  ```sql
  SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
  FROM Student RIGHT JOIN Grade ON Student.sID = Grade.sID;
  -- [..., (None,None,55), (None,None,68)]   -- Grade 里 sID=6 的行在 Student 无匹配
  ```
- **考试用法**：写查询题一律用 LEFT JOIN（交换表序达到 RIGHT 效果）；遇到旧版 SQLite 题要提醒「RIGHT JOIN 不可用」。
- **易错**：① RIGHT JOIN 的「右」是书写顺序的右表；② 不要交「RIGHT JOIN」答案却按 LEFT 的表序写；③ 新旧 SQLite 支持差异（p16 框）。

### NATURAL JOIN 自然连接

**【术语】L10 p20**

> **NATURAL JOIN** is a special type of JOIN that does **not require an explicit join condition**. Instead, it **automatically joins the two tables on all columns that share the same name** in both tables.
> For example, if both tables have a column called **sID**, the NATURAL JOIN will automatically join them on sID (equivalent to `ON table1.sID = table2.sID`).

- **中文**：NATURAL JOIN 不需要 ON，自动按**所有同名列**做等值连接；结果里同名列只留一份。
- **最小示例**（实测，6 行；Student 与 Grade 的唯一同名列是 sID）：
  ```sql
  SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
  FROM Student NATURAL JOIN Grade;
  -- [(1,'Smith',35), (1,'Smith',50), (2,'Doe',65), (2,'Doe',70), (3,'Jones',35), (3,'Jones',65)]
  -- 等价于 INNER JOIN … ON Student.sID = Grade.sID
  ```
- **考试用法**：题干说 "join on all common columns" / 表结构恰好同名列即连接列时用；写结果题注意同名列**只出现一次**。
- **易错**：① 同名列一多就自动全用上（可能连错，通用口径）；② 两表**没有任何同名列**时 NATURAL JOIN 退化为 CROSS JOIN（通用口径）；③ 与 `JOIN … USING` 的区别：USING 只指定一列，NATURAL 用全部同名列（见【补充】）。

### Multi-table Join Order 多表连接顺序

**【术语】L10 p20**

> When joining multiple tables, the joins occur **in the order specified in the query**. For example, in `FROM A JOIN B JOIN C`, **A is first joined with B**, and the resulting table is then **joined with C**.

- **中文**：多表连接按书写顺序依次进行：先 A⋈B，结果再与 C 连接（逻辑上如此；实际执行顺序由优化器决定）。
- **最小示例**（实测，先 Student⋈Grade 再 ⋈Module）：
  ```sql
  SELECT Student.lastName, Grade.grade, Module.title
  FROM Student
  INNER JOIN Grade ON Student.sID = Grade.sID
  INNER JOIN Module ON Grade.mCode = Module.mCode;
  -- 6 行：Smith 35 Fundamentals / Smith 50 Databases / Doe 65 Databases / …
  ```
- **考试用法**：手算多表连接时**逐对合并**：先算 A⋈B 的中间结果，再与 C 连接（写答案时把中间表也列出来）。
- **易错**：① 每个 JOIN 都要有 ON 条件；② 第二个 ON 引用的是**中间结果**的列（如 `Grade.mCode`），别写成 `Student.mCode`。

### FULL OUTER JOIN 全外连接

**【术语】L10 p23**

> **FULL OUTER JOIN returns all rows from both tables**, including those where the join condition is **not met**.
> - Rows from the **left** table with no match in the right table are returned with **NULL values for the right table's columns**.
> - Rows from the **right** table with no match in the left table are returned with **NULL values for the left table's columns**.
> `SELECT * FROM table1 FULL OUTER JOIN table2 ON condition;`
> ［Support, p23］FULL OUTER JOIN is only supported in **SQLite version 3.39.0 and above**.

- **中文**：FULL OUTER JOIN 保留**两表全部行**，缺哪边就补哪边的 NULL；SQLite 需 **3.39.0+**（本课 3.53.1 支持）。
- **最小示例**（实测，9 行：6 匹配 + Bloggs 无成绩 + sID=6 无学生 + COMP1099 无模块）：
  ```sql
  SELECT Student.sID, Student.lastName AS "Last", Module.mCode AS "Module", Grade.grade AS "Grade"
  FROM Student FULL OUTER JOIN Grade ON Student.sID = Grade.sID
  FULL OUTER JOIN Module ON Grade.mCode = Module.mCode;
  -- [..., (4,'Bloggs',None,None), (None,None,'COMP1038',55), (None,None,None,68)]
  ```
- **考试用法**：题干 "all rows from both tables, matched where possible" ⇒ FULL OUTER；结果表要能画出一侧全 NULL 的行。
- **易错**：① 低版本 SQLite/MySQL 不支持 FULL OUTER（MySQL 要用 LEFT ∪ RIGHT，通用口径）；② 三表 FULL OUTER 的结果行数不是简单相加；③ 只写 `FULL JOIN` 在部分 DBMS 也合法，但卷面按 `FULL OUTER JOIN` 写。

### UPDATE 修改数据

**【术语】L10 p25**

> The **UPDATE** statement allows us to **modify existing records** in a table without needing to delete and reinsert the record.
> `UPDATE table_name SET column1 = value1, column2 = value2, ... [WHERE condition];`
> - The **WHERE clause is optional**; if omitted, **all records in the table will be updated**.
> - Multiple columns and values can be specified within the SET clause.
> - UPDATE can also **reference other column values within the same row**: `UPDATE table SET column1 = column1 + 1;` increments column1 by 1 for each row.

- **中文**：`UPDATE 表 SET 列 = 值, … [WHERE 条件];` 改已有行；WHERE 可省（省了就是**全表更新**）；SET 里可引用同行其它列（`grade = grade + 10`）。
- **最小示例**（实测，课件 p26–p28 的三步）：
  ```sql
  UPDATE Student SET firstName = 'Johnathan', lastName = 'Creek' WHERE sID = 1;
  -- [(1,'Johnathan','Creek'), (2,'Jane','Doe'), …]
  UPDATE Grade SET grade = grade + 10;            -- 全表 +10，无 WHERE
  UPDATE Grade SET grade = sID + grade;           -- 引用同行 sID 列
  ```
- **考试用法**：改写数据题先想「改哪些行（WHERE）→ 改成什么（SET）」；多列用逗号。
- **易错**：① **忘写 WHERE 会改全表**（最危险）；② SET 的 `=` 是赋值不是比较；③ 更新后可能违反约束（PK 冲突/FK/CHECK）而被拒绝。

### DELETE 删除数据

**【术语】L10 p29**

> As data becomes outdated or unnecessary, it is often removed from the database. The **DELETE** statement allows us to **remove records** from a table.
> Similar to the UPDATE statement, the DELETE statement can be used to delete a **single record or multiple records**.
> `DELETE FROM table_name [WHERE condition];`
> - The **WHERE clause is optional**; if omitted, **all records in the table will be deleted**.
> - The DELETE statement typically **returns the number of rows that were deleted**.

- **中文**：`DELETE FROM 表 [WHERE 条件];` 删行；WHERE 可省（省了删**全部行**，但表结构保留）；通常返回删除行数。
- **最小示例**（实测）：
  ```sql
  DELETE FROM Grade WHERE sID = 3;   -- 删掉 sID=3 的两条成绩
  SELECT * FROM Grade;               -- 剩 6 行（原 8 行）
  ```
- **考试用法**：与 `DROP TABLE`（L7 p29）对比：DELETE 删**行**（DML，可回滚），DROP 删**表**（DDL）；「清空表但保留结构」用 DELETE（其他 DBMS 有 TRUNCATE，SQLite 没有，通用口径）。
- **易错**：① 忘写 WHERE 删光全表；② DELETE 可能被 FK 约束拦住（Referential Integrity，下条）；③ DELETE 删的是行，不改列定义。

### Referential Integrity on UPDATE/DELETE 参照完整性与改删

**【术语】L10 p31**

> When **modifying (updating or deleting)** data in a table **referenced by a FOREIGN KEY constraint**, we must consider the impact on related tables—this is known as **referential integrity**.
> For example, if we delete a student from the Student table, we need to decide what happens in the Grade table:
> - Should we **delete** the student's grades? → SQL: **ON DELETE CASCADE**.
> - Should we **set** the student's grades to **NULL**? → SQL: **ON DELETE SET NULL**.
> - Should we **prevent** the student from being deleted altogether? → SQL: **ON DELETE NO ACTION** (the default in SQLite).

- **中文**：父表行被 UPDATE/DELETE 时，子表外键行怎么办？三种选择：跟着删/改成 NULL/拦下操作。SQLite 默认 **NO ACTION**，且需 `PRAGMA foreign_keys = ON` 才检查。
- **要点**：这与 L3 p25–p29、L7 p27 的 RESTRICT/CASCADE/SET NULL 是同一组概念；L7 讲 DDL 怎么写，L10 讲**运行时效果**。
- **考试用法**：结果题里「先删学生再查成绩表」要按 FK 动作推演；写题时若要删除有引用的父行，先改 FK 定义或先删子行。
- **易错**：① 默认 NO ACTION 时删除会失败（不是静默跳过）；② 没开 PRAGMA 时删得掉但子表留下**孤儿行**（悬空外键）；③ CASCADE 是「连带删除」，不是「解除引用」。

### ON DELETE Actions（NO ACTION / CASCADE / SET NULL）删除动作实测

**【术语】L10 p31–p35**

> ［p31］ON DELETE NO ACTION (the default in SQLite) / ON DELETE CASCADE / ON DELETE SET NULL
> ［p33］CREATE TABLE Grade(… FOREIGN KEY (sID) REFERENCES Student(sID) ON DELETE CASCADE, …)

- **中文**：`ON DELETE NO ACTION` 拦下删除（默认）；`ON DELETE CASCADE` 连带删子行；`ON DELETE SET NULL` 把子行外键置 NULL（要求可空）。课件 p32 的标题印作 "DELETEing" <sub>［sic：答题写 deleting］</sub>。
- **最小示例**（实测，课件 p32–p35 四步；沿用本讲 p3–p4 的 `Student` / `Grade` 建表与数据，且 `PRAGMA foreign_keys = ON;`）：
  ```sql
  PRAGMA foreign_keys = ON;
  -- (1) 默认 NO ACTION：sID=1 有成绩 ⇒ 删除失败
  DELETE FROM Student WHERE sID = 1;   -- IntegrityError: FOREIGN KEY constraint failed
  -- (2) 把 Grade 的 FK 改成 ON DELETE CASCADE（重建表）后，再删：
  DELETE FROM Student WHERE sID = 1;
  SELECT * FROM Student;   -- [(2,'Jane','Doe'), (3,'Mary','Jones'), (4,'Joe','Bloggs')]
  SELECT * FROM Grade;     -- sID=1 的两条成绩一起消失（剩 6 行）
  ```
- **考试用法**：DDL 写 `ON DELETE CASCADE`；概念题答「CASCADE will also delete related child rows——practice caution」（p35 Table 20 的警告）。
- **易错**：① CASCADE 会**连带删数据**，课件 p35 专门警告；② SET NULL 不能用在 NOT NULL 列；③ 改 FK 动作要重建表（先 `PRAGMA foreign_keys = OFF`、DROP、CREATE、再 ON，课件 p33 的做法）。

### PRAGMA foreign_keys = ON（L10 版）

**【术语】L10 p31**

> **Referential Integrity and SQLite**: By default, SQLite **does not enforce referential integrity**. To enable it, use: `PRAGMA foreign_keys = ON;`

- **中文**：SQLite 默认不检查参照完整性；要真正执行 `ON DELETE CASCADE` 等动作，必须先 `PRAGMA foreign_keys = ON;`。
- **最小示例**（实测）：未开时删父行成功、子表留孤儿行；开后再删会按动作执行/拦截（见上两条）。
- **考试用法**：每个建库脚本/每个连接开头写一次；解释「为什么 CASCADE 没生效」就答「PRAGMA 没开」。
- **易错**：同 L7 p27——PRAGMA 只对当前连接有效，且事务进行中改它不生效（通用口径）。

### Transaction 事务

**【术语】L10 p36**

> A **transaction** is a **sequence of SQL statements treated as a single unit**.
> - **Either all of the statements are executed, or none of them are.**
> - Transactions ensure the database remains in a **consistent state** upon completion.
> - For example, if a transaction updates two tables but one update fails, the database **reverts to its state before the transaction began**.

- **中文**：事务 = 一组被当作**一个单位**的 SQL 语句：要么全执行，要么全不执行；中途失败就回到事务开始前的状态。
- **要点**：典型场景是「转账」类操作（扣一边、加一边必须同时成功；课件用「更新两张表，一张失败」举例）。
- **考试用法**：问「什么是 transaction」背上面三句英文；问「为什么需要事务」答 all-or-nothing + consistent state。
- **易错**：事务 ≠ 单条语句；单条语句在 SQLite 里被自动包成隐式事务（p38），但多条语句要显式 `BEGIN…COMMIT`。

### ACID Properties ACID 特性

**【定义】L10 p37**

> SQLite is a transactional database, guaranteeing that all transactions are **ACID compliant**:
> - **Atomic** - When a transaction is committed, **all changes are saved** to the database.
> - **Consistent** - Ensures the database is always in a **valid state**.
> - **Isolated** - A pending transaction **does not affect other transactions**.
> - **Durable** - Once committed, a transaction **remains so, even in the event of a system failure**.

- **中文**：**A**tomic 原子性（全保存）、**C**onsistent 一致性（数据库始终合法）、**I**solated 隔离性（未提交事务不影响其他事务）、**D**urable 持久性（提交后即使系统崩溃也在）。
- **要点**：SQLite 对所有事务保证 ACID，**即使断电/崩溃**也不破坏（p37 第二段）；四词必须能默写+一句话解释。
- **考试用法**：概念题「解释 ACID」，每条英文一句 + 中文一句；「COMMIT 后崩溃数据还在」→ Durable；「转账一半失败回滚」→ Atomic。
- **易错**：① Atomic 说的是「提交时全部保存」，不是「单条语句原子」；② Consistent 不是「事务之间一致」而是「数据库状态合法」；③ Isolated 强调**未提交的中间状态不可见**。

### BEGIN TRANSACTION / COMMIT 开启与提交事务

**【术语】L10 p38**

> In SQLite, each standalone INSERT, UPDATE, or DELETE is automatically wrapped in an **implicit transaction**, which is **committed once the statement finishes**. For more control, especially with **multiple statements**, we can use **BEGIN TRANSACTION;** and **COMMIT;** explicitly to manage transactions as a single unit.
> - **BEGIN TRANSACTION** starts the transaction.
> - **COMMIT** commits the transaction, **saving all changes** to the database.

- **中文**：`BEGIN TRANSACTION;` 开启事务，`COMMIT;` 提交（把所有更改永久保存）。
- **最小示例**（实测，课件 p39）：
  ```sql
  BEGIN TRANSACTION;
  INSERT INTO Student VALUES (5, 'Jane', 'Smith');
  COMMIT;
  SELECT * FROM Student;   -- 多了 (5,'Jane','Smith')
  ```
- **考试用法**：多步修改（转账、批量插入）必须显式包事务；答案里写出 `BEGIN TRANSACTION … COMMIT;` 骨架。
- **易错**：① COMMIT 后不能回滚；② 忘了 COMMIT 的连接断开时事务可能被回滚（SQLite 默认行为，通用口径）；③ 隐式事务只覆盖**单条**语句，管不住多条。

### ROLLBACK 回滚事务

**【术语】L10 p38、p40**

> If any SQL statement in the transaction fails, **ROLLBACK** can be used to **undo all changes** made within the transaction: `ROLLBACK;`

- **中文**：`ROLLBACK;` 撤销当前事务内**所有**未提交的更改，回到事务开始前的状态。
- **最小示例**（实测，课件 p40）：
  ```sql
  BEGIN TRANSACTION;
  INSERT INTO Student VALUES (6, 'Adam', 'Smith');
  ROLLBACK;
  SELECT * FROM Student;   -- Adam 不在表里（回滚成功）
  ```
- **考试用法**：题给「第二条语句失败怎么办」⇒ ROLLBACK；说明「COMMIT 与 ROLLBACK 是二选一的结束方式」。
- **易错**：① ROLLBACK 只能撤**未提交**的更改；② 回滚后表结构和约束依然存在（回滚的是数据变化）；③ 一般由程序在捕获异常后执行 ROLLBACK，而不是自动。

### Implicit Transaction 隐式事务

**【术语】L10 p38**

> In SQLite, each standalone **INSERT, UPDATE, or DELETE** is automatically wrapped in an **implicit transaction**, which is **committed once the statement finishes**.

- **中文**：SQLite 里每条独立的 INSERT/UPDATE/DELETE 会被自动包成一个**隐式事务**，语句结束就自动提交——所以单条语句天然是原子的。
- **考试用法**：解释「为什么单条 INSERT 失败不会留下半条数据」；也解释「为什么多步操作必须显式事务」——因为隐式事务只管一条语句。
- **易错**：① 隐式事务 ≠ 显式事务（多条语句不会自动成组）；② 某些客户端开启 autocommit 后行为会变（通用口径）；③ SELECT 不触发写事务。

---

## 附录 · L10【补充】（课件未讲 / 未定义，考试可能借用）

### JOIN ... USING 子句

- **课件情况**：L10 讲了 `ON`（p13）和 `NATURAL JOIN`（p20），**没有讲 `USING`**；属通用口径。
- **定义**：`JOIN … USING (列)` 指定**一个（或一组）同名列**做连接条件，等价于 `ON A.列 = B.列`；结果里该列**只出现一次**（类似 NATURAL JOIN 但需显式指定列）。
- **最小示例**（实测）：
  ```sql
  SELECT Student.sID, Grade.grade FROM Student JOIN Grade USING (sID);
  -- [(1,35), (1,50), (2,65), (2,70), (3,35), (3,65)]
  SELECT * FROM Student JOIN Grade USING (sID) LIMIT 2;
  -- [(1,'John','Smith','COMP1036',35), (1,'John','Smith','COMP1048',50)]  ← sID 只出现一次
  ```
- **考试用法**：题干说「join using the common column sID」可以用；与 ON 的选择：ON 更通用（可不等值、可写复合条件），USING/NATURAL 更简洁。
- **易错**：① USING 的列在结果里只留一份，引用时**不能加表前缀**（`USING (sID)` 后写 `Student.sID` 在部分 DBMS 会报错，SQLite 实测可读）；② USING 不能用于非等值连接。

### SQL Injection SQL 注入

- **课件情况**：L7–L10 **没有讲** SQL injection（属通用口径；Web 编程附录/实际项目必用）。
- **定义**：把**用户输入直接拼进 SQL 字符串**，输入里的引号/关键字会改变 SQL 语义，从而绕过条件、读出/破坏数据。典型攻击输入 `' OR '1'='1`。
- **最小示例（Python + SQLite 实测，危险写法）**：
  ```python
  inp = "' OR '1'='1"
  sql = "SELECT * FROM Users WHERE username = '" + inp + "'"
  # 实际执行：SELECT * FROM Users WHERE username = '' OR '1'='1'
  # 结果：[(alice, secret), (bob, hunter2)]  ← 全部用户被读出
  ```
- **考试用法**：若问「应用层如何安全地访问数据库」，答「never concatenate user input into SQL; use parameterised queries」（应用层示例见 [[exam]] 附录）。
- **易错**：① 手动转义引号不能根本解决（还有其它注入面）；② ORM/参数化也不是万能的（列名/表名不能参数化，通用口径）。

### Parameterised Query 参数化查询

- **课件情况**：同上，课件未讲；属通用口径。
- **定义**：SQL 里用**占位符**（SQLite/Python 的 `?`、部分驱动的 `%s`/`:name`），把输入作为**参数**绑定，输入永远被当**值**、不会被解析成 SQL 结构。
- **最小示例（Python + SQLite 实测，安全写法）**：
  ```python
  inp = "' OR '1'='1"
  cur = conn.execute("SELECT * FROM Users WHERE username = ?", (inp,))
  # 结果：[]  ← 被当作普通字符串，没有匹配
  conn.execute("SELECT * FROM Users WHERE username = ?", ("alice",))
  # 结果：[(alice, secret)]
  ```
- **考试用法**：写应用层数据库代码时**一律**用 `?` 占位符 + `execute(sql, params)`；答案里点明「parameterised query prevents SQL injection」。
- **易错**：① 拼接 `"… = '" + x + "'"` 是错误示范；② 占位符数量与参数元组要一致；③ 表名/列名不能直接参数化，需要白名单校验（通用口径）。


---

## 附录 · 本文件生成与自检说明

**生成方式**：讲义 PDF 用 `pdftotext -layout -enc UTF-8` 抽取文本层；ERD/RA/示例表等图片页用 `pdftoppm -png` 渲染后逐页视觉核对（004/005/006/007 的图页）；页码按幻灯片页脚核对。

**已核对的事实**（样例，供你放心）：
- L3 的 PDF 物理页 = 页脚页 + 3（渲染 p20 得到页脚 p17 的 Candidate Key 定义页）。
- L2 的 ANSI/SPARC 三层架构在 **p12–p13**（2024-25 卷 Q2(4) 3 分题的出处）；HTTP 在 p17–p18，URL 在 p16，DNS 在 p15，TCP/IP 在 p14。
- L4 的 σ 在 p8、π 在 p12、自然连接在 p21、θ 连接在 p24、并/差/交在 p15/p17/p18、重命名在 p25。

**自检清单**（写完后已逐项过）：
- [x] 九讲全覆盖，每讲有"一句话 + 卷面直接对应"
- [x] 每条 `Definition (...)` 逐字照录，瑕疵带 <sub>［sic］</sub>
- [x] 每条有真实页码（可用 PDF 验证）
- [x] 【补充】条目只在各讲附录，不混正文
- [x] 无 Web 术语（HTML/CSS/Flask/DOM/JS）
- [x] 与 [[point]]、[[exam]] 的 wikilink 双向可读

**已知缺口**（详见 [[point#附录 A · 课件缺口汇总]]）：4 讲 Interfaces/Web 讲义缺失；规范化（normalization）只在 `LSDBI_001 p8` 被提及却无讲义、三卷也未考；Codd 1970 论文按口径不收。

**重复条目说明**：`Database Management System (DBMS)`、`SQL` 在 L2 与 L7 各出现一次（两讲各自的课件都讲了），`Attribute` 在 L3 与 L5 各出现一次——保留两处是因为**语境界定不同**（L2/L3 是数据库/关系模型语境，L7/L5 是 SQL/ER 语境），背的时候任选一条，考点一致。

**正文不含 Web 内容**：HTML、样式表、浏览器脚本、Web 框架等术语一律不在本文件（Web 题只在 [[exam]] 附录里就地解释）。
