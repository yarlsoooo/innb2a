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

# L2 Introduction to Databases and Networking · 数据库与网络导论

> 对应讲义 `LSDBI_002`（19 页）｜卷面锚点：**2024-25 Q2(4) ANSI/SPARC 3 分**、**2022 Q2(d) DBMS 优势 3 分**、Q1(a) 网络常识 1–2 分｜定义见 [[definition#L2 Introduction to Databases and Networking|L2 定义]]

## 知识点

**1. Database 数据库**（L2 p3）——课件不自己下定义，而是列三家字典的界说，考试若问"什么是 database"照抄其中一条即可：

| 来源 | 原文 | 抓哪个词 |
| --- | --- | --- |
| American Heritage Science Dictionary | "A collection of data arranged for ease and speed of search and retrieval." | **arranged**（有组织）+ ease/speed |
| Oxford English Dictionary | "A structured set of data held in computer storage." | **structured** + computer storage |
| Free Online Dictionary of Computing | "One or more large structured sets of persistent data, usually associated with software to update and query the data." | **persistent** + 配套软件 |

- 三家的共同点：数据是**有结构的集合**、**持久存储**、目的是**便于查询与更新**。答题写这三点就够，不必背全句。

**2. 数据库无处不在**（L2 p4）：library catalogues、medical records、bank accounts、stock market data、personnel systems、product catalogues、telephone directories、train timetables、airline bookings、credit card details、student records、customer histories、stock market prices，以及 "pretty much every website you ever use"。这页只是举例，考试不会考清单，但**Q2(d) 举例子时可以借一行**（"e.g., a bank account system"）。

**3. 要解决的问题**（L2 p5）——全课的总纲，原文：

> "We want to store our data in a format that allows us to easily query, update, insert and delete **without affecting the integrity of the data**."

课件用 Student Records 演示四种操作：**Insert** 新学生来、**Update** 学生信息变、**Delete** 学生离校、**Query** 有多少人学 CS。答题时把这四词写成 `insert / update / delete / query`，并把"不破坏 integrity"作为落点。

**4. 初始方案：每家程序自带文件**（L2 p6）——application 把数据存进文件，**每个文件有自己 bespoke 的格式**，写它的程序和读它的程序都必须知道这个格式（Figure 2）。课件在 p7 留了讨论题 "Discuss: Is this a good solution?"，答案就是 p8 的八条问题。

**5. 多应用方案的问题（p8，Q2(d) 的"痛点"清单）**：no standards / incompatible file formats / **data duplication** / **data dependence** / fixed queries / concurrency / security / no theoretical foundations。这八条是答题时的"问题侧"，与 p9–p11 的"DBMS 能力侧"一一对应，配对表见「格式」。

**6. DBMS 数据库管理系统**（L2 p9）：

> A database management system (DBMS) is **system software for creating and managing databases**.

它提供四种子语言——这是必背的四行表：

| 子语言 | 全称 | 管什么 | 代表语句 |
| --- | --- | --- | --- |
| **DDL** | Data Definition Language | defines data structures | `CREATE` / `ALTER` / `DROP` |
| **DML** | Data Manipulation Language | inserts, updates, deletes data | `INSERT` / `UPDATE` / `DELETE` |
| **DCL** | Data Control Language | controls access to data | `GRANT` / `REVOKE`<sub>［课件只列名字，未给语句＝通用口径］</sub> |
| **DQL** | Data Query Language | queries and reports on data | `SELECT` |

- `SQL`（Structured Query Language）用于 data definition、manipulation 和 queries——**一门语言覆盖 DDL/DML/DQL**。
- DBMS 的价值句（p9 原文）："A DBMS provides **centralised data management** and **abstracts storage details**. This improves **data consistency, integrity, security, and access**." 这四个名词是 Q2(d) 的采分词。
- p10 用 Figure 4 说明：各应用不再各自造格式，而是通过 DBMS 提供的**standard interface** 做 CRUD。

**7. DBMS 的六项功能**（L2 p11）：① store / retrieve / update data；② 原子性——"ensure either that **all** the updates corresponding to a given action are made or that **none** of them is made"；③ 多用户并发更新时保证正确（concurrency）；④ **recover** 受损的 DB；⑤ 只允许授权用户访问（security）；⑥ 能与其他软件集成。同页给出五个 modern DBMS：**SQLite（本课实验用）**、Oracle、MySQL、PostgreSQL、Microsoft SQL Server。

**8. ANSI/SPARC 三层架构**（L2 p12，图在 p13）——Q2(4) 原题就出在这页，逐层的"给谁用 / 管什么"必须背：

| 层 | 给谁用 | 职责（课件原话关键词） |
| --- | --- | --- |
| **External level**（外部层） | database users | 用户直接交互的层；"presents data in a way end users can understand, **abstracting unnecessary complexity**" |
| **Conceptual level**（概念层） | database designers | 全库的 **holistic view**，**independent of the physical implementation**，隐藏 storage locations、data pathways |
| **Internal level**（内部层） | system designers | 物理存储层，专注 "how data is stored and accessed, **optimising for speed and efficiency**" |

- 分层目的（p12 后两句）：把 user-facing external views 与 physical implementation details 分离 ⇒ 提供 **abstraction** 与**层间 independence**，"allowing changes to be made at one level **without affecting the others**"。

**9. TCP/IP 与 IP 地址**（L2 p14）：TCP/IP 让 Internet 上的设备互相通信；**IP 地址唯一标识联网设备**，形如四段数字 `192.168.1.1`。本模块**只工作在 OSI 模型的 Application Layer**，OSI 七层本身"will be covered in the SYS module"——所以别在卷面上展开 OSI。

**10. Domain Name 与 DNS**（L2 p15）：domain name **对人有意义、对机器无意义**；**DNS（Domain Name System）是 distributed database**，负责把域名翻成 IP 地址。域名的写法从**主机名**（host machine）开始，后面接逐级变大的 subdomain 集合，例：`www.nottingham.ac.uk` 中 host = `www`，subdomains 依次 `nottingham` / `ac` / `uk`。

**11. URL 统一资源定位符**（L2 p16）：

> A URL is a web address that **specifies the location of a resource** on the internet; it points to the unique location of a file, page, or other web resource.

结构四段：**protocol**（`https://`，也可以是 FTP / HTTPS 等）→ **domain name** → **path to the resource** → **optional parameters**。例：`https://www.nottingham.ac.uk/compsci/index.html?lang=en`。

**12. HTTP 超文本传输协议**（L2 p17，请求/响应周期图在 p18）：

- 是 WWW 的底层协议，规定浏览器与服务器之间**消息如何格式化与传输**；工作模型是 **request-response**。
- **请求方法**：GET、POST、PUT、DELETE（"we'll look at GET and POST in more detail later in the module"）。
- **消息结构**：header（metadata：request method、URLs、**status codes**）+ body（resource content）。
- **stateless 无状态**：server **retains no state about previous requests**——这就是"为什么每次请求都要带全信息、为什么要 cookie/session"的答案（cookie/session 课件未讲，卷面别主动展开）。
- p19 小结句：GET 用于**retrieving** data，POST 用于**submitting** data；HTTP 是 web communication 的基础协议。

## 套路

**套路 1 三层架构简答（2024-25 Q2(4)，3 分）**

1. 先写一句总述：ANSI/SPARC 是 **three-tier architecture**，目的是 separate user-facing views from physical implementation，提供 **abstraction and independence**。
2. 再**逐层一段**，每层固定三件套：`for whom`（users / designers / system designers）+ `what`（view / logical whole / physical storage）+ `why`（abstract complexity / independent of implementation / optimise speed）。
3. 最后补一句层间独立性："changes at one level do not affect the others"。
4. **扣分点**：① 只写 external–conceptual–internal 三个词、不写各层职责 → 3 分只拿 1；② 把 conceptual 说成"存数据的地方"（那是 internal）；③ 把 external 写成"外部程序接口"（课件明确是 *database users* 交互层）；④ 漏掉"independence"这一目的句，通常丢掉最后 1 分。

**套路 2 DBMS 优势（2022 Q2(d)，3 分：advantages over writing your own storage solution）**

1. **先立靶子**：自建文件方案的问题（p6 bespoke format + p8 八条）——一句话即可："each application would need to know the bespoke file format; no standards, incompatible formats, data duplication, fixed queries, concurrency and security problems."
2. **再逐条映射**到 DBMS 能力（p9/p11），优先写这四条**高命中**：`centralised data management`（消灭 duplication）、`data independence / abstraction`（程序不再依赖文件格式）、`concurrency control`（多用户同时更新仍正确）、`recovery`（损坏可恢复）；再加 `security/authorisation`、`integrity/consistency`、`standard interface + SQL`。
3. **收尾**用 p9 原句："It improves data consistency, integrity, security, and access."
4. **扣分点**：① 只写"DBMS 更方便/更高效"这种空话 → 0–1 分；② 把 SQL 的优点当成 DBMS 的优点（SQL 只是接口）；③ 只列 1–2 条不展开（3 分题按条给分，**写 4 条、每条一句解释**最稳）；④ 提"no need for theoretical foundations"（p8 的反面才是卖点，别写反）。

**套路 3 名词解释 / 一句话定义（1–2 分，出现在 Q2 或 Q1(a)）**

1. 模板固定两句：`X is ...（一句英文定义）; for example, ...（一个课件里的例子）`。
2. 高频清单：**DBMS / DDL / DML / DCL / SQL / DNS / URL / HTTP / stateless**。其中 DCL 与 status codes 课件只提名字、没细讲，答题点到即止（括号标"通用口径"）。
3. **扣分点**：① 把 DDL 说成"存数据的语言"（那是 DML）；② 把 DNS 说成"域名的缩写"（它是把域名映射到 IP 的 distributed database）；③ 定义里不举例子——1 分题只要关键词，2 分题通常要例子补齐第二分。

**套路 4 网络常识题（Q1(a) 口径，1–2 分）**

1. **问协议**：答 `HTTP`（WWW 的应用层协议），可补 "TCP/IP 是底层协议套件"。
2. **问状态码**：写 `2xx success (e.g. 200 OK)`、`3xx redirect (301)`、`4xx client error (404 Not Found)`、`5xx server error (500)`——⚠️ **课件只在 header 里提过 status codes，没定义过具体码，属于"通用口径"**（见附录 A 缺口表）。
3. **问 URL 组成**：按 protocol → domain → path → parameters 四段拆，别只写"网址"。
4. **扣分点**：① 把 HTTP 写成 "HyperText Transfer Protocol" 以外的自造名；② 讲 OSI 七层（课件明说不讲）；③ 把 DNS 与 domain name 混为一谈。

## 格式

**格式 1 · 三层架构的满分答法（3 分 ≈ 3 段 + 1 句目的）**

> The ANSI/SPARC architecture is a three-tier architecture whose goal is to separate the user-facing external views from the physical implementation of the database, providing abstraction and independence between the levels.
> **External level**: the level database users interact with; it presents data in a way end users can understand and abstracts unnecessary complexity.
> **Conceptual level**: the level for database designers; it provides a holistic view of the entire database, independent of the physical implementation, hiding details such as storage locations and data pathways.
> **Internal level**: the level for system designers; it deals with the physical storage of data, focusing on how data is stored and accessed and optimising for speed and efficiency.
> Because of this separation, **changes at one level can be made without affecting the other levels.**

按 `1 句总述 + 3 段 + 1 句独立性` 排版，每段开头把层名**加粗**，阅卷人一眼能数出三层。

**格式 2 · DBMS 优势的对照表（先在草稿上列，再抄成句子）**

| 自建文件的问题（p8） | DBMS 的能力（p9/p11） | 卷面英文一句话 |
| --- | --- | --- |
| no standards / incompatible formats | standard interface + SQL | "One standard interface is provided by the DBMS, so applications no longer depend on bespoke file formats." |
| data duplication | centralised data management | "Data is managed centrally, so the same fact is stored once, avoiding duplication." |
| data dependence | abstraction / independence | "Storage details are abstracted away, so programs are independent of how data is stored." |
| concurrency | concurrent update control | "The DBMS ensures the database is updated correctly when multiple users update it concurrently." |
| no recovery / security 弱 | recovery + authorisation | "The DBMS can recover a damaged database and ensures only authorised users can access it." |
| no theoretical foundations | relational model + RA | "It is built on a theoretical foundation (the relational model), rather than ad-hoc file formats." |

考场写法：**4–6 行，每行 `问题 → 能力` 各一句**，最后加 p9 的收尾句。只写"方便、安全、高效"不给分。

**格式 3 · 名词解释的模板与示例**

| 词 | 一句定义（英文） | 例子 |
| --- | --- | --- |
| DBMS | System software for creating and managing databases, providing DDL, DML, DCL and DQL. | SQLite / MySQL / PostgreSQL |
| DDL | The part of SQL that **defines data structures**. | `CREATE TABLE Student (...)` |
| DML | The part of SQL that **inserts, updates and deletes data**. | `INSERT INTO Student VALUES (...)` |
| DQL | The part of SQL that **queries and reports on data**. | `SELECT * FROM Student` |
| DNS | A distributed database that **maps domain names to IP addresses**. | `www.nottingham.ac.uk → 192.168.1.1` |
| URL | A web address that **specifies the location of a resource** on the internet. | `https://www.nottingham.ac.uk/compsci/index.html` |
| HTTP | The underlying protocol of the WWW that defines **how messages are formatted and transmitted** between browsers and servers, using a request-response model. | GET retrieves a page; POST submits a form |
| stateless | A property of HTTP: the server **retains no state about previous requests**. | each request must carry all needed information |

**格式 4 · 一个 URL 的拆解写法（1 分题也照写，显得专业）**

```text
https://www.nottingham.ac.uk/compsci/index.html?lang=en
└─┬──┘ └──────────┬──────────┘└───┬───┘ └───┬───┘ └──┬─┘
protocol      domain name        path      resource  parameters
```

### 自测

**自测 1（ANSI/SPARC，3 分）**：Name the three levels of the ANSI/SPARC architecture and briefly state the purpose of each. Why is the separation useful?

> **解答**：External level——for database users，呈现用户能理解的数据、屏蔽不必要的复杂度；Conceptual level——for database designers，给出与物理实现无关的全库 holistic view，隐藏存储位置与数据通路；Internal level——for system designers，处理物理存储，关注 how data is stored and accessed 并优化速度与效率。分层把用户视图与物理实现分离，提供 abstraction 与 independence，任一层改动不影响其他层（p12）。

**自测 2（DBMS 优势，3 分，2022 Q2(d) 口径）**：As an application developer, what are the advantages of utilising a DBMS over writing your own storage solution?

> **解答**（按"问题→能力"四对写）：① 不再依赖 bespoke file formats——DBMS 提供 standard interface 与 SQL（p9/p10）；② data duplication 被 centralised data management 消除，data consistency 提高；③ 多用户并发更新时 DBMS 保证正确（concurrency control），损坏时可 recover（p11）；④ 只允许授权用户访问（security/authorisation），并内置 integrity 约束。收尾句用 p9 原文 "This improves data consistency, integrity, security, and access."

**自测 3（网络，2 分）**：What does it mean that HTTP is *stateless*? Give one request method used to retrieve data and one used to submit data.

> **解答**：stateless 指 server **does not retain any state about previous requests**——每个请求独立处理，服务器不记得上一次请求（p17）。检索数据用 **GET**，提交数据用 **POST**（p19）；PUT/DELETE 也在课件的方法清单里（p17）。

---

# L3 Relational Model · 关系模型

> 对应讲义 `LSDBI_003`（29 页）｜卷面锚点：**Q3(b) DDL 8 分里的 PRIMARY KEY / FOREIGN KEY / referential integrity 措辞**、Q2 里的键与完整性简答｜定义见 [[definition#L3 Relational Model · 关系模型|L3 定义]]

## 知识点

**1. 关系模型是什么**（L3 p3）：一种用**与一阶谓词逻辑（first-order predicate logic）一致的结构和语言**管理数据的方法；Codd 1970 年论文 *"A Relational Model of Data for Large Shared Databanks"* 提出；是大多数现代 DBMS 的基础（"most but not all"，别写 all）。L3 p3 的学习目标把全讲拆成四块：**relational model / relational data structure / candidate, primary and foreign keys / entity and referential integrity**。

**2. 数据结构的正式定义**（L3 p4–p9）：

- **Relation 关系**（p4 非形式：a table with columns and rows；p7 形式：a **set of tuples with the same schema**）。
- **Attribute 属性**（p4）= named column；**Tuple 元组**（p4）= 一行；p6 给了两种写法：按位置 $(v_1,\dots,v_n)$、按属性名 $(A_1\!:\!v_1,\dots,A_n\!:\!v_n)$。
- **Relational schema 关系模式**（p5 = 属性集合，也叫 **scheme / heading**；p7 = a set of attributes）。
- **Domain 域**（p5）：每个属性所有可能取值构成的集合。
- **元组的集合性**（p7–p8）：关系是集合 ⇒ **无重复元组**、**元组序无意义**、**属性序无意义**（p13 六条性质的来源）。
- p9 的正式链条：关系是 domain 笛卡尔积的子集，$R \subseteq D_1\times\cdots\times D_n$；这是 L4 一切算子的数学地基。

**3. Degree 与 Cardinality**（L3 p10，术语页）：

| 术语 | 定义 | 一句话记法 | 例（p11–p12 的 Employee 表） |
| --- | --- | --- | --- |
| **Degree 度** | number of attributes in the relational schema | **多少列** | 4（ID, Name, Salary, Department） |
| **Cardinality 基数** | number of tuples in a relation | **多少行** | 5 |

⚠️ 别把 cardinality 与 L5/L6 的**基数比（cardinality ratio）**混了：前者是"行数"，后者是"1:1 / 1:M / M:N"。

**4. 关系的六条性质**（L3 p13）——判断"这还是不是一个 relation"的标准：① 每个 relation 有**唯一的名字**；② 每个 cell 只含**一个值**（atomic）；③ 每个属性名**唯一**；④ 同一属性的值来自**同一个 domain**；⑤ 属性顺序**无意义**；⑥ 元组顺序**无意义**。答题时逐条对照，能一句话指出违反哪条。

**5. 为什么需要键（动机页）**（L3 p14–p16）：p14 把"没有 DBMS 的世界"的八宗罪重列一遍（no standards / incompatible file format / **data duplication** / data dependence / fixed queries / concurrency / security / no theoretical foundations）。p15 的 Employee 表里 **M139/John Smith、M140/Mary Jones 整行重复**（data duplication）；p16 再改成 **M140 Mary Jones 22000 Marketing** 与 **A369 Mary Jones 21000 Accounts**——同一个人两条记录、薪资还不同 ⇒ **data inconsistency**。结论：必须有东西能**唯一标识一行**，这就是 key 的由来。

**6. Superkey / Candidate Key / Primary Key 三层关系**（L3 p17–p20）：

| 术语 | 定义（p17–p20） | 记忆钩子 |
| --- | --- | --- |
| **SuperKey 超键** | an attribute, or a set of attributes, that **uniquely identifies a tuple** within a relation | 能唯一标识即可，**允许冗余属性** |
| **Candidate Key 候选键** | a superkey such that **no proper subset is a superkey**（p17）；p17 的 Definition 框写 Uniqueness + Irreducibility | **minimal** superkey |
| **Primary Key 主键** | **selected from the set of candidate key** to identify tuples（p20） | 候选键里**挑一个** |

- 包含关系：**primary ⊂ candidate ⊂ superkey**。每个关系**必须**有 primary key（p20：to avoid data duplication）。
- **Office 例子**（p18–p19，必背）：`Office(OfficeID, Name, Country, Postcode, Phone)` 的候选键是 **`OfficeID`、`Phone`、`(Name, Postcode)`、`(Name, Country)`**。为什么是这四个：单看数据 `OfficeID`/`Phone` 各自唯一；`Name` 单独不唯一（两个 Telemarketing），但 `Name+Postcode`、`Name+Country` 能唯一确定一行；`(OfficeID, Name)` 虽唯一却是**超键不是候选键**（含可丢属性）。
- **p19 的警告（易错第一名）**：**"You cannot necessarily infer the candidate keys based solely on the data in your table. You must use knowledge of the real-world to help."** ——现在恰好没重复 ≠ 永远不能重复。

**7. NULL 三问**（L3 p20）：NULL 表示 **missing or unknown value**。三个判断：**NULL ≠ 0**；**NULL ≠ 空格字符**；**primary key 不能含 NULL**。这三问就是 entity integrity 的实质——但课件**没有给出 Entity Integrity 的 Definition 框**（见附录 A 缺口表）。

**8. Foreign Key 与父子关系**（L3 p21–p22）：

- p21 例子：`Department(DID, DName)` 与 `Employee(EID, EName, DID)`，`DID` 在子表里重复、还能是 NULL（Jane Smith 的 DID = NULL）。p21 的图明确标了 **parent/referenced**（Department）与 **child/referencing**（Employee）。
- **Definition (Foreign Key)**（p22）：$R_1$ 里的属性（组）$F$ 若 **matches the candidate key in another relation**，则 $F$ 是外键；对应地，$R_1$ 是 child，被引用的 $R_2$ 是 parent。
- **Definition (Referential Integrity)**（p22）：外键的每个值必须 ① 在 $R_2$ 里 **matche** 一个 primary/candidate key 值 <sub>［sic：课件原文 matche；答题写 matches］</sub>，或者 ② 为 **Null**。
- 所以判"表是否满足参照完整性"只有两种合法情形：**值存在于父表** 或 **NULL**；悬空的非空值就是 violation。

**9. 违约时怎么办：RESTRICT / CASCADE / SET NULL**（L3 p25–p29）：

| 选项 | 课件原话 | 改 `Department.DID 13→16` 时（p26–p29） | 删 `Accounts(DID=14)` 时 |
| --- | --- | --- | --- |
| **RESTRICT**（p27） | stops any actions that violate referential integrity | **拒绝**（父表 Marketing 的 DID 改不了） | **拒绝**删除 |
| **CASCADE**（p28） | allows the changes made to flow through | 子表 John Smith、Mark Jones 的 DID 跟着变 16 | 子表 Mary Brown 那行**一起被删** |
| **SET NULL**（p29） | allows the changes to happen, but sets the foreign key values to NULL | 两行子表 DID 变 NULL | Mary Brown 的 DID 变 NULL |

- 这三个词就是 L7 DDL 里 `ON DELETE / ON UPDATE` 的取值，也是最容易和"三层架构"一起出简答的点。

## 套路

**套路 1 Q3(b) DDL 8 分里的键声明（每卷必考）**

1. 从题面把实体、联系、多重性读出来 ⇒ 定表；**每个实体表选一个 primary key**（题面给了 unique ID 就用它，没给就自造，如 `teamID INTEGER PRIMARY KEY`）。
2. **M:N 联系**拆成连接表，其主键 = **两端主键的组合**（复合主键），并写**两个外键**分别指向两端——这一条在 L6 里叫 "removing M:M relationships"，在 DDL 里就是复合 PK + 双 FK。
3. **1:M 联系**：把**"1"端的主键**放进**"M"端**做外键（方向千万别反）。
4. 每个外键写 `FOREIGN KEY (col) REFERENCES Parent(pk)`，并按题面语义补 `ON DELETE` / `ON UPDATE`（"sensible referential integrity constraints should be assumed"）。
5. **扣分点**：① 漏写 PK/FK 声明（题面明说 "Be certain to indicate primary keys and referential integrity constraints"）；② 把 FK 指向父表的**非候选键**列（法律上必须 unique/primary，见 L7 p23）；③ 复合主键只写一半；④ 外键方向反（把父表主键放进父表声明 FK）；⑤ 1:M 与 M:N 搞反，导致多出/少一张表。

**套路 2 求候选键 / 判超键（Office 型，1–3 分）**

1. 先写清 **schema 全部属性**，再逐个候选：单属性能否唯一？不行再试两属性组合。
2. 每报一个候选键，**必须给两条理由**：*Uniqueness*（现实语义下能唯一确定一行——不是"当前数据恰好不重复"）+ *Irreducibility*（去掉任一属性就失唯一）。
3. 写"不是候选键"的反例也值分：`(OfficeID, Name)` 是 superkey，但 `OfficeID` 已是 superkey ⇒ **不是 minimal** ⇒ 不是 candidate key。
4. **扣分点**：① 只报 `OfficeID`/`Phone`，漏 `(Name, Postcode)`、`(Name, Country)`（复合候选键是本题的灵魂）；② 用表里现有数据证明唯一性（p19 明确警告，阅卷点）；③ 把 superkey 当 candidate key；④ 漏写 irreducibility 这一半理由。

**套路 3 完整性简答（2–3 分）**

- **问 referential integrity**：写"FK 每个值要么匹配父表的 primary/candidate key，要么为 NULL"，**外加一个违约例子**（删除父行留下悬空 FK）。
- **问 RESTRICT vs CASCADE vs SET NULL**：一格一句（p27–p29 原话），再补一句"取舍 = 业务语义：不允许孤儿就 RESTRICT，主数据带子数据一起走就 CASCADE，允许断链但保留记录就 SET NULL"。
- **问 primary key vs candidate key**：主键是**从候选键中选出的一个**；候选键是**minimal superkey**；一个关系只能有一个 PK，可有多个 candidate key。
- **扣分点**：把 referential integrity 写成"外键必须非空"（错，NULL 合法）；把 CASCADE 的行为说成"拒绝删除"。

**套路 4 判断"这还是不是关系"（1–2 分，六条性质）**

1. 逐条对 p13：名字唯一 / 单元格单值 / 属性名唯一 / 同属性同域 / 属性序无关 / 元组序无关。
2. 找违反项：一格里塞两个电话 ⇒ 违反单值性；两列同名 ⇒ 违反属性名唯一；同列既有 `18.5` 又有 `"18.5"` ⇒ 可能违反同域。
3. **扣分点**：把"没有主键"当成违反性质（p13 六条里没有它，主键是 p20 的管理要求）；把行序无关与行序可写混为一谈。

**套路 5 设计阶段的键选择（为 Q3(a) ERD 8 分服务）**

- 用**稳定、唯一、非空**的属性当 PK（题面给的 ID 首选）；**不要用姓名**（不唯一、会变）。
- 复合键只在"连接表"或"题面明说依赖两个属性"时使用；M:N 连接表的主键必须包含两端主键。
- 若题面有"each teacher will provide exactly one project topic"这类约束，别把 topic 并进 teacher 表当属性——它是一条 1:1 联系，L6 会讲怎么拆。

## 格式

**格式 1 · 关系模式与键的卷面写法**

- 关系模式：`R(A1, A2, ..., An)`，例：`Employee(ID, Name, Salary, Department)`（p12）；主键属性**下划线**。
- 候选键答案的排版（抄这个结构，理由分好拿）：

> **Candidate keys:** `OfficeID`; `Phone`; `(Name, Postcode)`; `(Name, Country)`.
> **Justification.** Each of them is *unique*: no two offices can share an office ID or a phone number, and the pair (name, postcode) — respectively (name, country) — identifies an office in the real world. Each is also *irreducible*: dropping any attribute from (Name, Postcode) leaves `Name` or `Postcode` alone, which is not unique (two offices are both called Telemarketing).
> **Note.** `(OfficeID, Name)` is **not** a candidate key: it is a superkey, but it contains the proper subset `OfficeID`, which is already a superkey — so it is not minimal.

**格式 2 · DDL 里 PK / FK / ON DELETE 写在哪（L7 会再练，这里先记位置）**

```sql
CREATE TABLE Enrolment (
    sID   INTEGER NOT NULL,           -- 1) 列级约束只写 NOT NULL 等简单约束
    mCode TEXT    NOT NULL,
    mark  INTEGER,
    PRIMARY KEY (sID, mCode),         -- 2) 复合主键：表级写，括号内顺序无所谓
    FOREIGN KEY (sID)   REFERENCES Student(sID)      -- 3) FK 一律表级写
        ON DELETE CASCADE ON UPDATE CASCADE,          -- 4) 违约处理跟在 FK 后面
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
        ON DELETE RESTRICT ON UPDATE CASCADE
);
```

- **PK**：单列可写在列后 `sID INTEGER PRIMARY KEY`，多列必须写表级 `PRIMARY KEY (a, b)`。
- **UNIQUE**：写列后（`email TEXT UNIQUE`）——FK 要指向的列必须是 PK 或 UNIQUE。
- **FK**：必须写表级；`REFERENCES` 后面括号里写**父表的候选键列名**。
- **ON DELETE / ON UPDATE**：直接跟在 FK 子句后，取值 `CASCADE` / `RESTRICT` / `SET NULL` / `NO ACTION`。

**格式 3 · 参照完整性的英文答题模板（3 分题）**

> **Foreign key.** An attribute (or set of attributes) $F$ in relation $R_1$ is a foreign key if it matches the candidate key of another relation $R_2$; $R_1$ is the child (referencing) relation and $R_2$ is the parent (referenced) relation.
> **Referential integrity.** Every value of $F$ must either **match a primary/candidate key value in $R_2$**, or be **NULL**.
> **Violation example.** Deleting the tuple `Department(DID = 14, 'Accounts')` while `Employee.Mary Brown.DID = 14` still exists would leave a dangling foreign key, so it violates referential integrity; the DBMS can **RESTRICT** the delete, **CASCADE** it to the child row, or **SET NULL** the child's FK.

**格式 4 · 三种违约处理的对照表（答题直接抄表 + 一句取舍）**

| 场景 | RESTRICT | CASCADE | SET NULL |
| --- | --- | --- | --- |
| 删除父行（Accounts, DID=14） | 报错、拒绝 | 子表对应行一起删 | 子表 FK 置 NULL |
| 更新父键（Marketing 13→16） | 报错、拒绝 | 子表 FK 跟着改成 16 | 子表 FK 置 NULL |
| DDL 写法 | `ON DELETE RESTRICT` | `ON DELETE CASCADE` | `ON DELETE SET NULL` |
| 适用 | 子数据不能变孤儿 | 主子数据同生共死 | 允许断链、保留历史记录 |

### 自测

**自测 1（候选键，3 分）**：`Office(OfficeID, Name, Country, Postcode, Phone)`（p18–p19 的表）。列出全部 candidate keys，并说明为什么 `(OfficeID, Name)` 不是 candidate key。

> **解答**：候选键 = `OfficeID`、`Phone`、`(Name, Postcode)`、`(Name, Country)`。四者都满足 Uniqueness（现实语义下唯一）且 Irreducibility（去掉任一属性即失唯一：`Name` 单独不唯一——两个 Telemarketing；`Postcode`/`Country` 单独更不唯一）。`(OfficeID, Name)` 是 superkey 但不是 candidate key：它含真子集 `OfficeID`，而 `OfficeID` 本身已是 superkey，违反"no proper subset is a superkey"的最小性（p17）。注意不能用表里现有数据来证明唯一性（p19 警告）。

**自测 2（参照完整性，3 分）**：`Department(DID, DName)` 是父表，`Employee(EID, EName, DID)` 是子表，Mary Brown 的 DID = 14，对应 Accounts。分别说明用 RESTRICT / CASCADE / SET NULL 删除 `Department(DID=14)` 会发生什么。

> **解答**：RESTRICT —— 拒绝删除，因为会违反 referential integrity（子表还有 DID=14 的行）。CASCADE —— 删除父行的同时把子表 Mary Brown 那行一起删掉（"changes flow through"）。SET NULL —— 删除父行成功，但子表 Mary Brown 的 DID 被置为 NULL（p27–p29）。若问"哪个最安全"：业务上子记录不能失去父记录就 RESTRICT，主数据作废时子数据也应作废就 CASCADE，需要保留历史就 SET NULL。

**自测 3（DDL 键声明，4 分）**：`Student(sID, sName)`、`Module(mCode, mTitle)`、`Enrolment(sID, mCode, mark)`。写出三张表的 DDL，要求每张表有主键、Enrolment 的两个外键都做级联更新、删除学生时一并删除选课记录，删除模块时若还有人选则拒绝。

> **解答**：
>
> ```sql
> CREATE TABLE Student (
>     sID   INTEGER PRIMARY KEY,
>     sName TEXT NOT NULL
> );
> CREATE TABLE Module (
>     mCode  TEXT PRIMARY KEY,
>     mTitle TEXT NOT NULL
> );
> CREATE TABLE Enrolment (
>     sID   INTEGER NOT NULL,
>     mCode TEXT NOT NULL,
>     mark  INTEGER,
>     PRIMARY KEY (sID, mCode),
>     FOREIGN KEY (sID) REFERENCES Student(sID)
>         ON DELETE CASCADE ON UPDATE CASCADE,
>     FOREIGN KEY (mCode) REFERENCES Module(mCode)
>         ON DELETE RESTRICT ON UPDATE CASCADE
> );
> ```
>
> 要点：复合主键 `(sID, mCode)` 必写表级；两个 FK 各跟自己的 ON DELETE/ON UPDATE；`ON UPDATE CASCADE` 两处都要（题面要求"级联更新"）；删除学生 CASCADE、删除模块 RESTRICT 正对应 p27–p29 的语义。

---

# L4 Relational Algebra · 关系代数

> 对应讲义 `LSDBI_004`（26 页）｜卷面锚点：**Q2(a) 关系代数求值 6 分（三卷固定，1+2+3 marks）**｜定义见 [[definition#L4 Relational Algebra|L4 定义]]

**本讲演示库（L4 p5–p6，后面所有例子都用这份数据）**

| University | | | | Student | | | | Apply | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| uName | County | Enrollment | | SID | sName | GPA | HS | | SID | uName | Subj | Dec |
| UON | Nott/shire | 18000 | | 0135 | John | 18.5 | 100 | | 0135 | CAM | CS | A |
| CAM | Cam/shire | 22000 | | 0025 | Mary | 19.3 | 1000 | | 0135 | UON | CS | A |
| UCL | Great/Lon | 20000 | | 0423 | Mary | 17.5 | 300 | | 0423 | UON | ENG | R |

主键（p6）：**`uName`** 是 University 的主键，**`SID`** 是 Student 的主键，**`(SID, uName, Subj)`** 是 Apply 的主键。

## 知识点

**1. 关系代数是什么**（L4 p3–p4）：

> Data Manipulation: **English ⇔ Relational Algebra ⇔ SQL queries**

- 同一件事三种写法（p3）：English "Find all universities with more than 20000 students." ⇔ $\pi_{uName}(\sigma_{Enrollment>20000}(University))$ ⇔ `SELECT uName FROM University WHERE Enrollment > 20000`。
- **定义**（p4）：关系代数是"**a theoretical language with operations that work on relations**"——**输入关系、输出新关系**；"**Operations won't affect the original relations!**"；是 **SQL 的理论基础**。
- 算子分两类（p4）：**集合论共有的**（∪、∩、−、×）与 **关系特有的**（σ、π、⋈、ρ）。

**2. 关系的数学定义**（L4 p7）：度为 $n$ 的关系 $R$ 是各属性 domain 笛卡尔积的子集：

$$R \subseteq D_1\times\cdots\times D_n,\qquad D_1\times\cdots\times D_n=\{(v_1,\dots,v_n)\mid v_i\in D_i\}$$

例：$A_1=\{1,2\}$、$A_2=\{3,4\}$ ⇒ $A_1\times A_2=\{(1,3),(1,4),(2,3),(2,4)\}$。这条定义是"为什么 π 自动去重、为什么行序无意义"的根源（L3 p13）。

**3. Selection 选择 $\sigma_\alpha(R)$**（L4 p8–p11）：

> Selection works as **filters**. $\sigma_\alpha(R)=\{(a_1,\dots,a_n)\mid(a_1,\dots,a_n)\in R,\ \alpha(a_1,\dots,a_n)\}$

- **下标 $\alpha$ 是"条件"**（properties/谓词），不是属性列表。
- 条件由逻辑符号 **and / or / not** 连接，每个原子条件要么是**属性比较**（`=, ≠, >, <, ≥, ≤`，如 `Enrollment = HS`），要么是**属性与值比较**（如 `GPA < 15`）（p9）。
- 例子（p9）：$\sigma_{GPA<19}(Student)$ ⇒ `0135 John 18.5 100`、`0423 Mary 17.5 300`。
- 练习（p11）：
  - GPA > 19 ⇒ $\sigma_{GPA>19}(Student)$ ⇒ `0025 Mary 19.3 1000`
  - GPA > 18 **and** HS < 1000 ⇒ $\sigma_{GPA>18\ \wedge\ HS<1000}(Student)$ ⇒ `0135 John 18.5 100`（0025 的 HS=1000 不满足 `<1000`）
  - UoN 的 CS 申请 ⇒ $\sigma_{uName='UON'\ \wedge\ Subj='CS'}(Apply)$，也可写成嵌套 $\sigma_{uName='UON'}(\sigma_{Subj='CS'}(Apply))$（两者等价）

**4. Projection 投影 $\pi_X(R)$**（L4 p12–p14）：

> Projection works as **slicing**. $\pi_X(R)$ 生成只含 $X$ 中属性的新关系。

- **下标 $X$ 是"属性集"**，不是条件。
- **结果自动去重**：关系是集合（L3 p7），所以 $\pi$ 会消除重复元组。
- 练习（p14）：
  - 所有申请的 ID 与结果 ⇒ $\pi_{SID,Dec}(Apply)$ ⇒ `(0135, A)`、`(0423, R)`——**原来两个 `(0135,'A')` 只剩一个**，这就是去重。
  - GPA > 19 的学号与姓名 ⇒ $\pi_{SID,sName}(\sigma_{GPA>19}(Student))$ ⇒ `(0025, Mary)`。
  - **能不能换顺序？** $\sigma_{GPA>19}(\pi_{SID,sName}(Student))$ **不合法**——投影后 GPA 列已经不存在，$\sigma$ 无从判断。⇒ **先 σ 后 π**（先筛行再切列）。

**5. 集合运算与 union-compatible**（L4 p15–p18）：

| 运算 | 记号 | 定义 | 课件例 | 要求 |
| --- | --- | --- | --- | --- |
| 并 Union | $A\cup B$ | $\{x\mid x\in A\ \text{or}\ x\in B\}$ | `{a,b,c} ∪ {a,d,e} = {a,b,c,d,e}`（p15） | union-compatible |
| 差 Set Difference | $A-B$ | $\{x\mid x\in A\ \text{and}\ x\notin B\}$ | `{a,b,c} − {a,d,e} = {b,c}`（p17） | union-compatible |
| 交 Intersection | $A\cap B$ | $\{x\mid x\in A\ \text{and}\ x\in B\}$ | `{a,b,c} ∩ {a,d,e} = {a}`（p18） | union-compatible |
| 笛卡尔积 Cartesian Product | $A\times B$ | $\{(x,y)\mid x\in A, y\in B\}$ | `{a,b} × {d,e} = {(a,d),(a,e),(b,d),(b,e)}`（p19） | **不需要** |

- **union-compatible 定义**（p16）：两关系 $R_1,R_2$ "**have the same number of attributes, and corresponding attributes have the same domain**"——属性数相同 + 对应属性域相同。`ID/Name` 与 `ID/Age` 就是**不** union-compatible 的反例（第二列域不同）。
- 卷面写法：$\cup$、$\cap$、$-$ 三个算子都要在答题里补一句"both operands are union-compatible"（每年 Q2(a)(c) 的第 3 分常在这）。

**6. Cartesian Product 笛卡尔积**（L4 p19–p20）：

- 定义：$A\times B=\{(x,y)\mid x\in A, y\in B\}$；**extended** 版把元组拼起来：$(c_1,\dots,c_n,d_1,\dots,d_m)$。
- **属性数相加、元组数相乘**：Student(4 属性, 3 行) × Apply(4, 3) ⇒ 8 属性、9 行。
- p20 的例子把两边 `SID` 都保留 ⇒ 出现两个 SID 列（$S.SID$ 与 $A.SID$），课件用红色标出"学生没有申请那所学校"的组合——因此**笛卡尔积单独用几乎没有意义**，要配 $\sigma$ 或改用 $\bowtie$。

**7. Natural Join 自然连接 $R\bowtie S$**（L4 p21–p23）：

- "Similar to Cartesian Product but **enforce equality on all attributes with the same name**"；"**Automatically sets values equal when attribute names are the same**"；并"**get rid of multiple copies of the attributes with the same name**"。
- $Student\bowtie Apply$ 只按同名的 **`SID`** 等值连接，结果 3 行（0135 两条 + 0423 一条），SID 只出现一次。
- 练习（p23）：
  - HS > 1000 且申请 CS 且被拒 ⇒ $\pi_{GPA,sName}(\sigma_{HS>1000\ \wedge\ Subj='CS'\ \wedge\ Dec='R'}(Student\bowtie Apply))$ ⇒ **空关系**（没有 HS>1000 的行；Mary 的 1000 不满足严格大于）。
  - 申请了 enrollment > 20000 的学校的 CS 学生（姓名 + 学号）⇒ $\pi_{sID,sName}(\sigma_{Subj='CS'\ \wedge\ Enrollment>20000}(Student\bowtie Apply\bowtie University))$ ⇒ `(0135, John)`（CAM，22000）。

**8. Theta Join θ 连接 $R\bowtie_\theta S$**（L4 p24）：

- "Cartesian Product satisfying certain properties"；可分解为 **$\sigma_\theta(R\times S)$**（p24 公式 $R_1\bowtie_\theta R_2=\sigma_\theta(R_1\times R_2)$）。
- 自然连接可看作"$\theta$ = 所有同名属性相等的特例"（p24 问 "Can we define Natural Join based on Theta Join?"——可以，补上同名属性的等值条件即可）。

**9. Rename 重命名 $\rho$**（L4 p25–p26）三种形式（设 $E$ 产生关系 $S(T_1,\dots,T_n)$）：

| 形式 | 结果 |
| --- | --- |
| $\rho_R(A_1,\dots,A_n)(E)$ | 关系改名为 $R$，属性改名为 $A_1,\dots,A_n$ |
| $\rho_R(E)$ | 关系改名为 $R$，属性名不变 $T_1,\dots,T_n$ |
| $\rho_{(A_1,\dots,A_n)}(E)$ | 只改属性名，关系名仍为 $S$ |

- **为什么需要 ρ**（p26）：① **统一 schema 好做 ∪ / − / ∩**——"list all Student and University names"：$\rho_{(name)}(\pi_{sName}(Student))\cup\rho_{(name)}(\pi_{uName}(University))$；② **自连接消歧**——"pairs of Universities in the same County"：$\sigma_{n1>n2}(\rho_{U1(n1,c,e1)}(University)\bowtie\rho_{U2(n2,c,e2)}(University))$。

## 套路

**套路 1 表达式合法性判断（每年 Q2(a)(a)，1 分，必考同一陷阱）**

1. **看下标**：$\pi$ 的下标必须是**属性集**；若出现 `=、>、<、and` 等条件 ⇒ **表达式无效**。
2. **标准答法**（两句）：① "$\pi$ is the projection operator; its subscript must be a list of attributes, not a condition." ② "The expression should be written as $\sigma_{\dots}(R)$."（顺手给出正确写法）
3. 若题目还问"如果按误读求值结果是什么"，再补结果（**空关系**很常见，如 2024-25 Q2(1)(a) 的 $\sigma_{sID=1\wedge quantity>100}$ ⇒ ∅）。
4. **扣分点**：只说"结果为空"不解释 π 误用（0 分）；把 $\pi$ 与 $\sigma$ 的"互换"说反；漏写改写式。

**套路 2 分步求值（每年 Q2(a)(b/c)，2–3 分，得分主力）**

固定"由内向外、每步一张中间表"：

1. **最内层 σ**：把满足条件的元组抄成一张表（**边界值**：`>` 不含等号；`and` 两个条件都要满足）。
2. **自然连接 ⋈**：找**同名属性**做等值连接，结果里同名属性只留一份；没有同名列就退化成笛卡尔积（要警惕）。
3. **外层 σ**（若有）：再过滤。
4. **最外层 π**：只留指定列，**重复行去掉**（集合语义）。
5. **集合运算 ∪ / ∩ / −**：先各自算成"属性数 + 对应域相同"的关系（union-compatible），再逐元组做集合运算；**∩ 空集、∪ 去重**是常见答案。
6. 最终写"**Answer: ...（可写成集合或表格）**"。
7. **扣分点**：① 漏中间表（2–3 分题通常 1 分给过程）；② 连接后忘记同名属性只留一份；③ π 后没去重；④ 边界值判错；⑤ 集合运算没检查 union-compatible；⑥ 把 $\cap$ 当 $\cup$。

**套路 3 编写 RA 表达式（Learning Outcomes：Write relational algebra to query data）**

英文需求 → RA 的四步翻译：

| 需求片段 | RA 操作 |
| --- | --- |
| "names / IDs of ..."（要哪些列） | 最外层 $\pi_{\text{列集}}$ |
| "with GPA > 19 / who applied to ..."（条件） | $\sigma_{\text{条件}}$，放在 π 里面 |
| 条件跨两张表（如 "students who applied to CS **at** University X"） | 先 $R\bowtie S$（或 $R\bowtie_\theta S$ 若列名不同名）再 σ |
| "both ... and ..."（集合交）/ "but not / excluding"（差）/ "either ... or"（并） | 分别算出两个同构的关系再做 $\cap$ / $-$ / $\cup$ |
| 同名列要区分 / 两表列名不同却要合并 | 用 $\rho$ 重命名 |

**套路 4 RA ↔ SQL 互译（自查用，不写进答案也可）**

- $\sigma_\alpha(R)$ ⇔ `WHERE α`；$\pi_X(R)$ ⇔ `SELECT DISTINCT X`（**DISTINCT 对应"关系是集合"**）；$R\bowtie S$ ⇔ `NATURAL JOIN`；$R\bowtie_\theta S$ ⇔ `JOIN ... ON θ`；$\cup/\cap/-$ ⇔ `UNION/INTERSECT/EXCEPT`。
- 考场上算完 RA，若能心算对应 SQL 的结果，可双重校验（本文件所有 RA 结果都按这个思路核对过）。

## 格式

**格式 1 · 算子速查卡（Q2(a) 前扫一眼）**

| 记号 | 名称 | 下标是什么 | 结果 | 坑 |
| --- | --- | --- | --- | --- |
| $\sigma_\alpha(R)$ | Selection | **条件**（and/or/not + 比较） | 行子集，schema 不变 | 边界值 `>` |
| $\pi_X(R)$ | Projection | **属性集** | 列子集，**自动去重** | 不能对投影后的列做原条件 |
| $R\bowtie S$ | Natural Join | — | 同名属性等值、去重列 | 无同名属性 ⇒ 笛卡尔积 |
| $R\bowtie_\theta S$ | Theta Join | **条件** | $\sigma_\theta(R\times S)$ | 必须显式写条件 |
| $R\times S$ | Cartesian Product | — | 属性数相加、行数相乘 | 单独用无意义 |
| $R\cup S,\ R\cap S,\ R-S$ | 并/交/差 | — | 集合运算 | 必须 union-compatible |
| $\rho_R(A_1,\dots,A_n)(E)$ | Rename | 新名 | 改名 | 三种形式别混 |

**格式 2 · 求值题的卷面排版（照这个写，过程分稳拿）**

> **Step 1 — $\sigma_{quantity>1000}(Sale)$**
>
> | sID | pID | quantity |
> | --- | --- | --- |
> | 2 | 3 | 10000 |
>
> **Step 2 — $Seller\bowtie\sigma_{quantity>1000}(Sale)$**（自然连接：只有 `sID` 同名）
>
> | sID | sName | pID | quantity |
> | --- | --- | --- | --- |
> | 2 | Bob | 3 | 10000 |
>
> **Step 3 — $\pi_{sName}(\cdots)$**
>
> | sName |
> | --- |
> | Bob |
>
> **Answer: `Bob`（一个元组）。**

- 每一步**标出算子与表**，中间表列名要写全（连接后同名属性只出现一次）。
- 集合运算写"**Operand 1 = {...}，Operand 2 = {...}，结果 = {...}**"。

**格式 3 · 合法性判断的标准答案（1 分题也写三句）**

> The expression is **not valid**. $\pi$ is the **projection** operator; its subscript must be a **set of attributes** ($X\subseteq$ attributes of $R$), whereas here the subscript is a **boolean condition**, which is the form required by **selection** ($\sigma$). The expression should be written as $\sigma_{\text{condition}}(R)$.

**格式 4 · 集合运算的 union-compatible 说明（抢最后 1 分）**

> Both operands are relations over the single attribute `sName`, so they have the same number of attributes and the corresponding attributes have the same domain (i.e. they are **union-compatible**, p16). Hence $\cap$ is applicable, and the result is {...}.

### 自测

**自测 1（σ / π，2 分）**：Using the University data, write down the results of (a) $\pi_{uName}(\sigma_{Enrollment>20000}(University))$; (b) $\pi_{SID,Dec}(Apply)$.

> **解答**：(a) Enrollment > 20000 的只有 CAM（22000；UCL 的 20000 **不**大于 20000）⇒ `(CAM)`。(b) Apply 的三行投影成 `(0135, A)`、`(0135, A)`、`(0423, R)`，因为关系是集合 ⇒ **去掉重复的 `(0135, A)`** ⇒ `{(0135, A), (0423, R)}`（p14 正是这个去重演示）。

**自测 2（合法性 + 改写，2 分）**：Is $\sigma_{GPA>19}(\pi_{SID,sName}(Student))$ valid? Justify.

> **解答**：**不合法**。$\pi_{SID,sName}(Student)$ 的结果只有 `SID` 与 `sName` 两列，**`GPA` 已被投影掉**，外层 $\sigma_{GPA>19}$ 无法对不存在的属性求值（p14 "Can we change the order?" 就是这个反例）。正确顺序是先筛行再切列：$\pi_{SID,sName}(\sigma_{GPA>19}(Student))$ ⇒ `(0025, Mary)`。

**自测 3（3 分，集合运算）**：Compute $\pi_{sName}(Student\bowtie\sigma_{uName='UON'}(Apply))\ -\ \pi_{sName}(Student\bowtie\sigma_{uName='CAM'}(Apply))$.

> **解答**：$Student\bowtie\sigma_{uName='UON'}(Apply)$ ⇒ 0135 John 与 0423 Mary 两行（都是 UON 申请）；投影 ⇒ `{John, Mary}`。$\sigma_{uName='CAM'}(Apply)$ 只有 0135 那条 ⇒ 投影 ⇒ `{John}`。两个操作数都是单属性 `sName` 的关系 ⇒ **union-compatible**，可以做差 ⇒ `{John, Mary} − {John} = {Mary}`。**Answer: `(Mary)`**。

**自测 4（θ 连接与自然连接的关系，2 分）**：Express $R\bowtie_\theta S$ using other operators, and explain how natural join relates to θ join.

> **解答**：$R\bowtie_\theta S=\sigma_\theta(R\times S)$（p24）——θ 连接就是"笛卡尔积 + 选择"。自然连接 $R\bowtie S$ 是 θ 连接的特例：θ 取"**所有同名属性逐一相等**"（p21 "automatically sets values equal when attribute names are the same"），并**去掉重复的同名列**；所以 $R\bowtie S=\pi_{\text{去重列集}}(\sigma_{\text{同名属性相等}}(R\times S))$。

---

# L5 Entity Relationship Modelling · 实体-联系建模

> 对应讲义 `LSDBI_005`（23 页）｜卷面锚点：**Q3(a) ERD 8 分的概念地基**（实体/属性/联系/基数比），也常出 1–2 分的名词解释｜定义见 [[definition#L5 Entity Relationship Modelling|L5 定义]]

## 知识点

**1. 数据库设计的三层**（L5 p4）——先分清自己在哪一层，Q3(a) 要的是 conceptual：

| 层 | 课件原话 | 干什么 | 谁关心 |
| --- | --- | --- | --- |
| **Logical Design** | "Create the database in a given DBMS." | 在具体 DBMS（如 SQLite）里建库 | L7–L10 |
| **Conceptual Design** | "Build a model **independent of the choice of DBMS**." | 建与 DBMS 无关的概念模型（ER 图） | **本讲 + L6** |
| **Physical Design** | "How to organise the storage in the hardware." | 硬件上的存储组织（索引/页/磁盘） | 不考 |

**2. 为什么需要 ER 建模**（L5 p6）：课件先给一张"全塞一起"的宽表 `University(sID, sName, sAge, mId, mName, lId, lName, lAge)`，然后问 "What are the potential primary keys? Is it a good database design? Why?"——答案：**不好**。学生选几门课就要重复存几遍学生信息（data duplication）、模块/讲师信息跟着学生行重复（redundancy）、新增一个还没人选课的模块没地方放（insertion anomaly）、改一个模块名要改多行（update anomaly）、大量空值（NULL）。ER 模型先画概念结构，再翻译成关系，正是为了避免这些。

**3. ER 模型三要素**（L5 p7–p8）：**Entities（objects or things of interest）**、**Attributes（properties）**、**Relationships（links between entities）**。ER 模型的两条卖点（p7）：① 是 **a conceptual view of the database**，② **independent of the choice of DBMS**，③ 还能 **identify some problems in a design**。

**4. Entity 实体**（L5 p9）：

- Entities = objects or things of interest：**physical things**（students, lecturers, employee, products）+ **abstract things**（modules, orders, projects）。
- **Entity type**：a group of objects with **same properties**，如 `Lecturer`；**Entity instance（occurrence）**：uniquely identifiable 的个体，如 **Yanwen Mao is an instance of Lecturer**。名词解释常考这一对。
- 画法（p11）：**boxes with rounded corners**（圆角矩形），盒子里写 entity type 名。

**5. Attribute 属性**（L5 p12–p14）：

- 定义：**facts, aspects, properties or other details about an entity**（学生有 ID/name，项目有 title/code）。
- 每个 attribute 有：**name**、**associated entity**、**domain of possible values**，且每个 instance 取 domain 里的一个值。
- 画法（p14）：**ovals**（椭圆），用线连到所属实体，名字写在椭圆里；主键属性通常**下划线**（L7 p9 的 ERD 里 `sID` 画了下划线）。

**6. Relationship 联系**（L5 p15–p19）：

- 定义：**associations between two or more entities**（每个学生选多门模块；每门模块由一位讲师教；每个员工为一家公司工作）。
- 一个 relationship 有四件东西要交代：**name**、**participating entities**、**degree**、**cardinality ratio**。
- **Relationship type vs instance**（p16）：type = 两个（或更多）entity type 之间的 association；instance = 从每个参与 entity type 各取一个实例组成的、可唯一识别的 association。例子：`Student(s1) — Studies(r1) — Module(m1)`。
- 画法（p19）：关系画成实体之间的**连线**，线上放**菱形（diamond box）**写关系名，**连线两端标 cardinality**（图上是 `One` / `Many`）。

**7. Degree of a relationship 联系的度**（L5 p17）：participating entity 的**个数**。两个例子：`A teacher teaches a particular course`（degree 2，binary）；`A module may have other modules as its prerequisites`（**degree 1，unary/self-referencing**）。⚠️ 别与关系的 degree（列数，L3 p10）混——同名不同物。

**8. Cardinality Ratio 基数比**（L5 p18）——ERD 8 分题的核心判断：

> Each entity instance in a relationship can participate in **zero, one or more than one** instance of that relationship. **We are not considering zero instance here.**

| 类型 | 课件例子 | 判读句 |
| --- | --- | --- |
| **1:1** | each lecturer has a **unique office**, and offices are all **single occupancy** | 两边都"一个对一个" |
| **1:M** | a lecturer **may tutor many students**, but each student has **exactly one tutor** | "一个 A 对多个 B，但每个 B 只对 1 个 A" |
| **M:M** | each student **takes several modules**, each module is **taken by several students** | 两边都"多个" |

- 判读口诀：**从题目句子的一侧往另一侧读**——"each student has exactly one tutor" 决定了 Student 端是 1；"a lecturer may tutor many students" 决定了 Lecturer 端是 M。**两个方向都要读**，缺一半就会把 1:M 画成 M:M。
- M:M 的麻烦（p18–p23）：关系模型里无法直接把 M:M 塞进两张表——所以 L6 p26–p29 要"拆"成两个 1:M + 一张连接表。

**9. Relational Model ↔ ER Diagram 对照表**（L5 p21–p22，背下来，翻译题直接用）：

| Relational Model | ER Diagram |
| --- | --- |
| Relation（表） | **Entity Type** |
| Tuple（行） | **Entity Instance** |
| Attribute（列） | **Attribute** |
| Primary Key | **Attribute**（主键属性加下划线） |
| Foreign Key | **1:M relationship** |

**10. ER 图 → 关系模式**（L5 p23）：每个 entity type 变成一张表；`Lecturer(lID, Name, Age)`、`Student(sID, Name, Age, lID)`——注意 **Student 表多出 `lID`**：这是 1:M 的 `Tutors` 关系"翻译"过来的**外键**，正好对应上表最后一行。M:M 的 `Studies` 在本讲**留了问号**（"How about M:M relationship between Student and Module?"），L6 给出答案。

## 套路

**套路 1 Q3(a) ERD 8 分的第一步：判基数（决定 8 分里最贵的 3 分）**

1. 把题面**逐句**拆成"主语—动词—宾语"三元组（L6 p5 的 nouns & verbs 法，下一讲细讲）。
2. 对每条三元组，**两个方向各问一次**："一个 A 能不能对多个 B？""一个 B 能不能对多个 A？"——都 multi ⇒ **M:M**；一 multi 一 single ⇒ **1:M**（方向记在 single 那端是 1）；都 single ⇒ **1:1**。
3. 在卷面上把基数写在**连线两端**（`1` / `M` / `N`），并在旁边写一句自然语言确认（如 "a lecturer tutors many students; each student has exactly one tutor"）。
4. **扣分点**：① 只看一个方向 ⇒ 把 1:M 画成 M:M；② 1:M 的 1 画在"多"的那端；③ 把 1:1 当 1:M（"each teacher provides exactly one topic"这类）；④ 编造题面没有的联系。

**套路 2 名词解释（entity type vs instance、degree、cardinality ratio，1–2 分）**

- 模板：`X is ...（英文一句）` + `for example, ...（课件例子）`。
- 高频：**entity type**（a group of objects with same properties, e.g. Lecturer）/ **entity instance**（a uniquely identifiable occurrence, e.g. Yanwen Mao is an instance of Lecturer）；**degree of a relationship**（the number of participating entities，e.g. `Tutors` 是 degree 2，`prerequisite` 是 degree 1）；**cardinality ratio**（每个实体实例可参与 0/1/多，但课件**不考虑 zero**，分 1:1、1:M、M:M）。
- **扣分点**：degree 与 cardinality 互换；把 degree of a relationship 答成"属性的个数"；举不出例子。

**套路 3 把 ER 图翻译成关系模式（Q2 小问 / 给 Q3(b) 铺路）**

1. 每个**实体**一张表：表名 = 实体名，列 = 属性，主键 = 下划线属性。
2. **1:M 关系**：把"1"端的**主键**加进"M"端表里做 FK（`Student` 表加 `lID`）。
3. **1:1 关系**：任选一端放另一端的主键做 FK + `UNIQUE`（课件没展开，标"通用口径"）。
4. **M:M 关系**：**必须新建一张表**，主键 = 两端主键的组合，外加关系自身的属性（如 `Studies(sID, mCode)`）——具体步骤见 L6 套路。
5. **扣分点**：① 忘了把 1 端主键塞进 M 端；② M:M 时硬塞一个 FK 进实体表（结果丢配对关系）；③ 连接表漏主键。

**套路 4 解释"为什么宽表设计不好"（1–3 分简答，p6 口径）**

1. 点出重复：学生选 N 门课，学生信息重复 N 遍 ⇒ **data redundancy / duplication**。
2. 点出异常：改一个模块名要改多处（**update anomaly**）、新模块没选课就无处安放（**insertion anomaly**）、删掉最后一个选课学生连模块也没了（**deletion anomaly**）；课件没给这三个术语，用词标"通用口径"。
3. 点出空值与键歧义：宽表里 potential primary key 不唯一（sID? mId? 组合？），NULL 泛滥。
4. 收尾：ER 模型把结构拆成 entity + relationship，独立于 DBMS，能在**建表之前**发现问题（p7）。

## 格式

**格式 1 · ERD 符号速查（画图题先列表确认符号）**

| 成分 | 画法（课件） | 出处 |
| --- | --- | --- |
| Entity type | **boxes with rounded corners**，盒内写类型名 | L5 p11 |
| Attribute | **ovals**，用线连到实体；主键属性名下加**下划线** | L5 p14、L7 p9 |
| Relationship | 实体之间的连线，线上**菱形**写关系名 | L5 p19 |
| Cardinality | 连线**两端**标 `1` / `M`（或 `1..1` / `0..*`） | L5 p19–p20 |

**格式 2 · 一句一关系的"基数确认句"（写在 ERD 旁边，阅卷人按句给分）**

> Lecturer —**1:M**— Tutors —**M:1**— Student：
> "A lecturer may tutor **many** students, but each student has **exactly one** tutor."（p18）

- 卷面写法建议：ERD 图右侧列一个 **Relationships** 小表，列 `Relationship | Entities | Cardinality | Justification`，一句话一行的 justifications 就是 8 分题里"list all assumptions"的雏形。

**格式 3 · ER → Relation 的三条规则（写在答案文字里）**

| 规则 | 做法 | 例（p23 的图） |
| --- | --- | --- |
| R1 实体 | entity type → 一张表，属性 → 列，下划线属性 → PK | `Lecturer(lID, Name, Age)` |
| R2 1:M | "1"端 PK 作为 FK 放进"M"端表 | `Student(sID, Name, Age, lID)` |
| R3 M:M | 新建连接表，PK = 两实体 PK 组合，关系属性入表 | `Studies(sID, mCode)` |

**格式 4 · 名词解释标准答案（照抄即得满分）**

- **Entity type**: a group of objects with the same properties, e.g. `Lecturer`. **Entity instance**: a uniquely identifiable occurrence of an entity type, e.g. `Yanwen Mao` is an instance of `Lecturer`.（p9）
- **Degree of a relationship**: the number of participating entities, e.g. the binary relationship `Tutors` has degree 2, while a `prerequisite` relationship on `Module` has degree 1.（p17）
- **Cardinality ratio**: the number of relationship instances an entity instance can participate in; three types — **1:1, 1:M, M:M**; zero participation is not considered.（p18）

### 自测

**自测 1（判基数，3 分）**：判断下列关系的 cardinality ratio，并各写一句判读理由：(a) each lecturer has a unique office, and offices are all single occupancy；(b) a lecturer may tutor many students, but each student has exactly one tutor；(c) each student takes several modules and each module is taken by several students。

> **解答**：(a) **1:1**——一位讲师只有一个办公室，一个办公室只住一位讲师；(b) **1:M**——讲师端 1、学生端 M（每个学生恰好一位导师）；(c) **M:M**——学生选多门、模块被多人选。依据 p18 的三种类型；判断时**两个方向都要读**。

**自测 2（ER→关系，3 分）**：把 `Lecturer —1:M Tutors— Student` 与 `Student —M:M Studies— Module` 翻译成关系模式（属性：Lecturer(lID, Name, Age)、Student(sID, Name, Age)、Module(mCode, Title)）。

> **解答**：`Lecturer(lID, Name, Age)`；`Student(sID, Name, Age, **lID**)`——1:M 把 1 端主键 `lID` 作为 FK 放进 M 端；`Module(mCode, Title)`；`Studies(**sID, mCode**)`——M:M 必须新建连接表，主键为两端主键的组合（p23 + L6 p29）。若 `Studies` 还带属性（如成绩 `mark`），就加在连接表里。

**自测 3（名词解释，2 分）**：Distinguish between an **entity type** and an **entity instance**, and state the **degree** of the relationship `Tutors` in the University ER diagram.

> **解答**：Entity type 是一组具有相同属性的对象（如 `Lecturer`）；entity instance 是该类型下一个可唯一识别的具体个体（如 `Yanwen Mao` 是 `Lecturer` 的一个 instance）（p9）。`Tutors` 连接 `Lecturer` 与 `Student` 两个实体类型，participating entities 数为 2，故 **degree = 2（binary relationship）**（p17）；对比 `Module` 上的 prerequisite 关系 degree = 1。

---

# L6 Draw ER Diagram · 从英文描述画 ER 图

> 对应讲义 `LSDBI_006`（38 页）｜卷面锚点：**Q3(a) ERD 8 分（三卷必考）**｜定义见 [[definition#L6 Draw ER Diagram|L6 定义]]

## 知识点

**1. 这一讲要解决的问题**（L6 p1）：前面学过 relational model（数据模型）与 ER model（设计模型），但"**the design is not given to us in most of the situation**"——需要把**英文问题描述翻译成 ERD**。p2 的学习目标就是 Q3(a) 的四条：draw ERD from description、处理 M:M、处理 1:1、convert ERD to relations。

**2. 从描述到模型的四条通用规则**（L6 p4）：

| 英文成分 | 对应 ER 成分 | 课件原话 |
| --- | --- | --- |
| **Nouns**（名词） | **Entities** 或 **Attributes** | "Since entities are things or objects, they are likely to be nouns." |
| **Nouns**（名词，描述性质） | **Attributes** | "Attributes are facts or properties, they are often nouns as well." |
| **Verbs**（动词） | **Relationships** | "Verbs often describe relationships between entities." |
| **数量词 / every-each / several、a number of** | **Cardinality ratio** | 决定 1:1 / 1:M / M:M（L5 p18 的判读法） |

- 注意 p8 的原话："**Note: not all the verbs will be used.**"——动词表里只有能成为"实体之间关联"的才画成 relationship（如 Offers、Includes、Enrols、Takes、Teaches、Employs、Tutors），像 "has" 这种往往只是属性归属。

**3. 课件完整演示：University 问题**（L6 p3 的描述 → p9–p25 的图）。这段描述是 Q3(a) 的标准体裁，值得逐句背结构：

> "A department offers several courses. A number of modules make up each course. Each module can be included in multiple courses. Students enroll in a particular course and take modules towards the completion of that course. Each module is taught by a lecturer from the appropriate department (several lecturers work in the same department), and each lecturer tutors a group of students. Each student has only one tutor. A lecturer can teach more than one module but can work only in one department. All departments have their unique department IDs and names. Each course and module has its code and name. All students and lecturers have their IDs, names and age."

推理链（p8–p25）：

1. **找名词**（p8）：Department, Course, Module, Student, Lecturer, ID, Name, Code, Age ⇒ **实体**取前五个，**属性**取 ID/Name/Code/Age（"ID, Name, Code, Age"是属性类名词）。
2. **找动词**（p8）：Offers, Make up, Included in, Enroll, Take, Taught by, Work in, Tutors, Has, Teach, Work ⇒ 逐一决定要不要建 relationship。
3. **画实体**（p9）：五个圆角矩形，先按"上 Department、中 Course/Module/Lecturer、下 Student"排开，留出连线空间。
4. **逐句加关系 + 标基数**（p10–p23）：

| 原句 | 关系名 | 连接 | 基数 |
| --- | --- | --- | --- |
| A department offers several courses | **Offers** | Department–Course | 1:M |
| A number of modules make up each course; each module included in multiple courses | **Includes** | Course–Module | **M:M** |
| Students enroll in a particular course | **Enrols** | Course–Student | 1:M（一门课多个学生，一个学生只属于一门课） |
| Students take modules | **Takes** | Student–Module | **M:M** |
| Each module is taught by a lecturer | **Teaches** | Lecturer–Module | 1:M（一位讲师教多门模块，一门模块由一位讲师教） |
| Several lecturers work in the same department | **Employs** | Department–Lecturer | 1:M |
| Each lecturer tutors a number of students; each student has only one tutor | **Tutors** | Lecturer–Student | 1:M（一位导师带多个学生，一个学生只有一个导师） |

5. **加属性**（p24–p25）：Department(ID, Name)、Course(Code, Name)、Module(Code, Name)、Student(ID, Name, Age)、Lecturer(ID, Name, Age)。
6. **主键下划线**（p36）：`Department.ID`、`Course.Code`、`Module.Code`、`Student.ID`、`Lecturer.ID` 都画下划线。

**4. M:M 为什么难表示**（L6 p26–p27）：课件先问 "How to represent M:M Relationship between Students and Modules?"，接着给出一张**把 mCode 塞进 Student 表**的反面教材：

| Student(sID, sName, Age, mCode) | | | |
| --- | --- | --- | --- |
| 1001 | Jack Smith | 20 | DBI |
| 1001 | Jack Smith | 20 | PRG |
| 1001 | Jack Smith | 20 | IAI |
| 1002 | Anne Jones | 19 | PRG |
| 1002 | Anne Jones | 19 | VIS |
| 1002 | Anne Jones | 19 | VIS |

两个致命问题：① **单元格只能放一个值**（违反 L3 p13 的单值性）——一个学生选三门课，`mCode` 一格放不下，只能**整行重复**；② 学生信息（姓名/年龄）跟着选课数**成倍重复**（data duplication），改个名字要改多行。这就是 p26 说的 "M:M Relationships are **very difficult to represent** in a database"。

**5. 拆 M:M：加一个连接实体**（L6 p28–p29）：

> "We can split a M:M relationship into **two 1:M relationships**. **An additional entity is required.**"

```
Module ——1:M—— Enrollment ——M:1—— Student
```

p29 的表：`Enrollment(ID, sID, mCode)`——每条选课记录一行，`ID` 是它自己的主键（或 `(sID, mCode)` 复合主键）；`Student`、`Module` 两张原表回到干净的单值状态。连接实体上还能挂关系自身的属性（如成绩 `mark`），这是"塞进任何一端都表达不了"的信息。

**6. 1:1 的冗余与合并**（L6 p33–p35）：

- 判据（p33）：若 A、B 之间是 **1:1**，且 "**every A is related to a B and every B is related to an A**"（每个供应商都有地址、没有不与供应商关联的地址），则该 relationship **redundant**。
- 处理（p34）：**merge the two entities** into a single entity，新实体拥有两者全部属性——课件用 `A(a,b,c)` 与 `B(x,y,z)` 合并成 `AB(a,b,c,x,y,z)` 演示。
- 例子（p35）：Supplier 与 Address 是 1:1 且互不可缺 ⇒ 合成一个 Supplier 实体，地址的 Street / City / Postcode 变成 Supplier 的属性（p32 的 ER 图里本来有独立的 Address 实体，合并后消失）。

**7. Products 例子（第二个完整演示，p30–p35）**：描述里 "Each supplier can provide multiple products. Each type of product can only be supplied by its corresponding supplier. Each address corresponds to one particular supplier and each supplier can only have one address." ⇒ 实体 **Product / Supplier / Address**；关系 **Supplier–Product: 1:M**（`Provide`）、**Supplier–Address: 1:1**（`Has`）；属性 Description/Price/Name/Phone Number/Street Address/City Name/Postcode。再按 p35 把 1:1 合并成 Supplier 带地址属性。

**8. 卷面口径（L6 p37，几乎就是 Q3(a) 的题面）**：

> - Identify the entities, attributes, relationships, and cardinality ratios **from the description**.
> - Draw an entity-relationship diagram showing the items you identified.
> - Many to many relationships are hard to represent in database. **Explain the nature of these problems, and describe how they may be solved.**

**9. 画图 Hints**（L6 p38，卷面分也在这几句里）：**Be Organised**（"If we can't read it, how can we mark it?"）；**Summarise the rules**（如"实体可以有属性，但属性没有更小的部分"）；这是需要练习的技能，第一次很少能一次画对。

## 套路

**套路 1 Q3(a) ERD 8 分的六步流水线（三卷通用）**

1. **划名词、划动词**（L6 p5/p8）：在题面上用两种记号标出——名词候选实体/属性、动词候选关系、数量词标基数。**先把"ID / name / code / age / price / address"这类词归到属性**，不要建成实体。
2. **定实体**：能独立存在、有多个实例、有自己属性的名词 ⇒ 实体（`Student`、`Team`、`Paper`…）。属性放不下的"复合信息"（地址由 street/city/postcode 组成）要么建实体、要么拆成多列。
3. **逐句加关系并当场标基数**：每句只处理一条，写完立刻在两端标 `1` / `M`，**两个方向各读一遍**（L5 p18 口诀）。有 "each X has exactly one Y" ⇒ X 端是 1。
4. **加属性 + 主键下划线**（L6 p36）：每个实体至少一个能唯一标识的属性；题面给的 unique ID 直接用。
5. **拆 M:M**（L6 p28–p29）：每个 M:M 加一个**连接实体**，变成两个 1:M；连接实体自己的主键写清楚（复合键或自增 ID）。
6. **处理 1:1**（L6 p33–p35）：若两边互相"必有且只有一个"，合并成一个实体；否则任选一端放 FK + UNIQUE。
7. **写假设清单**：题面说 "it is expected that you make reasonable assumptions... Assumptions should be written down" ⇒ 卷面最后列 `Assumptions`，例如"每个 team 恰好分配到一个 topic""teacher 性别用 TEXT 存储"。

**套路 2 解释 M:M 问题（2–3 分小问，p26/p37 原题）**

三步写法，一步一句：

1. **问题本质**：关系模型的单元格是单值的（atomic），而 M:M 要求"一个学生对应多门模块"，塞进一张表只能**整行重复**；重复带来 **data duplication** 与更新异常（改名要改多行）。
2. **课件反例**：Student 表里 `1001 Jack Smith 20 DBI/PRG/IAI` 三行，学生信息重复三遍（p27）。
3. **解法**：把一个 M:M 拆成**两个 1:M**，**新增连接实体** `Enrollment`（p28–p29），其属性为两端主键 + 关系自身属性；此时每张表每格单值、无重复。

**套路 3 1:1 关系的处理（1–2 分或画图时顺手）**

- 判"冗余 1:1"：**every A is related to exactly one B, and every B to exactly one A**（p33）。
- 冗余 ⇒ **merge**（p34–p35）：把 B 的属性并进 A，删掉 B 实体与那条关系。
- 不冗余（允许 A 没有 B）⇒ 保留两个实体，在任一端加 FK + `UNIQUE`（课件未展开这种写法，标"通用口径"）。

**套路 4 把 ERD 落成 DDL（为 Q3(b) 8 分铺路）**

- 每个实体一张表；1:M 把 1 端主键放 M 端；M:M 的连接实体单独一张表，**复合主键 = 两端主键**、**两个外键**；
- 冗余 1:1 合并后的实体直接按属性建表；
- 主键全部标 `PRIMARY KEY`，外键全部标 `FOREIGN KEY ... REFERENCES ...`（详见 L7 套路与格式）。

**扣分点汇总（Q3(a) 8 分）**

| 扣分点 | 后果 |
| --- | --- |
| 漏实体（把"topic""review"这类有独立属性的东西只当属性） | 每漏一个实体约 −1 |
| 关系方向或基数标反（1:M 画成 M:1、M:M 画成 1:M） | 每条约 −1，8 分里通常有 3 分在基数 |
| M:M 没拆（2022 卷明写 "Reduce all Many to Many relationships … to 1 to Many"） | 直接扣"拆解"分，且 Q3(b) DDL 跟着错 |
| 主键没下划线 / 没标 PK | −1 |
| 图不可读（线交叉、实体挤在一起、箭头不明） | 阅卷成本上升，容易连带丢分（p38 "If we can't read it, how can we mark it?"） |
| 漏写 Assumptions | 题面明确要求，可能 −1 |

## 格式

**格式 1 · ERD 卷面的版面（8 分题的"排版分"）**

1. **主图**：实体用**圆角矩形**、属性用**椭圆**、关系用**菱形 + 连线**；实体按层次摆放（如 Department 在上、Course/Module 在中、Student/Lecturer 在下），连线尽量不交叉。
2. **基数标注**：每条连线两端写 `1` / `M`（也可写 `1..1` / `0..*`，但**全卷统一一种**）。
3. **下方文字表**：`Entity | Attributes | Primary key` 与 `Relationship | Between | Cardinality` 两张表——图上看不清的地方靠表补，也方便阅卷人核对。
4. **Assumptions 列表**：题面要求 "list all assumptions" 时，逐条编号写。

**格式 2 · Mermaid 速记（练习时在 Obsidian 里画，考场上手绘同样的结构）**

```mermaid
erDiagram
    DEPARTMENT ||--o{ COURSE : offers
    DEPARTMENT ||--o{ LECTURER : employs
    COURSE }o--o{ MODULE : includes
    LECTURER ||--o{ MODULE : teaches
    LECTURER ||--o{ STUDENT : tutors
    STUDENT }o--o{ MODULE : takes
```

`||--o{` 读作"1 对多"；`}o--o{` 是"多对多"（必须拆）。拆完 M:M 之后：

```mermaid
erDiagram
    STUDENT ||--o{ ENROLMENT : has
    MODULE  ||--o{ ENROLMENT : "is taken in"
```

**格式 3 · 关系小表的写法（照抄）**

| Relationship | Between | Cardinality | Justification（题面原句缩写） |
| --- | --- | --- | --- |
| Offers | Department – Course | 1:M | "a department offers several courses" |
| Includes | Course – Module | M:M | "each module can be included in multiple courses" |
| Teaches | Lecturer – Module | 1:M | "each module is taught by a lecturer" |
| Tutors | Lecturer – Student | 1:M | "each student has only one tutor" |

**格式 4 · 拆 M:M 的落表（ERD 一张图 + DDL 对应）**

```sql
CREATE TABLE Enrollment (
    ID    INTEGER PRIMARY KEY,          -- 连接实体自己的主键
    sID   INTEGER NOT NULL,             -- 指向 Student
    mCode TEXT    NOT NULL,             -- 指向 Module
    FOREIGN KEY (sID)   REFERENCES Student(sID),
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
);
```

或者把主键换成复合键 `PRIMARY KEY (sID, mCode)`（两者都对，**但题面若给 Enrollment 自己的 ID 就用 ID**）。

### 自测

**自测 1（名词动词法，3 分）**：用 L6 p3 的 University 描述，列出全部 entities 与 attributes，并指出哪两个 relationship 是 M:M。

> **解答**：Entities = Department, Course, Module, Student, Lecturer；Attributes = ID, Name, Code, Age（p8）。M:M 有两个：**Course–Module（Includes）**（"a number of modules make up each course" + "each module can be included in multiple courses"）与 **Student–Module（Takes）**（"students take modules" + 每个学生选多门；按 p26 的语境，模块也被多人选）。其余 Offers / Enrols / Teaches / Employs / Tutors 都是 1:M。

**自测 2（M:M 问题与解法，4 分）**：Explain why a many-to-many relationship is hard to represent in a relational database, and describe how it can be solved.

> **解答**：关系模型的每个单元格只能存一个值，而 M:M 表示"一个学生对应多门模块"，若把 `mCode` 塞进 Student 表，只能让整行重复（p27：Jack Smith 三行），造成 data duplication 与更新异常。解法是**把一个 M:M 拆成两个 1:M** 并**新增连接实体**（p28–p29）：`Enrollment(sID, mCode)` 或 `Enrollment(ID, sID, mCode)`，主键为复合键或自增 ID，另加两个外键指向 Student 与 Module；关系自身的属性（如成绩）也放连接实体上。

**自测 3（1:1 合并，2 分）**：In the Products example, why can Supplier and Address be merged into one entity? What happens to the ER diagram after merging?

> **解答**：Supplier 与 Address 是 **1:1**，且每个 supplier 都有地址、没有不与 supplier 关联的地址 ⇒ 该 relationship **冗余**（p33），可以把两个实体**合并**成一个，新实体拥有两者全部属性（p34）。合并后 ER 图里 **Address 实体与 Has 关系消失**，`Street / City Name / Postcode` 变成 Supplier 的属性（p35）。

---

# L7 SQL 1: CREATE and DROP · 建表与删表（DDL）

> 对应讲义 `LSDBI_007`（35 页）｜卷面锚点：**Q3(b) DDL 8 分（三卷必考）**｜定义见 [[definition#L7 SQL 1 Create and Drop|L7 定义]]

## 知识点

**1. DBMS 回顾**（L7 p3）：DBMS 是 "a **collection of programs** that allows users to create, manage, and interact with a database"，提供结构化组织、查询语言（通常是 SQL）、管理接口（CLI）、给应用的 API，以及 security / concurrency control / transaction management / crash recovery。例子：**SQLite、MariaDB、MySQL**（与 L2 p11 的清单合并即可，不必背全）。

**2. SQL 的三句话**（L7 p4）：

- SQL 是管理关系数据库的**标准语言**，基于 Codd 1970 的关系模型。
- SQL 是 **declarative** 的：**"specifying what to do, not how to do it"**——这一句在解释"为什么 SQL 不用写循环/索引"时直接引用。
- **"Statements may not be executed in the order written, though there are rules about their declaration."**——这是 L10「查询执行顺序」的伏笔：**写得早 ≠ 跑得早**。

**3. SQL 子语言**（L7 p6；本讲只分三种，与 L2 p9 的四种并存，答题以题目问法为准）：

| 子语言 | 课件定义（L7 p6） | 典型语句 |
| --- | --- | --- |
| **DDL** | 创建/修改 database objects（表、索引），"defines the **structure and organisation** of data" | `CREATE` / `ALTER` / `DROP` |
| **DML** | 插入、检索、修改数据 | `INSERT` / `SELECT` / `UPDATE` / `DELETE` |
| **DCL** | 管理 security 与 concurrent access，授予/收回权限、处理事务 | `GRANT` / `REVOKE` / `COMMIT` / `ROLLBACK` |

**4. 术语对照表（L7 p7，Q3(b) 前先对齐词汇）**

| Relations | ER Diagrams | Relational Databases |
| --- | --- | --- |
| Relation | Entity | **Table** |
| Tuple | Instance | **Row** |
| Attribute | Attribute | **Column / Field** |
| Foreign Key | M:1 Relationship | **Foreign Key** |
| Primary Key | Attribute（下划线） | **Primary Key** |

注意课件把 FK 对到 **M:1 relationship**——反过来读就是"1:M 关系落成表时，FK 放在 M 端"（与 L6 一致）。

**5. ERD → 关系数据库的四步**（L7 p8，整讲骨架）：

1. **Translate entities into tables**（实体 → 表）
2. **Translate attributes into columns**（属性 → 列）
3. **Assign data types to columns to approximate attribute domains**（类型 ≈ 域）
4. **Translate relationships into foreign keys**（关系 → 外键）

**6. 一个表的四步施工（L7 p9–p13，用 Student 演示）**——需求原文：

> - Student IDs must be **unique and cannot be NULL**.
> - Addresses are **optional and can be NULL**.
> - If not specified, the Year of study **defaults to 1**.

| 步 | 做什么 | 课件要点 |
| --- | --- | --- |
| Step 1（p10） | `CREATE TABLE Student( ... );` | **每条语句以分号 `;` 结尾** |
| Step 2（p11） | 属性变列：`sID, sName, sAddress, sYear` | 列之间用逗号，**最后一列后面不能有逗号** |
| Step 3（p12） | 加类型：`sID INTEGER`、`sName VARCHAR(50)`、`sAddress VARCHAR(255)`、`sYear INTEGER` | 可以写 `--` 单行注释、`/* */` 多行注释 |
| Step 4（p13） | 加约束：`sID INTEGER PRIMARY KEY`、`sName VARCHAR(50) NOT NULL`、`sYear INTEGER DEFAULT 1` | **inline**（贴列写）与 **named**（`CONSTRAINT pk_student PRIMARY KEY (sID)`）功能等价，named 便于以后引用 |

**7. 约束（L7 p14–p15）**：约束是"impose rules on the data"，保证 consistent / accurate / reliable。四种必会：**PRIMARY KEY、FOREIGN KEY、UNIQUE、NOT NULL**（还有 CHECK、DEFAULT 在 p31 的清单里）。

- **PRIMARY KEY**：唯一标识每行、**不能含 NULL**；**UNIQUE**：值各不相同，但**可以含 NULL**。
- **SQLite 的坑（p15 原话）**："SQLite allows NULL in PRIMARY KEY columns **unless** it's an INTEGER PRIMARY KEY, WITHOUT ROWID table, STRICT table, or the column is explicitly NOT NULL." 课件自己的结论："for simplicity, it's best to think of PRIMARY KEY as generally **not allowing NULL values**." ⇒ 考试按标准写"PK 不含 NULL"，**但知道 SQLite 有这个例外**（附录 A 记为坑）。

**8. 数据类型（L7 p16–p19）**：

| 类别 | 类型 | 例 |
| --- | --- | --- |
| Numeric | `INTEGER`、`REAL`、`NUMERIC` | 1, 2, 3 / 1.0, 2.5, 3.1415 |
| Character | `CHAR(n)` 定长、`VARCHAR(n)` 变长、`NCHAR/NVARCHAR`（Unicode） | `CHAR(2): 'ab'`、`VARCHAR(5): 'abcd'` |
| String | `VARCHAR`、`TEXT` | `TEXT` 无长度上限 |
| Date/time | `DATE`（`YYYY-MM-DD`）、`TIME`、`TIMESTAMP` | `'2018-10-01'` |

- **Data types are DBMS dependent**（p16）：不同 DBMS 支持/实现不同，卷面用标准 SQL 类型即可。
- **SQLite 的 dynamic typing**（p18）：SQLite 把类型绑在**值**上而不是列上，"You can store a string in a column defined as an integer"，SQLite 会按 **type affinity** 规则尝试转换或按文本存。
- **SQLite 五种 affinity**（p19）：**TEXT / NUMERIC / INTEGER / REAL / BLOB**；**SQLite 没有专门的 DATE/DATETIME 类型**——日期通常存成 TEXT（ISO-8601）、REAL（Julian day）或 INTEGER（Unix time）。
- 因此 Q3(b) 里写 `VARCHAR(50)` 在 SQLite 里也能跑（落到 TEXT affinity），**卷面按标准写 VARCHAR/INTEGER/CHAR(n) 即可**。

**9. Module 表（L7 p20–p21）**：需求 "each module is identified by a **unique 8-character code**, along with a title and its associated credit value" ⇒

```sql
CREATE TABLE Module (
    mCode CHAR(8) PRIMARY KEY,
    mTitle VARCHAR(100) NOT NULL,
    mCredits INTEGER NOT NULL DEFAULT 10
);
```

- `CHAR(8)` 体现"定长 8 字符"；`DEFAULT 10` 体现 p21 的 DEFAULT 子句（不写就用默认值）。

**10. 关系落成外键（L7 p22–p23）**：

- 已有 `Student`、`Module` 两表，**Student–Module 是 M:M** ⇒ 需要**第三张表 Enrolment** 表示两者关系，两列：`sID`（FK → Student 的 PK）、`mCode`（FK → Module 的 PK）。
- **FK 的硬规则（p23）**："A foreign key must reference a **UNIQUE column** in the referenced table, **otherwise foreign key constraints cannot be enforced**." ⇒ 父表被引用的列必须是 **PRIMARY KEY 或 UNIQUE**。
- p23 同时给出两条映射：**M:1 → FK 放在 many 表**；**M:M → split into two 1:M，用 link / junction table**。

**11. Enrolment 的完整 DDL（L7 p24–p25）**——M:M 落表的教科书答案：

```sql
CREATE TABLE Enrolment (
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    -- Composite Primary Key
    PRIMARY KEY (sID, mCode),
    -- Specify that sID is a foreign key
    FOREIGN KEY (sID)
        -- References the Student table
        REFERENCES Student(sID),
    FOREIGN KEY (mCode)
        REFERENCES Module(mCode)
);
```

- `FOREIGN KEY (...)` 声明引用列，`REFERENCES 表(列)` 指定**被引用的表与列**；被引用列必须是 **PRIMARY KEY 或 UNIQUE**（p25 再强调一次）。

**12. 参照完整性约束（L7 p27–p28）**：

- ⚠️ **SQLite 默认不检查外键**（p27 原话 "By default, SQLite does not enforce foreign key constraints"）⇒ 必须执行 **`PRAGMA foreign_keys = ON;`**，否则 FK/CASCADE/RESTRICT 全部形同虚设。PRAGMA 是 SQLite 特有的"修改运行参数 / 查看内部属性 / 控制执行环境"的命令。
- 三种 RI 选项（p27）：**RESTRICT** 阻止破坏 RI 的更新/删除；**CASCADE** 自动更新/删除关联行；**SET NULL** 把关联行的 FK 置 NULL。
- p28 的完整写法（**named constraint**，注意 `ON UPDATE` 与 `ON DELETE` 各一行）：

```sql
CREATE TABLE Enrolment (
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    PRIMARY KEY (sID, mCode),
    CONSTRAINT en_fk1
        FOREIGN KEY (sID) REFERENCES Student(sID)
        -- If a student is deleted, delete their enrolments
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT en_fk2
        FOREIGN KEY (mCode) REFERENCES Module(mCode)
        -- If a module is deleted, delete all associated enrolments
        ON UPDATE CASCADE
        ON DELETE CASCADE
);
```

**13. DROP TABLE**（L7 p29）：`DROP TABLE [IF EXISTS] table-name;`——**删表且删数据、没有 undo**。带 `IF EXISTS` 可避免表不存在时报错。**FK 约束可能阻止删除**：要先删"引用方"（子表），再删被引用方（父表）；SQLite 还要先 `PRAGMA foreign_keys = ON;`（否则约束不生效）。例：`DROP TABLE Student;` / `DROP TABLE IF EXISTS Student;`。

**14. 参考语法速查（L7 p31–p32，写 DDL 时当模板看）**

- 列定义：`col-name col-def`，其中 col-def 可依次含 `[NULL | NOT NULL]`、`[DEFAULT default_value]`、`[AUTO_INCREMENT]`、`[UNIQUE]`、`[PRIMARY KEY]`。
- 表级约束：`CONSTRAINT name FOREIGN KEY (col1, col2, ...) REFERENCES table-name (col1, col2, ...) ON UPDATE ref_opt ON DELETE ref_opt`，`ref_opt` ∈ `RESTRICT | CASCADE | SET NULL | SET DEFAULT`。

**15. SQLite dot commands**（L7 p33，实验/调试用，卷面不写）：`.help`、`.tables`（列表）、`.import`（导入）、`.read`（执行脚本）、`.schema`（看表结构）、`.quit`。

**16. 课后练习**（L7 p34）：Pilot Qualification Database——"A pilot can be qualified to fly **multiple** aircraft, and an aircraft can be flown by **many** pilots. All pilots must have a name and age. All pilots begin with **1 year of experience** (from training). All aircraft must have all attributes." ⇒ 典型 M:M（Pilot–Aircraft，连接表 Qualification）+ `DEFAULT 1` 的 experience。见自测 3。

## 套路

**套路 1 Q3(b) DDL 8 分：从 ERD 落库七步**

1. **读需求、补假设**：题面说 "Sensible referential integrity constraints should be assumed if they are not clearly described" ⇒ 先在草稿写 3–5 条 Assumptions（谁引用谁、删父行怎么办、哪些列 NOT NULL），答完附在末尾。
2. **定表**：每个实体一张表；**M:M 建连接表**（表名用题面的动词/名词，如 `Allocation`、`Review`、`Enrolment`）。
3. **定列与类型**：ID 用 `INTEGER`；名字/标题用 `VARCHAR(n)` 或 `TEXT`；定长代码用 `CHAR(n)`（如 `mCode CHAR(8)`）；数值用 `INTEGER/REAL`；日期 `DATE`。**每列都写类型**（题面要求 "Write the necessary SQL code"）。
4. **定主键**：单列 `PRIMARY KEY`；连接表用**复合主键** `PRIMARY KEY (a, b)`；每个表都必须有 PK。
5. **定外键**：1:M ⇒ FK 放 M 端；M:M 连接表 ⇒ 两个 FK；每个 FK 写 `REFERENCES Parent(pk)`。
6. **定 ON DELETE / ON UPDATE**：要"删父带子"就 `CASCADE`；"有子不许删"就 `RESTRICT`；"断链保留记录"就 `SET NULL`。**至少给关键的一两个 FK 配 ON DELETE**，这是 8 分里的"referential integrity"分。
7. **建表顺序**：父表在前、子表在后（否则 FK 找不到父表）；SQLite 记得 `PRAGMA foreign_keys = ON;`（若题目环境是 SQLite，写上不扣分，还可能加分）。

**2. 为什么 FK 必须指向 UNIQUE / PK（1–2 分简答）**

> A foreign key must reference a **UNIQUE** column (typically the primary key) in the referenced table; otherwise the DBMS cannot tell **which single row** the referencing value is supposed to match, so the constraint **cannot be enforced**.（L7 p23/p25）

**3. SQLite 外键坑（易错点，写作/排错题都可能问）**

- 现象：`FOREIGN KEY` 写了、插入非法值却不报错、删父行也不报错。
- 原因：**SQLite 默认不强制 FK**（L7 p27）。
- 解法：连接后立刻 `PRAGMA foreign_keys = ON;`；再用非法 INSERT / DELETE 验证约束真的生效。

**4. DROP TABLE 的顺序题（1–2 分）**

- 若 `Enrolment` 引用 `Student`：先 `DROP TABLE Enrolment;` 再 `DROP TABLE Student;`（**先删子表**）。
- 加 `IF EXISTS` 防"表不存在"报错；`DROP` 不可撤销（p29）。

**扣分点汇总（Q3(b) DDL 8 分）**

| 扣分点 | 说明 |
| --- | --- |
| 漏 `PRIMARY KEY` | 题面明文 "Be certain to indicate primary keys" |
| 漏 `FOREIGN KEY ... REFERENCES` | 同上，"referential integrity constraints" |
| FK 指向非唯一列 | 语法/语义错，父表被引用列必须 PK/UNIQUE（p23） |
| 漏 `NOT NULL`（题面说必须有的属性） | 如 "unique staff ID" 应 `NOT NULL` |
| 连接表用单列主键/漏复合键 | M:M 拆解不完整，Q3(a) 也会连带扣 |
| 建表顺序子表在前 | 在真 DBMS 里会报 "no such table" |
| 类型缺失或全用 `TEXT` | "Assign types to approximate domains" 是四步之一（p8） |
| 未写 Assumptions | 题面要求，漏写 −1 风险 |
| SQLite 忘了 `PRAGMA foreign_keys = ON;` | 若题目要求 SQLite 可执行脚本，约束不生效 |

## 格式

**格式 1 · CREATE TABLE 语法速查卡（背这张卡，8 分题照填）**

```sql
CREATE TABLE 表名 (
    列名 类型 [NOT NULL] [DEFAULT 值] [UNIQUE] [PRIMARY KEY],
    ...
    [CONSTRAINT 约束名] PRIMARY KEY (列1, 列2),                          -- 复合主键
    [CONSTRAINT 约束名] FOREIGN KEY (列1) REFERENCES 父表(父列)
        [ON UPDATE CASCADE | RESTRICT | SET NULL]
        [ON DELETE CASCADE | RESTRICT | SET NULL],                      -- 可写多行
    [CONSTRAINT 约束名] UNIQUE (列1, 列2),                              -- 复合唯一
    [CONSTRAINT 约束名] CHECK (条件)                                    -- p31 清单外，通用口径
);
```

- **每个列定义 = 列名 + 类型 +（可选）该列的简单约束**；单列 PK/UNIQUE/NOT NULL/DEFAULT 可以贴列写。
- **复合主键、所有 FK、复合 UNIQUE 必须写表级**（括号列表形式）。
- 语句以 `;` 结尾；列间逗号，**最后一列后不加逗号**。

**格式 2 · Q3(b) 满分模板（以 Student–Module–Enrolment 为例）**

```sql
PRAGMA foreign_keys = ON;          -- SQLite：不写这行 FK 不生效（L7 p27）

CREATE TABLE Student (             -- 父表先建
    sID      INTEGER PRIMARY KEY,
    sName    VARCHAR(50) NOT NULL,
    sAddress VARCHAR(255),         -- optional ⇒ 允许 NULL
    sYear    INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE Module (
    mCode    CHAR(8) PRIMARY KEY,  -- unique 8-character code（L7 p21）
    mTitle   VARCHAR(100) NOT NULL,
    mCredits INTEGER NOT NULL DEFAULT 10
);

CREATE TABLE Enrolment (           -- M:M 的连接表
    sID   INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    mark  INTEGER,
    PRIMARY KEY (sID, mCode),      -- 复合主键 = 两端主键组合
    CONSTRAINT en_fk1
        FOREIGN KEY (sID) REFERENCES Student(sID)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT en_fk2
        FOREIGN KEY (mCode) REFERENCES Module(mCode)
        ON UPDATE CASCADE ON DELETE RESTRICT
);
```

卷面排版建议：**每张表一条 `CREATE TABLE`，表间空一行**；FK 的 `ON DELETE/ON UPDATE` 各占一行；表名/列名与题面用词一致（阅卷人按题面核对）。

**格式 3 · Assumptions 的写法（Q3(b) 常配套）**

> **Assumptions.**
> 1. Every primary key is an `INTEGER` surrogate unless the description gives a natural unique code.
> 2. A team must have at least one member and is supervised by exactly one teacher; therefore `team.teacherID` is a `NOT NULL` foreign key.
> 3. Deleting a team deletes its allocations (`ON DELETE CASCADE`), but a teacher who still supervises a team cannot be deleted (`ON DELETE RESTRICT`).
> 4. All text attributes are stored as `VARCHAR`/`TEXT`; gender is a one-character code.

**格式 4 · DROP 的写法与顺序**

```sql
DROP TABLE IF EXISTS Enrolment;   -- 先删子表（引用方）
DROP TABLE IF EXISTS Module;      -- 再删父表
DROP TABLE IF EXISTS Student;
```

### 自测

**自测 1（CREATE + 约束，4 分）**：Write the SQL to create the `Module` table (unique 8-character code, title, credits defaulting to 10) and the `Enrolment` table linking `Student` and `Module`, with a composite primary key and cascading updates and deletes on both foreign keys.

> **解答**：
>
> ```sql
> CREATE TABLE Module (
>     mCode    CHAR(8) PRIMARY KEY,
>     mTitle   VARCHAR(100) NOT NULL,
>     mCredits INTEGER NOT NULL DEFAULT 10
> );
> CREATE TABLE Enrolment (
>     sID   INTEGER NOT NULL,
>     mCode CHAR(8) NOT NULL,
>     PRIMARY KEY (sID, mCode),
>     FOREIGN KEY (sID) REFERENCES Student(sID)
>         ON UPDATE CASCADE ON DELETE CASCADE,
>     FOREIGN KEY (mCode) REFERENCES Module(mCode)
>         ON UPDATE CASCADE ON DELETE CASCADE
> );
> ```
>
> 分点：① `CHAR(8)` + `PRIMARY KEY`；② `DEFAULT 10`；③ 复合主键；④ 两个 FK 各自的 `REFERENCES` 与 `ON UPDATE/ON DELETE CASCADE`。

**自测 2（SQLite 外键坑，2 分）**：You created `Enrolment` with `FOREIGN KEY (sID) REFERENCES Student(sID)` in SQLite, but inserting an `sID` that does not exist in `Student` succeeds. Explain why and how to fix it.

> **解答**：SQLite **默认不强制外键约束**（L7 p27），FK 声明只是元数据；必须在连接/脚本开头执行 **`PRAGMA foreign_keys = ON;`** 才真正生效。修复后，插入不存在的 `sID` 会报 "FOREIGN KEY constraint failed"。（顺带：SQLite 还允许非 INTEGER 的 PK 列出现 NULL，除非显式 `NOT NULL` 或 `WITHOUT ROWID`/`STRICT`——p15，考试按标准写 PK 不含 NULL。）

**自测 3（Pilot 练习，4 分）**：Given "A pilot can be qualified to fly multiple aircraft, and an aircraft can be flown by many pilots. All pilots must have a name and age. All pilots begin with 1 year of experience. All aircraft must have all attributes." Write the DDL with PK/FK.

> **解答**：
>
> ```sql
> CREATE TABLE Pilot (
>     pilotID  INTEGER PRIMARY KEY,
>     pName    VARCHAR(50) NOT NULL,
>     age      INTEGER     NOT NULL,
>     experience INTEGER   NOT NULL DEFAULT 1
> );
> CREATE TABLE Aircraft (
>     aircraftID INTEGER PRIMARY KEY,
>     aName      VARCHAR(50) NOT NULL,
>     model      VARCHAR(50) NOT NULL
> );
> CREATE TABLE Qualification (        -- M:M 拆成两个 1:M 的连接表
>     pilotID    INTEGER NOT NULL,
>     aircraftID INTEGER NOT NULL,
>     PRIMARY KEY (pilotID, aircraftID),
>     FOREIGN KEY (pilotID)    REFERENCES Pilot(pilotID)
>         ON UPDATE CASCADE ON DELETE CASCADE,
>     FOREIGN KEY (aircraftID) REFERENCES Aircraft(aircraftID)
>         ON UPDATE CASCADE ON DELETE RESTRICT
> );
> ```
>
> 要点：Pilot–Aircraft 是 **M:M** ⇒ 必须有连接表 `Qualification` 与复合主键；`experience` 用 `DEFAULT 1` 表达"begin with 1 year"；"all aircraft must have all attributes" ⇒ 每列 `NOT NULL`。

---

# L8 SQL 2: INSERT and SELECT · 插入与查询

> 对应讲义 `LSDBI_008`（20 页）｜卷面锚点：**Q2(b) SQL 输出题（2 分）**、Q2(c)/Q3(c) 编写题的地基｜定义见 [[definition#L8 SQL 2 Insert and Select|L8 定义]]

**本讲建库脚本与数据（后面所有例子都用它）**

```sql
CREATE TABLE Student (
    sID INTEGER PRIMARY KEY,
    sName VARCHAR(50) NOT NULL,
    sAddress VARCHAR(255),
    sYear INTEGER DEFAULT 1
);
INSERT INTO Student (sID, sName, sAddress, sYear) VALUES (1,'John S','1 Sun St',1);
INSERT INTO Student (sName, sAddress, sYear) VALUES ('Joe B','2 Bay St',2),('Jane D','3 Elm Rd',3);
INSERT INTO Student (sName, sAddress) VALUES ('Jack T','4 Bus Rd');
INSERT INTO Student VALUES (NULL,'Jess Y','5 Oak St',3);
```

| sID | sName | sAddress | sYear |
| --- | --- | --- | --- |
| 1 | John S | 1 Sun St | 1 |
| 2 | Joe B | 2 Bay St | 2 |
| 3 | Jane D | 3 Elm Rd | 3 |
| 4 | Jack T | 4 Bus Rd | 1 |
| 5 | Jess Y | 5 Oak St | 3 |

## 知识点

**1. INSERT 语法**（L8 p3）：`INSERT INTO table_name (column1, ...) VALUES (value1, ...);` 四条规则：

- `INSERT` 是 **DML** 命令，把数据作为**新行**加入表；
- 列名可省略，**省略时 VALUES 必须覆盖所有列**；
- **值的个数必须与列个数一致**；
- 多行插入用**逗号分隔**多组 `(value1, ...)`。

**2. 单行插入**（L8 p5）：`INSERT INTO Student (sID, sName, sAddress, sYear) VALUES (1, 'John S', '1 Sun St', 1);` ⇒ 表里出现一行。

**3. 多行插入与主键自动生成**（L8 p6）：

```sql
INSERT INTO Student (sName, sAddress, sYear)
VALUES ('Joe B', '2 Bay St', 2),
       ('Jane D', '3 Elm Rd', 3);
```

- p6 的关键提醒：**没给 `sID` 时，主键由 DBMS 自动生成，保证唯一，但不保证连续**（"guaranteed to be unique, but not necessarily sequential"）。
- 本例插完 sID = 2、3（接着已有的 1）。

**4. DEFAULT 生效**（L8 p7）：

```sql
INSERT INTO Student (sName, sAddress) VALUES ('Jack T', '4 Bus Rd');
```

- 没给 `sYear` ⇒ 用建表时的 `DEFAULT 1`，新行 `sYear = 1`；没给 `sID` ⇒ 自增成 4。

**5. INSERT 的两个常见错误**（L8 p8）：

| 写法 | 结果 | 原因 |
| --- | --- | --- |
| `INSERT INTO Student VALUES ('Jess Y', '5 Oak St', 3);` | **报错** | 省略列名 ⇒ 必须给**全部 4 列**；这里只给 3 个值 |
| `INSERT INTO Student VALUES (NULL, 'Jess Y', '5 Oak St', 3);` | **成功** | `NULL` 让 DBMS 为该 PK 生成唯一值（SQLite 里 `INTEGER PRIMARY KEY` 即 rowid） |

**6. SELECT 简化语法**（L8 p9，p19 的完整版见「格式 1」）：

```sql
SELECT column1, ...
FROM table_name
WHERE condition;
```

`WHERE` 的条件必须对某行成立，该行才会被选出来（"a condition that must be true for a row to be selected"）。

**7. 查询示例（L8 p10–p17，全部实测）**

| 作用 | SQL | 真实输出（SQLite 3.53.1） |
| --- | --- | --- |
| 全部列 | `SELECT * FROM Student;` | `[(1,'John S','1 Sun St',1),(2,'Joe B','2 Bay St',2),(3,'Jane D','3 Elm Rd',3),(4,'Jack T','4 Bus Rd',1),(5,'Jess Y','5 Oak St',3)]` |
| 选列 | `SELECT sName, sAddress FROM Student;` | `[('John S','1 Sun St'),('Joe B','2 Bay St'),('Jane D','3 Elm Rd'),('Jack T','4 Bus Rd'),('Jess Y','5 Oak St')]` |
| WHERE | `SELECT sName FROM Student WHERE sYear = 2;` | `[('Joe B',)]` |
| AND | `SELECT sID FROM Student WHERE sYear = 2 AND sName = 'John S';` | `[]`（0 行） |
| OR | `SELECT sID FROM Student WHERE sYear = 2 OR sName = 'John S';` | `[(1,),(2,)]`（2 行） |
| DISTINCT | `SELECT DISTINCT sYear FROM Student;` | `[(1,),(2,),(3,)]` |
| ORDER BY 单列 | `SELECT * FROM Student ORDER BY sYear;` | `[(1,'John S',...,1),(4,'Jack T',...,1),(2,'Joe B',...,2),(3,'Jane D',...,3),(5,'Jess Y',...,3)]` |
| ORDER BY 多列 | `SELECT * FROM Student ORDER BY sYear DESC, sAddress ASC;` | sID 顺序 `3,5,2,1,4` |

- **常见条件运算符**（p13）：`>`、`=`、`<>`（不等于）、`>=`、`<=`，用 `AND` / `OR` 组合；字符串值用**单引号**（`sName = 'John S'`）。
- **DISTINCT**（p15）：去掉结果中的重复行；作用于**整个 SELECT 列表**（选多列时按整行去重）。
- **ORDER BY**（p16–p17）：默认 **ASC**（升序），`DESC` 降序；多列排序时"先按第一列，第一列相同再按第二列"；**同一排序值的行之间不保证顺序**（"no guarantee on the order of rows with the same value… they may be returned in an arbitrary order"）。
- `*` 表示"所有列"（p11）。

**8. 三条参考语法**（L8 p18–p20）：INSERT 语法（p18）、SELECT 语法（p19，已含 `[DISTINCT]`、`[GROUP BY]`、`[HAVING]` 占位，本讲讲 SELECT/WHERE/ORDER BY，GROUP BY/HAVING 留到 L9）、ORDER BY 语法（p20：`ORDER BY column1 [ASC|DESC], ...`）。

## 套路

**套路 1 Q2(b)「SQL 输出」题（2 分，2022/2023-24 都是这个位置）**

1. **先看 FROM**：确定参与的表与行集（单表就是整张表）。
2. **再套 WHERE**：一行一行往下判，把满足条件的行画成中间表（**边界值要小心**：`> 70` 不含 70；`<>` 是"不等于"）。
3. **然后 SELECT**：只留题目要的列；有 `DISTINCT` 就去重（按整行）。
4. **最后看 ORDER BY**：升序/降序、多列的先后；**并列值不保证顺序，答题可以按原表顺序写**。
5. 输出写成**带列名的小表**（列名 + 每行），不要只写一串值。
6. **扣分点**：① 漏 `DISTINCT`；② 边界值判错（`> 100` 把 100 算进去）；③ 字符串引号/大小写写错；④ 多列 ORDER BY 只按第一列；⑤ 只写结果不写列名（部分阅卷要求列名）；⑥ 把输出写成"SQL"（题目要的是**输出**）。

**套路 2 SQL 编写题（4 分：Q2(c)/Q3(c) 的雏形，本讲只到单表）**

把英文需求翻成 SQL 的固定五问：

| 问 | 对应子句 | 例 |
| --- | --- | --- |
| 要哪些列？ | `SELECT ...` | "name and address" → `sName, sAddress` |
| 从哪张表？ | `FROM ...` | `Student` |
| 只要哪些行？ | `WHERE ...` | "in year 2" → `sYear = 2` |
| 要不要去重？ | `DISTINCT` | "distinct years" |
| 怎么排序/限量？ | `ORDER BY ... [LIMIT n]` | "sorted by year, newest first" → `ORDER BY sYear DESC` |

**扣分点**：漏写 `WHERE` 的引号；`<>` 写成 `!=`（SQLite 能跑，标准 SQL 用 `<>`）；把 `AND` 写成 `&`；排序方向写反；多写/少写列。

**套路 3 INSERT 报错题（1–2 分，p8 口径）**

1. 先数**表有多少列**、`VALUES` 给了几个值：**不写列名 ⇒ 值数必须等于列数**。
2. 若报 NOT NULL 违反，说明该列必须给值；若报 UNIQUE/PK 冲突，说明主键重复。
3. 想"让 DBMS 自动生成主键"就写 `NULL`（SQLite 的 `INTEGER PRIMARY KEY` 会替换成唯一值），或干脆**不写该列**并显式列出其余列。
4. **扣分点**：把 `DEFAULT` 说成"自动填 0"（是建表时定义的值）；把"自动生成主键"说成"顺序连续"（p6 明确 **not necessarily sequential**）。

**套路 4 排序 / 去重的陷阱（输出题最容易丢分的地方）**

- `DISTINCT` 是**整行去重**：`SELECT DISTINCT sName, sYear` 与 `SELECT DISTINCT sName` 结果不同。
- `ORDER BY` 可以按**别名**或列序号写，但课件只用列名——**照课件用列名最安全**。
- 同一排序值并列时**别自作主张排序**：题目若要求严格顺序，会另行指定第二排序键。

## 格式

**格式 1 · 本讲语法速查卡**

```sql
-- 插入
INSERT INTO 表名 (列1, 列2, ...) VALUES
    (值1, 值2, ...),
    (值1, 值2, ...);                     -- 多行：逗号分隔

-- 查询（简化）
SELECT [DISTINCT] 列1, 列2, ...
FROM 表名
[WHERE 条件]                              -- 条件：列 运算符 值，用 AND/OR 组合
[ORDER BY 列1 [ASC|DESC], 列2 [ASC|DESC]]; -- 默认 ASC；多列按先后

-- 条件运算符：=  <>  >  <  >=  <=
-- 字符串用单引号：sName = 'John S'
```

**格式 2 · 查询执行顺序（写的时候是从 SELECT 开始，跑的时候不是）**

| 书写顺序（你打字） | 逻辑执行顺序（DBMS 实际处理） |
| --- | --- |
| 1. `SELECT` | 5️⃣ 选择要输出的列（并计算表达式/别名） |
| 2. `FROM` | 1️⃣ 确定表/连接后的行集 |
| 3. `WHERE` | 2️⃣ 逐行过滤 |
| 4. `GROUP BY`（L9） | 3️⃣ 分组 |
| 5. `HAVING`（L9） | 4️⃣ 过滤分组 |
| 6. `ORDER BY` | 6️⃣ 排序 |
| 7. `LIMIT` | 7️⃣ 截断行数 |

- 这张表的直接推论：**`WHERE` 里不能用 `SELECT` 里刚起的列别名**（L9 p7 会明确讲：WHERE 执行时该列值"might not yet be determined"）；而 `ORDER BY` 在 SELECT 之后，所以可以用别名。
- 考试若问"SQL 是不是按写的顺序执行"→ 不是，SQL 是 **declarative**（L7 p4），"statements may not be executed in the order written"。

**格式 3 · Q2(b) 输出题的卷面写法**

> ```text
> sName
> -----
> Joe B
> ```
>
> 或更保险的表格形式：
>
> | sName |
> | --- |
> | Joe B |
>
> （题目问 output 时，**列名 + 行值**都给；有 `DISTINCT` 时只写去重后的行。）

**格式 4 · 编写题的排版规范**

```sql
SELECT sName, sAddress
FROM   Student
WHERE  sYear = 2
ORDER BY sName;
```

- 每个子句**另起一行**、大写关键字、列名小写与原表一致；末尾分号。阅卷人扫一行就能对上需求词。

### 自测

**自测 1（编写 + 输出，3 分）**：Using the `Student` table above, write and evaluate: (a) the names of students in year 2 or year 3, sorted by name; (b) the distinct years stored.

> **解答**：
>
> ```sql
> -- (a)
> SELECT sName FROM Student WHERE sYear = 2 OR sYear = 3 ORDER BY sName;
> -- 实测：[('Jane D',), ('Jess Y',), ('Joe B',)]
> -- (b)
> SELECT DISTINCT sYear FROM Student;
> -- 实测：[(1,), (2,), (3,)]
> ```
>
> (a) 的排序按 `sName` 字母序：Jane D < Jess Y < Joe B（注意 `Jess` 与 `Joe` 的第三字符 e<o）。(b) `DISTINCT` 作用于单列 `sYear`，重复的 1/3 各只留一次。

**自测 2（INSERT 报错，2 分）**：Explain why `INSERT INTO Student VALUES ('Jess Y', '5 Oak St', 3);` fails but `INSERT INTO Student VALUES (NULL, 'Jess Y', '5 Oak St', 3);` succeeds.

> **解答**：第一条**没写列名**，因此 `VALUES` 必须覆盖全部 4 列（sID, sName, sAddress, sYear），这里只给了 3 个值 ⇒ "table Student has 4 columns but 3 values were supplied"（L8 p8）。第二条在 `sID` 位置写 `NULL`，DBMS 会为该主键**自动生成唯一值**（SQLite 的 `INTEGER PRIMARY KEY` 用 rowid），所以成功；这也说明"自动生成的主键**不一定连续**"（p6）。

**自测 3（执行顺序，2 分）**：Why can't a column alias defined in `SELECT` be used in the `WHERE` clause? Which clause *can* use it?

> **解答**：因为逻辑执行顺序是 `FROM → WHERE → SELECT → ORDER BY`：`WHERE` 在 `SELECT` 之前执行，此时别名所指的值**尚未确定**（L9 p7 原话 "the column value might not yet be determined when the WHERE clause is executed"），所以 `WHERE` 里不能用 SELECT 起的列别名。`ORDER BY` 在 `SELECT` 之后执行，因此**可以用**列别名。

---

# L9 SQL 3: Alias, Subqueries, Aggregate Functions, Grouping · 别名、子查询、聚合与分组

> 对应讲义 `LSDBI_009`（35 页）｜卷面锚点：**Q2(b) SQL 输出 2 分、Q2(c) 编写 4 分、Q3(c) 4 分**（三卷的 SQL 编写几乎都在本讲 + L10）｜定义见 [[definition#L9 SQL 3 Alias Subqueries Aggregate Functions Grouping|L9 定义]]

**本讲建库脚本与数据（L9 p3–p4；注意 L10 的数据略有不同）**

```sql
CREATE TABLE Student(
    sID INTEGER PRIMARY KEY,
    firstName VARCHAR(20) NOT NULL,
    lastName  VARCHAR(20) NOT NULL
);
CREATE TABLE Module(
    mCode CHAR(8) PRIMARY KEY,
    title VARCHAR(30) NOT NULL,
    credits INTEGER NOT NULL
);
CREATE TABLE Grade(
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    grade INTEGER NOT NULL,
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID)   REFERENCES Student(sID),
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
);
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),
                           (3,'Mary','Jones'),(4,'David','Smith');
INSERT INTO Module  VALUES ('COMP1036','Fundamentals',20),
                           ('COMP1048','Databases',10),
                           ('COMP1038','Programming',20);
INSERT INTO Grade   VALUES (1,'COMP1036',35),(1,'COMP1048',50),
                           (2,'COMP1048',65),(2,'COMP1038',70),
                           (3,'COMP1036',35),(3,'COMP1038',65);
```

| Student | | | | Grade | | | Module | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sID | firstName | lastName | | sID | mCode | grade | | mCode | title | credits |
| 1 | John | Smith | | 1 | COMP1036 | 35 | | COMP1036 | Fundamentals | 20 |
| 2 | Jane | Doe | | 1 | COMP1048 | 50 | | COMP1048 | Databases | 10 |
| 3 | Mary | Jones | | 2 | COMP1048 | 65 | | COMP1038 | Programming | 20 |
| 4 | David | Smith | | 2 | COMP1038 | 70 | | | | |
| | | | | 3 | COMP1036 | 35 | | | | |
| | | | | 3 | COMP1038 | 65 | | | | |

## 知识点

**1. Alias 别名**（L9 p5–p7）：alias 是表或列的**临时名字**，作用三条：make queries more readable、shorten column names、**resolve ambiguous names**（多表连接时）。

- 语法：`SELECT column_name AS alias_name FROM table_name;`（`AS` 可省，但**卷面写 `AS`**）。
- **列别名**（p6）：`SELECT sID AS 'ID', firstName AS 'First', lastName AS 'Last' FROM Student;` ⇒ 表头变成 ID/First/Last。
- **表别名**（p7）：`SELECT s.sID AS 'ID', s.lastName AS 'Last' FROM Student AS s WHERE s.sID < 3;`
- **p7 的坑（必记）**："**You cannot create a column alias in a WHERE clause**, because the column value **might not yet be determined** when the WHERE clause is executed." ⇒ 列别名只能用在 `ORDER BY`（以及本讲的 `GROUP BY/HAVING` 部分场合），不能用在 `WHERE`。

**2. Subquery 子查询**（L9 p8–p17）：一个 `SELECT` 嵌套在另一个 `SELECT` 里，**内层叫 subquery，外层叫 main/outer query**，用**括号**括起来。用途：用一个查询的结果去过滤/计算另一个查询。

- 形式（p8）：`SELECT * FROM table WHERE column [IN|EXISTS|=] (SELECT column FROM table);`
- **处理顺序（p10）**：**子查询先于外层查询执行**；多层嵌套时**由最内层向外**执行，子查询结果作为中间结果集交给外层。
- **集合操作符**（p11）：`IN`（值在集合中）、`NOT IN`（不在）、`EXISTS`（子查询返回至少一行）、`NOT EXISTS`（一行都没有）。
- 例子（p9）：`SELECT firstName, lastName FROM Student WHERE sID IN (SELECT sID FROM Grade WHERE grade >= 70);` ⇒ `Jane Doe`（只有她 ≥ 70）。
- `EXISTS` 例子（p14）：外层用表别名 `s`，`WHERE EXISTS (SELECT sID FROM Grade WHERE sID = s.sID)` ⇒ 返回"有成绩记录"的学生；`NOT EXISTS`（p15）反之。
- **IN vs EXISTS（p16）**：`IN` 适合**静态/小集合**（常量列表）；`EXISTS` 适合**动态/大集合**，因为它**找到第一个匹配就停止**（"stops evaluating once a match is found"），大数据集通常更快。
- **嵌套子查询**（p17）：`WHERE sID IN (SELECT sID FROM Grade WHERE mCode IN (SELECT mCode FROM Module WHERE title IN (...)))`——逐层收窄。

**3. NULL 的处理**（L9 p18–p19）：

- NULL 是 "unknown or missing"；**NULL 不等于任何值，包括另一个 NULL**；`= NULL` / `!= NULL` 都返回 **UNKNOWN**（等于不成立），所以必须用 **`IS NULL` / `IS NOT NULL`**。
- 反例（p18）：`SELECT * FROM table WHERE column = NULL;` —— Incorrect！实测返回 `[]`（永远匹配不到）。
- **IFNULL 函数**（p19）：`SELECT IFNULL(column, 'Default Value') FROM table;`——NULL 时替换成默认值（其它 DBMS 里叫 **COALESCE**），例：`SELECT IFNULL(grade, 'No Grade') FROM Grade;`。

**4. 算术运算与字符串函数**（L9 p20–p27）：

| 类别 | 运算符/函数 | 例 |
| --- | --- | --- |
| 算术 | `+ - * / %`，幂用 `POWER(x, y)` | `SELECT POWER(2,3);` ⇒ `8.0` |
| 字符串 | `||` 连接、`LENGTH`、`LOWER`、`UPPER` | `'Hello' || ' ' || 'World'` ⇒ `'Hello World'`；`LENGTH('Hello')` ⇒ 5 |

- **别名带空格要加引号**（p21）：`AS 'G - 5'`（单引号最推荐，也可 `[G + 5]` 或反引号）。
- 例子（p21）：`SELECT grade AS 'Original', grade-5 AS 'G-5', grade+5 AS [G + 5] FROM Grade LIMIT 5;` ⇒ 实测 `[(35,30,40),(50,45,55),(65,60,70),(70,65,75),(35,30,40)]`。
- **拼接名字**（p27）：`SELECT firstName || ' ' || UPPER(lastName) AS 'Student Name', LENGTH(firstName)+LENGTH(lastName)+1 AS 'Length' FROM Student;` ⇒ `[('John SMITH',10),('Jane DOE',8),('Mary JONES',10),('David SMITH',11)]`（+1 是中间空格）。

**5. 聚合函数（L9 p22–p25，输出题与编写题的核心）**

| 函数 | 作用 | 关键细节 |
| --- | --- | --- |
| `COUNT(*)` | 行数 | 含重复、含 NULL |
| `COUNT(column)` | 非 NULL 值个数 | **不算 NULL** |
| `COUNT(DISTINCT column)` | 唯一非 NULL 值个数 | 去重后再数 |
| `SUM` / `AVG` | 求和 / 平均 | 忽略 NULL |
| `MIN` / `MAX` | 最小 / 最大 | 忽略 NULL |
| `ROUND(x, n)` | 四舍五入到 n 位 | 常与 AVG 连用 |

- 一次算多个（p23）：`SELECT SUM(grade) AS 'Sum', AVG(grade) AS 'Average', ROUND(AVG(grade),2) AS 'Rounded Avg', MIN(grade) AS 'Low', MAX(grade) AS 'High' FROM Grade;` ⇒ 实测 `[(320, 53.333333333333336, 53.33, 35, 70)]`（课件表格写 53.33333，浮点尾数不同属正常）。
- 组合统计（p25）：`MAX(grade)-MIN(grade) AS 'Range of Marks'` ⇒ 35；`AVG(grade)-MIN(grade)` ⇒ 18.3333…；`ROUND(AVG(grade),0)` ⇒ 53。
- COUNT 例（p24）：`SELECT COUNT(*) AS 'Number of Students' FROM Student;` ⇒ `[(4,)]`；`SELECT COUNT(DISTINCT mCode) AS 'Unique Modules with Grades' FROM Grade WHERE grade < 40;` ⇒ `[(1,)]`。

**6. GROUP BY 分组**（L9 p28–p29）：

- 作用："perform calculations on **subsets** of data"——按一个或多个列分组，对每组分别算聚合。
- **硬规则（p28 原话）**："**Any column in the SELECT list that is not an aggregate function must be included in the GROUP BY clause.**"
- 例（p29）：`SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade' FROM Grade GROUP BY mCode;` ⇒ 实测 `[('COMP1036',35.0),('COMP1038',67.5),('COMP1048',57.5)]`（注意输出按 mCode 排序是巧合，SQL 不保证顺序）。

**7. HAVING 过滤分组**（L9 p30–p31）：

- **WHERE 过滤行（before grouping/aggregation），HAVING 过滤组（after aggregation）**——这句是必背考点。
- 例：`... GROUP BY mCode HAVING AVG(grade) >= 60;` ⇒ 实测只剩 `[('COMP1038',67.5)]`。

**8. UNION 合并结果**（L9 p32–p33）：把多个 `SELECT` 的**行**拼成一个结果集（"adding rows"），而不是过滤。

- 例（p32）：`SELECT MAX(grade) AS Grade FROM Grade UNION SELECT MIN(grade) AS Grade FROM Grade;` ⇒ 实测 `[(35,),(70,)]`。
- 报告例（p33）：按模块平均 + 一行 `'Overall'` 总平均 ⇒ `[('COMP1036',35.0),('COMP1038',67.5),('COMP1048',57.5),('Overall',53.33)]`。

## 套路

**套路 1 Q2(b)「SQL 输出」题（2 分，2022/2023-24 卷同型：`NATURAL JOIN` + `NOT IN` 子查询）**

1. **由内向外**：先算子查询（`SELECT ... WHERE ...`），把结果集写成集合（如 `{1, 3}`）。
2. **处理 `NOT IN` / `IN`**：外层逐行判断是否在集合里；**若子查询结果含 NULL，`NOT IN` 会一行都不返回**（NULL 比较得 UNKNOWN）——见套路 3。
3. **套 JOIN**：`NATURAL JOIN` 按同名属性等值连接（L10 详讲），把中间表逐行列出。
4. **再 WHERE 过滤、SELECT 投影、最后 ORDER BY**（若有）。
5. 输出写成**带列名的小表**，行按题目要求的顺序。
6. **扣分点**：① `NOT IN` 集合算错（漏一行就全错）；② `NATURAL JOIN` 误以为连"所有列"（只连同名属性）；③ 忘了 `DISTINCT`（题目若写就是考点）；④ 排序方向；⑤ 把 NULL 行丢掉或算进集合。

**套路 2 SQL 编写题（4 分：Q2(c)/Q3(c)）——需求词 → 子句映射表**

| 题目里的英文 | 写法 |
| --- | --- |
| "for each X" / "per X" / "each customer's" | `GROUP BY X` |
| "total" / "sum of" | `SUM(...)` |
| "average" / "mean" | `AVG(...)`（要小数位就 `ROUND(...,2)`） |
| "range" / "highest minus lowest" | `MAX(...) - MIN(...)` |
| "highest / most / top" | `MAX(...)`，或 `ORDER BY ... DESC LIMIT 1`，或**相关子查询**取 top-1 |
| "at least one" / "who have ..." | `JOIN` 或 `EXISTS` |
| "do not have any" / "exclude" | `NOT IN` 或 `NOT EXISTS` |
| "exactly N / only one row per X" | `GROUP BY` + `HAVING`，或 `ORDER BY` + `LIMIT`（需要去重时配合 `DISTINCT`） |
| "sorted by" | `ORDER BY ... [ASC|DESC]` |

**标准五步**：① 圈出要输出的列 → ② 圈出涉及的表（含 JOIN 路径）→ ③ 写 WHERE 过滤行 → ④ 判断要不要 GROUP BY/HAVING → ⑤ 加 ORDER BY / LIMIT。

**扣分点**：`GROUP BY` 漏列（SELECT 里非聚合列没进 GROUP BY）；`HAVING` 与 `WHERE` 写反；聚合套聚合（如 `MAX(AVG(x))` 需要子查询）；忘了 `ROUND` 导致格式与样例不符；"per customer"漏 `GROUP BY`。

**套路 3 子查询选择表（1–2 分概念题 & 编写题）**

| 场景 | 用哪个 | 理由 |
| --- | --- | --- |
| 子查询返回**一个值** | `=` | 例：`WHERE mCode = (SELECT mCode FROM Module WHERE title='Databases')` |
| 子查询返回**一列多值** | `IN` / `NOT IN` | 例：`sID IN (SELECT sID FROM Grade WHERE grade>=70)` |
| 只关心"**有没有**" | `EXISTS` / `NOT EXISTS` | 大集合更快（找到即停，p16）；外层要用**表别名**关联（p14） |
| 需要**否定**且可能含 NULL | 慎用 `NOT IN` | 子查询结果含 NULL 时 `NOT IN` 恒不成立；改 `NOT EXISTS` 更稳 |
| 多层 | 由内向外 | p10/p17：逐层求值收窄 |

**套路 4 NULL 陷阱题（1–2 分）**

1. `= NULL` 永远不成立（UNKNOWN），必须 `IS NULL` / `IS NOT NULL`（p18）。
2. `COUNT(*)` 数所有行，`COUNT(col)` 不数 NULL（p22）。
3. `NOT IN (子查询含 NULL)` 会整体失效——写 `NOT EXISTS` 或先用 `WHERE col IS NOT NULL` 过滤。
4. **扣分点**：把 `= NULL` 当合法写法；以为 `COUNT(col)` 与 `COUNT(*)` 等价。

## 格式

**格式 1 · 本讲语法速查卡（把这张卡抄下来，Q2/Q3 的 SQL 都从它出发）**

```sql
SELECT [DISTINCT] 列/表达式 [[AS] '别名'], ...
FROM 表 [AS 别名]
    [NATURAL JOIN 表2 | JOIN 表2 ON 条件 | LEFT JOIN 表2 ON 条件]
WHERE 行条件                                    -- 不能用 SELECT 的列别名
GROUP BY 列1, 列2                               -- SELECT 里非聚合列必须在这里
HAVING 组条件                                   -- 用聚合函数过滤组
ORDER BY 列1 [ASC|DESC], 列2 [ASC|DESC]
LIMIT n;

-- 子查询：WHERE 列 IN (SELECT ...) / EXISTS (SELECT ...)
-- 聚合：COUNT/SUM/AVG/MIN/MAX/ROUND；字符串：|| LENGTH LOWER UPPER；NULL：IS NULL / IFNULL
```

**格式 2 · 查询执行顺序（L9 补齐 GROUP BY/HAVING 之后）**

| 书写顺序 | 逻辑执行顺序 | 备注 |
| --- | --- | --- |
| `SELECT` | 5️⃣ | 计算表达式、起别名 |
| `FROM` / `JOIN` | 1️⃣ | 先连接出大表 |
| `WHERE` | 2️⃣ | 过滤行（**此处不能用 SELECT 别名**） |
| `GROUP BY` | 3️⃣ | 分组 |
| `HAVING` | 4️⃣ | 过滤组（可用聚合） |
| `DISTINCT` | 6️⃣ | 去重（在 SELECT 之后） |
| `ORDER BY` | 7️⃣ | 排序（**可用别名**） |
| `LIMIT` | 8️⃣ | 截断 |

由此可以解释两件事：① 子查询先算（p10）——它要先给外层提供集合；② `WHERE` 不能引用列别名——它在 SELECT 之前。

**格式 3 · 输出题的卷面写法（Q2(b) 模板）**

```text
lastName | mCode | grade
---------|-------|------
Doe      | COMP1048 | 65.0
```

- 一定写**列名**；数值若为浮点（AVG）照实写（`53.333333` 或 `53.33`，题目给样例就对齐样例）。
- 有序要求就把行按顺序排好；无要求时也按自然顺序写，别乱序。

**格式 4 · 常见题型的查询模板（背模板，考场改表名/列名）**

```sql
-- 每组平均 + 过滤组
SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade'
FROM Grade GROUP BY mCode HAVING AVG(grade) >= 60;

-- 每组求和 / 计数
SELECT sID, COUNT(*) AS 'Number of Grades', SUM(grade) AS 'Total'
FROM Grade GROUP BY sID;

-- Top-1（每个客户花得最多的品牌，配合 L10 的连接）
SELECT cName, bCode, SUM(pCost) AS total
FROM Customer NATURAL JOIN Purchase
GROUP BY cName, bCode
ORDER BY total DESC
LIMIT 1;                       -- 卷面 4 分题常要求"每客户一行"，见 L10 套路 3 的替代写法

-- 有 / 没有（EXISTS / NOT EXISTS）
SELECT firstName, lastName FROM Student s
WHERE EXISTS (SELECT 1 FROM Grade g WHERE g.sID = s.sID);

-- 并集报告（按模块平均 + Overall）
SELECT mCode AS 'Module Code', ROUND(AVG(grade),2) AS 'Average Grade'
FROM Grade GROUP BY mCode
UNION
SELECT 'Overall', ROUND(AVG(grade),2) FROM Grade;
```

### 自测

**自测 1（编写题，4 分）**：Write an SQL query that returns the module code and average grade for each module whose average grade is at least 60, rounded to two decimal places.

> **解答**：
>
> ```sql
> SELECT mCode AS 'Module Code', ROUND(AVG(grade), 2) AS 'Average Grade'
> FROM Grade
> GROUP BY mCode
> HAVING AVG(grade) >= 60;
> -- 实测：[('COMP1038', 67.5)]
> ```
>
> `GROUP BY mCode` 产生三组（35.0 / 67.5 / 57.5），`HAVING` 在**聚合之后**过滤，只留 67.5 的 COMP1038；若把条件写进 `WHERE`（`WHERE AVG(grade) >= 60`）会报错——聚合函数不能出现在 WHERE 里（p30）。

**自测 2（输出题，2 分）**：What is the output of
`SELECT title AS 'Module Title' FROM Module m WHERE NOT EXISTS (SELECT mCode FROM Grade WHERE grade >= 70 AND mCode = m.mCode);`

> **解答**：模块 `COMP1036`（Fundamentals）与 `COMP1048`（Databases）没有被任何 ≥70 的成绩选中——Grade 中 ≥70 的只有 `COMP1038`（70）⇒ 输出 `[('Fundamentals',), ('Databases',)]`。注意 `NOT EXISTS` 是**相关子查询**：`m.mCode` 引用外层别名 `m`，逐行判断"该模块是否存在 ≥70 的成绩"。

**自测 3（NULL 与 COUNT，2 分）**：Explain why `WHERE column = NULL` returns nothing, and state the difference between `COUNT(*)` and `COUNT(column)`.

> **解答**：`NULL` 表示 unknown，**与任何值（包括 NULL）比较都得到 UNKNOWN**，`WHERE` 只保留条件为 TRUE 的行，所以 `= NULL` 永远选不出行（p18）；判断 NULL 必须用 `IS NULL` / `IS NOT NULL`。`COUNT(*)` 数**所有行**（含 NULL 与重复）；`COUNT(column)` 只数该列**非 NULL** 的行数（再加上 `DISTINCT` 则数唯一非 NULL 值，p22/p24）。

---

# L10 SQL 4: Join, Update, Delete, Transactions · 连接、更新、删除与事务

> 对应讲义 `LSDBI_010`（42 页）｜卷面锚点：**Q2(b) SQL 输出、Q2(c) 4 分编写、Q2(d) 事务 3 分（2023-24）、Q3(c) 4 分**｜定义见 [[definition#L10 SQL 4 Join Update Delete Transactions|L10 定义]]

**本讲建库脚本与数据（L10 p3–p4）**

```sql
PRAGMA foreign_keys = OFF;        -- 课件数据故意含"孤儿"行（sID=6、COMP1099），建库时临时关闭
CREATE TABLE Student(
    sID INTEGER PRIMARY KEY,
    firstName VARCHAR(20) NOT NULL,
    lastName  VARCHAR(20) NOT NULL
);
CREATE TABLE Module(
    mCode CHAR(8) PRIMARY KEY,
    title VARCHAR(30) NOT NULL,
    credits INTEGER NOT NULL
);
CREATE TABLE Grade(
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    grade INTEGER NOT NULL,
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID)   REFERENCES Student(sID),
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
);
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),
                           (3,'Mary','Jones'),(4,'Joe','Bloggs');
INSERT INTO Module  VALUES ('COMP1036','Fundamentals',20),
                           ('COMP1048','Databases',10),
                           ('COMP1038','Programming',20);
INSERT INTO Grade   VALUES (1,'COMP1036',35),(1,'COMP1048',50),
                           (2,'COMP1048',65),(2,'COMP1038',70),
                           (3,'COMP1036',35),(3,'COMP1038',65),
                           (6,'COMP1038',55),(6,'COMP1099',68);
```

> 注意：L10 的 Grade 里有 **sID = 6（Student 里没有）** 和 **COMP1099（Module 里没有）** 两行"孤儿"数据——课件故意这样放，是为了让 LEFT/FULL OUTER JOIN 演示出 NULL。真建库时若 `PRAGMA foreign_keys = ON;` 这两行会被拒绝。

## 知识点

**1. 为什么需要 JOIN**（L10 p5）：数据常被拆到多张表以**减少冗余、提高完整性**，于是需要一种"**按共同列（通常是 FK）把两张表的行拼起来**"的操作——这就是 JOIN。p5 原话：JOIN 是 SQL 广泛使用的主要原因之一。

**2. JOIN 的五种类型**（L10 p6）：**CROSS JOIN、INNER JOIN、LEFT JOIN / RIGHT JOIN、NATURAL JOIN、FULL OUTER JOIN**。p6 强调"each can produce very different results"——**输出题先认 JOIN 类型**。

**3. CROSS JOIN 笛卡尔积**（L10 p7–p8）：

- 返回两表的**笛卡尔积**：左表每行 × 右表每行；"output may include rows of unrelated or nonsensical data"。
- 语法：`SELECT * FROM table1 CROSS JOIN table2;` 等价于 `SELECT * FROM table1, table2;`
- ⚠️ p7 警示："**If your solution is using CROSS JOIN, it is likely that there is a simpler approach!**"——实际很少用，行数爆炸；要用 `WHERE` 限制。
- 例（p8）：`SELECT * FROM Student CROSS JOIN Module LIMIT 5;` ⇒ 4×3 = 12 行，前 5 行实测：
  `[(1,'John','Smith','COMP1036','Fundamentals',20), (1,'John','Smith','COMP1048','Databases',10), (1,'John','Smith','COMP1038','Programming',20), (2,'Jane','Doe','COMP1036','Fundamentals',20), (2,'Jane','Doe','COMP1048','Databases',10)]`

**4. 用 SELECT 从多表取数（**不推荐**）**（L10 p9–p12）：

- `SELECT * FROM Student, Module;` 等价于 CROSS JOIN；用逗号分隔表名。
- p9 明确 "**Do not use this approach!**"——可读性差，应改用 JOIN。
- 多表时必须**用表名限定有歧义的列**：`SELECT sID FROM Student, Grade;` 会报 "**ambiguous column name: sID**"；要写 `SELECT Student.sID FROM Student, Grade;`（p11）。
- p12 的完整写法：`SELECT Student.sID, Module.mCode, grade FROM Student, Grade, Module WHERE Student.sID = Grade.sID AND Module.mCode = Grade.mCode;` ⇒ 实测 6 行（等价于三表 INNER JOIN）。

**5. INNER JOIN 内连接**（L10 p13–p15）：**默认 JOIN**，只返回"连接条件满足"的行；条件写在 `ON` 子句。

- 语法：`SELECT * FROM table1 INNER JOIN table2 ON table1.col = table2.col;`（`INNER` 可省）。
- 例（p14）：`SELECT Student.lastName, Grade.grade FROM Student INNER JOIN Grade ON Student.sID = Grade.sID;` ⇒ 实测 `[('Smith',35),('Smith',50),('Doe',65),('Doe',70),('Jones',35),('Jones',65)]`。
- 三表（p15）：再加 `INNER JOIN Module ON Grade.mCode = Module.mCode` ⇒ 多出 `title` 列。

**6. LEFT JOIN / RIGHT JOIN 外连接**（L10 p16–p19）：

- 用途："return all rows from one table, **even if there is no match** in the other"（例：列出所有学生，即使没选课）。
- 语法：`SELECT * FROM leftTable LEFT JOIN rightTable ON condition;`
- 例（p17）：`Student LEFT JOIN Grade ON Student.sID = Grade.sID` ⇒ 实测 7 行，sID = 4（Joe Bloggs）的 grade 为 **NULL**。
- ⚠️ p16："**Avoid using RIGHT JOIN**"——可读性差，且**旧版 SQLite 不支持**；RIGHT JOIN 可**交换表顺序改写成 LEFT JOIN**（p19）。
- 多表 LEFT JOIN（p18）：`Student LEFT JOIN Grade ... LEFT JOIN Module ...` ⇒ 无成绩/无模块的学生整行 NULL。

**7. NATURAL JOIN 自然连接**（L10 p20–p22）：

- **不需要 `ON`**：自动按**两表中所有同名属性**做等值连接（例：都有 `sID` 就等价于 `ON Student.sID = Grade.sID`），并**去掉重复的同名列**。
- 多表连接顺序（p20）："**the joins occur in the order specified in the query**"——`FROM A JOIN B JOIN C` 先 A⋈B，再与 C 连。
- 例（p21）：`Student NATURAL JOIN Grade` ⇒ 实测 6 行；三表 `Student NATURAL JOIN Grade NATURAL JOIN Module`（p22）⇒ 同名 `sID`、`mCode` 依次连，得到 sID/lastName/mCode/grade。

**8. FULL OUTER JOIN 全外连接**（L10 p23–p24）：

- 返回**两表所有行**：没匹配的补 NULL（左表独有的行右列 NULL，右表独有的行左列 NULL）。
- 语法：`SELECT * FROM table1 FULL OUTER JOIN table2 ON condition;`
- p23 提示：**只有 SQLite 3.39.0 及以上支持**。
- 例（p24）：三表 FULL OUTER JOIN ⇒ 实测 9 行，含 `(4,'Bloggs',NULL,NULL)`、`(NULL,NULL,'COMP1038',55)`、`(NULL,NULL,NULL,68)`。

**9. UPDATE 更新**（L10 p25–p28）：

- 语法：`UPDATE table_name SET column1 = value1, column2 = value2, ... [WHERE condition];`
- **WHERE 可省——省了就更新全表所有行**（p25）；`SET` 可同时改多列。
- 可引用同行的其它列：`UPDATE table SET column1 = column1 + 1;`（p25）；例（p27）：`UPDATE Grade SET grade = grade + 10;` 全部 +10；例（p28）：`UPDATE Grade SET grade = sID + grade;` 用 sID 参与计算。
- 例（p26）：`UPDATE Student SET firstName='Johnathan', lastName='Creek' WHERE sID = 1;` ⇒ 只改 sID=1。

**10. DELETE 删除**（L10 p29–p30）：

- 语法：`DELETE FROM table_name [WHERE condition];`——**WHERE 省了 = 删全表**。
- 通常返回被删除的行数（"typically returns the number of rows that were deleted"）。
- 例：`DELETE FROM Grade WHERE sID = 3;` ⇒ 删掉 sID=3 的 2 行。

**11. 修改数据时的参照完整性**（L10 p31–p35）：

- ⚠️ "**By default, SQLite does not enforce referential integrity. To enable it, use: `PRAGMA foreign_keys = ON;`**"（p31）——与 L7 p27 同一个坑，本讲又强调一次。
- 删父表行的三种处理（p31）：删子行 → `ON DELETE CASCADE`；把子行 FK 置 NULL → `ON DELETE SET NULL`；**阻止删除 → `ON DELETE NO ACTION`（SQLite 的默认值）**。
- 演示链：p32 直接 `DELETE FROM Student WHERE sID=1` ⇒ **失败**（Grade 里有引用，NO ACTION）；p33 重建 Grade 并加 `ON DELETE CASCADE`；p34 再删成功；p35 警告——**CASCADE 把该学生的成绩也一起删了**（"Practice caution when using CASCADE"）。

**12. 事务 Transaction**（L10 p36–p40）：

- 定义（p36）："A transaction is a **sequence of SQL statements treated as a single unit**. **Either all of the statements are executed, or none of them are.**" 保证数据库在完成时处于 **consistent state**。
- **ACID 四性质**（p37，必背四行）：

| 字母 | 词 | 课件定义 |
| --- | --- | --- |
| **A** | **Atomic** | When a transaction is committed, **all** changes are saved to the database. |
| **C** | **Consistent** | Ensures the database is always in a **valid state**. |
| **I** | **Isolated** | A pending transaction **does not affect other transactions**. |
| **D** | **Durable** | Once committed, a transaction **remains so, even in the event of a system failure**. |

- **语法**（p38）：`BEGIN TRANSACTION; ... COMMIT;`，失败时 `ROLLBACK;` 撤销本次事务内所有改动。
- **SQLite 自动包装**（p38）：每条独立的 `INSERT/UPDATE/DELETE` 都被**隐式事务**包住，语句结束即提交；多条语句要"同生共死"就必须**显式** `BEGIN TRANSACTION`。
- 例（p39）：`BEGIN TRANSACTION; INSERT ...; COMMIT;` ⇒ 新行写入；例（p40）：`BEGIN TRANSACTION; INSERT ...; ROLLBACK;` ⇒ 新行**没有**写入。

## 套路

**套路 1 Q2(d)「事务」3 分题（2023-24 原题：What is a database transaction? What do transactions guarantee? When should they be used?）**

三问三答，一段一答：

1. **What is it**：A transaction is a **sequence of SQL statements treated as a single unit**; either **all** statements are executed or **none** of them are（p36）。
2. **What do they guarantee**：**ACID**——Atomic（提交时全部保存）、Consistent（数据库始终处于合法状态）、Isolated（未提交事务不影响其他事务）、Durable（一旦提交，即使系统故障也保留）（p37）。
3. **When to use**：当**多条语句必须一起成功或一起失败**时（例：转账要同时扣一方、加另一方；插入订单与明细；任何中途失败会留下不一致状态的批量修改），以及需要**并发隔离/崩溃恢复**保证时（p36/p38）。

**扣分点**：只写"事务是一组 SQL"不展开 all-or-nothing；ACID 只写四个字母不解释；把 Isolation 说成"隔离级别"细节（课件只讲"pending transaction does not affect other transactions"）；漏"when to use"这一问（3 分通常 1 分一问）。

**套路 2 输出题：认出 JOIN 类型，再逐行模拟（Q2(b) 2 分）**

1. **看 FROM 里有没有 JOIN、哪种 JOIN**：`CROSS`（全配）→ `INNER/NATURAL`（只留匹配）→ `LEFT`（保左表全部）→ `FULL OUTER`（两边全保）。
2. **NATURAL JOIN 只看同名属性**：`Student NATURAL JOIN Grade` 只按 `sID` 连；三表时依次按 `sID`、`mCode` 连（p22）。
3. **逐行列中间表**：把左表每行与右表匹配行配对；无匹配行在 LEFT/FULL 下补 NULL。
4. **再套 WHERE**（过滤行，不能引用列别名）→ **SELECT**（投影/别名）→ **ORDER BY**。
5. **扣分点**：① 把 INNER 当 LEFT（丢了不匹配行）；② NATURAL JOIN 误连非同名属性；③ 忘了 RIGHT JOIN 转 LEFT 的等价写法；④ 输出行序（并列值不保证顺序）；⑤ NULL 显示成空字符串/0（应写 NULL 或 NA）。

**套路 3 SQL 编写题（4 分：JOIN + 聚合 + 排序/限量，2023-24 Q2(c)「每客户花钱最多的品牌」型）**

1. **拆需求**：输出列（customer name、brand code、total spend）→ 表（Customer、Purchase）→ 连接路径（cID）→ 聚合（`SUM(pCost)` per customer per brand）→ 过滤（"at least one purchase" ⇒ INNER JOIN 自然排除没买过的人）→ 每组取 top-1。
2. **写法一（GROUP BY + 子查询取 max）**：

```sql
SELECT c.cName, p.bCode, SUM(p.pCost) AS 'Total Spend'
FROM Customer c JOIN Purchase p ON c.cID = p.cID
GROUP BY c.cID, c.cName, p.bCode
HAVING SUM(p.pCost) = (
    SELECT MAX(t.total) FROM (
        SELECT SUM(p2.pCost) AS total
        FROM Purchase p2 WHERE p2.cID = c.cID
        GROUP BY p2.bCode) AS t
);
```

3. **写法二（相关子查询逐客户取 top-1，可读性更好）**：先按 (cID, bCode) 算总额，再 `WHERE total = (SELECT MAX(...) ...)` 或 `ORDER BY total DESC LIMIT 1` 配合**每客户一行**的约束。
4. **扣分点**：漏 `GROUP BY` 的 cName/bCode；用 `HAVING` 但条件写成非聚合列；把"每人一行"写成"全局一行"（漏分组键）；没排除无购买客户（INNER JOIN 已排除，但要写清楚）。

**套路 4 UPDATE / DELETE 的安全套路（1–2 分修改题 + 易错点）**

1. **先 SELECT 后改**：`SELECT * FROM 表 WHERE 条件;` 确认要动的行数，再写 UPDATE/DELETE。
2. **WHERE 不能漏**：省了 WHERE ⇒ 全表更新/删除（p25/p29）。
3. **动父表前想 RI**：子表有引用时，默认 `NO ACTION` 会**拒绝**删除（p32）；要级联就建表时写 `ON DELETE CASCADE`，要断链就 `SET NULL`。
4. **SQLite 要开 `PRAGMA foreign_keys = ON;`**，否则约束不生效、CASCADE 不触发（p31）。
5. **多条修改包事务**：`BEGIN TRANSACTION; ... COMMIT;`，中途失败 `ROLLBACK`（p38–p40）。
6. **扣分点**：UPDATE 忘 WHERE；把 `SET a = 1, b = 2` 写成两次 UPDATE（结果一样但非必需）；删父行报错不解释 RI；CASCADE 演示后不提醒"会连带删子表"（p35）。

**套路 5 NATURAL JOIN 与 INNER JOIN 的取舍（概念题常见）**

- 表里同名属性**恰好就是连接键** ⇒ `NATURAL JOIN` 最简洁（2022/2023-24 的 Q2(b) 就考它）。
- 同名属性不止连接键、或需要显式控制 ⇒ 用 `INNER JOIN ... ON ...`；否则 NATURAL JOIN 会多连一列。
- 卷面若要求"写 SQL"且题目表结构里连接键同名，**优先 NATURAL JOIN**（与课件/答案一致）。

## 格式

**格式 1 · 本讲语法速查卡**

```sql
-- 连接
SELECT ... FROM A CROSS JOIN B;                       -- 笛卡尔积（慎用）
SELECT ... FROM A INNER JOIN B ON A.x = B.x;           -- 只留匹配（默认 JOIN）
SELECT ... FROM A LEFT JOIN B ON A.x = B.x;            -- 保左表全部，无匹配补 NULL
SELECT ... FROM A FULL OUTER JOIN B ON A.x = B.x;      -- 两边全保（SQLite ≥ 3.39）
SELECT ... FROM A NATURAL JOIN B;                      -- 自动按同名属性等值连接

-- 更新 / 删除
UPDATE 表 SET 列1 = 值1 [, 列2 = 值2 ...] [WHERE 条件];
DELETE FROM 表 [WHERE 条件];

-- 事务
BEGIN TRANSACTION;
-- 多条 INSERT/UPDATE/DELETE
COMMIT;            -- 或 ROLLBACK; 撤销
```

**格式 2 · 查询执行顺序（含 JOIN 的完整版）**

| 书写顺序 | 逻辑执行顺序 |
| --- | --- |
| `SELECT` | 6️⃣ 投影/计算别名 |
| `FROM` + `JOIN` | 1️⃣ 连接出中间大表（多表按书写顺序连，p20） |
| `WHERE` | 2️⃣ 过滤行 |
| `GROUP BY` | 3️⃣ 分组 |
| `HAVING` | 4️⃣ 过滤组 |
| `DISTINCT` | 7️⃣ 去重 |
| `ORDER BY` | 8️⃣ 排序 |
| `LIMIT` | 9️⃣ 截断 |

- JOIN 在 WHERE **之前**——所以 `NATURAL JOIN` 的连接键筛选先发生，WHERE 再过滤（这也解释了为什么 LEFT JOIN 后 WHERE 里写 `B.col = x` 会把 NULL 行筛掉，等价于 INNER JOIN）。
- 写 `SELECT` 时心里按 1→9 跑一遍，能避免大部分输出题错误。

**格式 3 · Q2(d) 事务的满分答法（英文，3 段）**

> **What a transaction is.** A transaction is a sequence of SQL statements treated as a single unit: either all of the statements are executed, or none of them are. It keeps the database in a consistent state: if one statement fails, the database reverts to its state before the transaction began.
> **What it guarantees — ACID.** **Atomic**: when committed, all changes are saved. **Consistent**: the database is always in a valid state. **Isolated**: a pending transaction does not affect other transactions. **Durable**: once committed, the changes remain even after a system failure.
> **When to use it.** Use a transaction whenever several statements must succeed or fail together and a partial update would leave the data inconsistent — e.g. transferring money between two accounts, or inserting an order together with its order lines. Use `BEGIN TRANSACTION … COMMIT` explicitly (SQLite otherwise wraps each single statement in an implicit transaction) and `ROLLBACK` on failure.

**格式 4 · 输出题的卷面写法（JOIN 输出）**

```text
sID | Last   | Grade
----|--------|------
1   | Smith  | 35
1   | Smith  | 50
2   | Doe    | 65
2   | Doe    | 70
3   | Jones  | 35
3   | Jones  | 65
4   | Bloggs | NULL
```

- 外连接补出来的空位写 **NULL**（课件表格里写 **NA**，两种都行，保持一致）；不要省略该行。

### 自测

**自测 1（事务，3 分，2024-25/2023-24 口径）**：What is a database transaction? What do transactions guarantee? When should they be used?

> **解答**：Transaction = a sequence of SQL statements treated as a single unit, either all executed or none（p36），保证完成时数据库处于一致状态。它保证 **ACID**：Atomic（提交时全部保存）、Consistent（始终合法状态）、Isolated（未提交事务不影响其他事务）、Durable（提交后即使系统故障也保留）（p37）。**何时用**：多条语句必须同生共死时（转账、订单+明细、批量修改），或需要并发隔离/崩溃恢复时；用 `BEGIN TRANSACTION … COMMIT`，失败 `ROLLBACK`（p38–p40）。

**自测 2（输出题，2 分）**：What is the output of
`SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade" FROM Student LEFT JOIN Grade ON Student.sID = Grade.sID;`
using the L10 data?

> **解答**：实测 7 行：`[(1,'Smith',35),(1,'Smith',50),(2,'Doe',70),(2,'Doe',65),(3,'Jones',35),(3,'Jones',65),(4,'Bloggs',None)]`。LEFT JOIN 保留**左表 Student 的全部 4 行**；sID=4（Bloggs）在 Grade 里没有记录，所以 Grade 补 **NULL**（p17 表 9）。注意行序不保证；INNER JOIN 只有 6 行。

**自测 3（RI 与修改，3 分）**：After creating `Grade` with `FOREIGN KEY (sID) REFERENCES Student(sID)` (no ON DELETE action), why does `DELETE FROM Student WHERE sID = 1;` fail, and how can it be made to succeed? What is the risk?

> **解答**：默认 `ON DELETE` 是 **NO ACTION**（SQLite 默认，p31/p32）：Grade 里还有引用 sID=1 的行，因此删除被外键约束阻止（实测 `FOREIGN KEY constraint failed`；前提是 `PRAGMA foreign_keys = ON;`）。两种改法：建表时给该 FK 写 `ON DELETE CASCADE`（删学生时一起删他的成绩，p33–p34）或 `ON DELETE SET NULL`（把成绩行的 sID 置 NULL，课件提到但未演示）。风险：**CASCADE 会连带删掉子表数据**（p35 "Practice caution when using CASCADE"），卷面要提醒。

---

## 附录 A · 课件缺口汇总

> 用途：做题/背题时"讲不清"的地方先在这里查——**哪些是课件真没讲（别硬背）、哪些是课件自相矛盾/笔误（别照抄错）、哪些是平台坑（写 SQL 前先避）**。页码一律为幻灯片页脚页码。

| # | 类型 | 位置 | 内容与处理建议 |
| --- | --- | --- | --- |
| 1 | **讲义缺失（Interfaces 1/4）** | `LSDBI_001` p8 承诺，无对应讲义 | **HTML**：Module Overview 说 "Using HTML and CSS for creating web pages"，但 `LSDBI_002–010` 里没有一页 HTML。三卷 Q1(c) 都要求"写整页 HTML"（2023-24 5 分、2022 4 分、2024-25 同型）⇒ 只能靠 [[exam]] 附录的 Q1 精讲补。 |
| 2 | **讲义缺失（Interfaces 2/4）** | `LSDBI_001` p8 承诺，无对应讲义 | **CSS**：只有 Module Overview 那一句；三卷 Q1 还都明说 "no need to include any CSS rules"——**CSS 从未教、也不考**，别花时间。 |
| 3 | **讲义缺失（Interfaces 3/4）** | 2022 Q1(b) 直接考，课件全无 | **JavaScript / DOM**：2022 卷 2 分问 "What is the Document Object Model (DOM)? How does a web browser use the DOM to render a web page?"——`LSDBI_001` 的 module content 都没提 DOM/JS，`LSDBI_002–010` 更无。按"通用口径"答，见 [[exam]] 附录。 |
| 4 | **讲义缺失（Interfaces 4/4）** | `LSDBI_001` p8 承诺，无对应讲义 | **Python + Flask**：Module Overview 说 "Using Python and Flask to connect web pages to databases"，三卷 Q1(d)（各 7 分）全是 Flask 表单处理题，但无讲义。答案要用 `request.form.get()` + 路由 + 条件返回，见 [[exam]] 附录（含可运行代码）。 |
| 5 | **承诺未兑现** | 仅 `LSDBI_001` p8 一句 | **Normalization 规范化**：Module Overview 写 "Database design principles, including **normalization**"，但 L2–L10 **没有任何** 1NF/2NF/3NF、函数依赖、无损分解的内容；三卷也未直接考。卷面若问，属"通用口径"，答前先声明"课件未展开"。 |
| 6 | **有标题无定义** | L3 p1（Content）/ p2（Learning Outcomes） | **Entity Integrity**：两页都把 "Entity and Referential Integrity" 列为内容，但正文只给了 Referential Integrity 的 `Definition` 框（L3 p22）；Entity Integrity 只在 L3 p20 隐含（"primary key cannot contain NULL"）。答题按 "PK 唯一且非空" 的口径写，并说明课件未单独定义。 |
| 7 | **平台坑（必背）** | L7 p27、L10 p31 | **SQLite 默认不强制外键**：不写 `PRAGMA foreign_keys = ON;` 时，`FOREIGN KEY` 只是元数据——非法插入不报错、`CASCADE`/`RESTRICT`/`SET NULL` 全都不生效。实测默认 `PRAGMA foreign_keys` = `0`，开启后删除有子行的父行会报 `FOREIGN KEY constraint failed`。 |
| 8 | **平台坑** | L7 p15 | **SQLite 允许 PRIMARY KEY 列出现 NULL**（除非 `INTEGER PRIMARY KEY`、`WITHOUT ROWID`、`STRICT` 表或显式 `NOT NULL`）。实测 `CREATE TABLE T(code CHAR(8) PRIMARY KEY); INSERT INTO T VALUES (NULL,'a');` 成功。**考试按标准 SQL 写"PK 不含 NULL"**，心里知道这个例外即可。 |
| 9 | **平台坑** | L7 p18–p19 | **SQLite 动态类型**：类型绑在**值**上而非列上，可以把字符串插进 `INTEGER` 列（按 affinity 转换或按 TEXT 存）；**没有专门的 DATE/DATETIME 类型**，日期用 TEXT（ISO-8601）/REAL（Julian day）/INTEGER（Unix time）表示；五种 affinity = TEXT、NUMERIC、INTEGER、REAL、BLOB。 |
| 10 | **平台坑** | L10 p16、p23 | **JOIN 的版本限制**：`RIGHT JOIN` 在旧版 SQLite（含本课实验室版本）不支持，课件建议一律改写成 `LEFT JOIN` + 交换表序；`FULL OUTER JOIN` 需要 **SQLite ≥ 3.39.0**。 |
| 11 | **定义缺失** | L2 p9、L7 p6 | **DCL**：L2 把它与 DDL/DML/DQL 并列，L7 p6 只给一句"管理安全与并发访问，grant/revoke 权限、处理事务"，**没有 GRANT/REVOKE 语法**。卷面最多考一句定义 + 举例 `GRANT`/`REVOKE`（标"通用口径"）。 |
| 12 | **定义缺失** | L2 p17 vs 2022 Q1(a) | **HTTP 状态码**：L2 只在 "HTTP messages consist of a header and a body" 里把 **status codes** 列为 header 元数据，从未列具体码；2022 Q1(a) 却问 "Which response status code(s) might the web server return?" ⇒ 讲义外，用通用口径（2xx 如 200、3xx 如 301、4xx 如 404、5xx 如 500）并注明课件未展开。 |
| 13 | **明确不讲** | L2 p14 | **OSI 七层模型**：课件原文 "We will **not** be covering the OSI model in this module. It will be covered in the SYS module." 只要求知道本模块工作在 **Application Layer**——卷面别展开七层。 |
| 14 | **错别字** | L3 p2（Learning Outcomes） | `Point out keys in a given **relaitonal** model.` → **relational**。 |
| 15 | **错别字** | L3 p22（Referential Integrity 定义框） | `each value of F must: **matche** a primary/candidate key values in R2` → **matches**（definition.md 已加 `[sic]` 标注；答题写 matches）。 |
| 16 | **错别字** | L3 p25 | 标题 `Referential **Integerity** might be violated...` → **Integrity**。 |
| 17 | **错别字** | L3–L6 封面页脚 | `**Univeristy** of Nottingham Ningbo China (UNNC)` → **University**。 |
| 18 | **错别字** | L3–L6 作者行 | `**Mattew** Pike & Yanwen Mao` → **Matthew**。 |
| 19 | **错别字** | L5 p4 | `We yet haven't **leanrt** how to design relations/tables...` → **learnt**。 |
| 20 | **错别字** | L8 p11 | `To **retreive** all students...` → **retrieve**。 |
| 21 | **错别字** | L4 p11/p14/p23 | 练习页标题 `**Excercise**: Selection / Projection / Natural Join` → **Exercise**。 |
| 22 | **数据不一致** | L9 p4 vs L10 p4 | 两讲 schema 相同但**数据不同**：Student 第 4 人 L9 是 `David Smith`、L10 是 `Joe Bloggs`；L10 的 Grade 多出 `sID=6` 与 `COMP1099` 两行"孤儿"（Student/Module 里都没有，开外键会被拒绝）。**同一 SQL 在两讲数据上结果不同**，引用时先确认用哪份数据。 |
| 23 | **表值前后不一致** | L10 p27–p30 | 课件连续截图里的数值对不上（p28 `grade = sID + grade` 的结果与 p30 DELETE 后的表值不同步）。引用输出时**以自己实跑为准**（本文件所有输出均为 SQLite 3.53.1 实测）。 |
| 24 | **图页/文字层不全** | L4 p5–6、p10、p13、p22；L5 p14、p19；L6 p26–27、p29、p32、p34、p36；L7 p26；L9 p4、p24；L10 p4、p8、p16、p32、p41 | ER/RA 图与表格页的文字抽取不完整，例子数据需渲染核对（本文件对关键页用 `pdftoppm` 渲染 + 图像核对，SQL 输出用 SQLite 实跑校验）。 |
| 25 | **课件无答案** | L5 p13；L6 p23；L4 p24 | 只有问题/图：L5 p13 "What are the attributes in this ER Diagram?"、L6 p23 "What else?"、L4 p24 "Can we define Natural Join based on Theta Join?"——答案需自行补（本文件 L4/L5/L6 已补）。 |
| 26 | **课件未讲（通用口径）** | L2–L10 均未展开 | **索引、视图、触发器、权限管理、并发锁、范式分解**：卷面若问（尤其 Q1 或 Q3(b) "modern DBMS"），按标准数据库常识简短作答，并标注"课件未展开"。 |

## 附录 B · 考前 30 分钟速览

> 只看不背：每条 = 一个"考场动作"。顺序按卷面走：Q2(a) RA → Q2(b) SQL 输出 → Q2(c) SQL 编写 → Q2(d) 简答 → Q3(a) ERD → Q3(b) DDL → Q3(c) 查询。

- **卷面结构**：50 分 = Q1 Web 15（讲义缺失，保住能写的）+ Q2 15 + Q3 20；Q2(a) **1+2+3**、Q3(a) **8**、Q3(b) **8**、Q3(c) **4**——**RA 6 分 + ERD 8 分 + DDL 8 分 = 22 分是主战场**。
- **L2**：ANSI/SPARC = external（users）→ conceptual（designers, DBMS 无关）→ internal（system designers, 物理存储）；目的 = abstraction + independence，"改一层不影响别层"。
- **L2**：DBMS 优势四连：centralised management、data independence/abstraction、concurrency、recovery，收尾 "consistency, integrity, security, access"。
- **L2 名词**：DDL 定义结构 / DML 增删改 / DQL 查 / DCL 权限；DNS = 分布式数据库，域名→IP；URL = protocol + domain + path + parameters；HTTP = request-response + stateless，GET 取、POST 交。
- **L2 坑**：OSI 不讲；status codes 未教（通用口径）；HTTP 是应用层，TCP/IP 是底层套件。
- **L3 键盘**：superkey ⊃ candidate key ⊃ primary key；candidate = **minimal** superkey（Uniqueness + Irreducibility）。
- **L3 必背**：每个关系必须有 PK；**PK 不能含 NULL**；FK 引用父表的 **candidate/primary key**；RI：FK 值 = 父表键值 **或 NULL**。
- **L3 三个词**：RESTRICT 拒、CASCADE 连带、SET NULL 置空；`NO ACTION` 是 SQLite 默认（= 拒）。
- **L3 易错**：不能只看现有数据推候选键（L3 p19）；NULL ≠ 0 ≠ 空格；`NULL = NULL` → UNKNOWN。
- **L4 合法性**：π 下标必须**属性集**；出现 `=`/`>`/`and` ⇒ 无效 ⇒ 改写成 σ（三卷每年都考这一分）。
- **L4 顺序**：由内向外 **σ → ⋈ → π**；先筛行后切列（反过来的 $\sigma(\pi(...))$ 常不合法）。
- **L4 ⋈**：只按**同名属性**等值连；同名属性**只留一份**；没有同名属性 ⇒ 退化为笛卡尔积（警惕）。
- **L4 π**：结果**自动去重**（关系是集合）；行序/列序无意义。
- **L4 集合**：∪/∩/− 都要 **union-compatible**（属性数同 + 对应域同）；× 不要。
- **L4 ×**：属性数相加、行数相乘；单独用没意义，要配 σ 或改 ⋈。
- **L4 ρ**：三种形式记一句——改关系名+属性名 / 只改关系名 / 只改属性名；用途 = 统一 schema 做集合运算、自连接消歧。
- **L5 符号**：实体 = 圆角矩形；属性 = 椭圆；联系 = 菱形 + 连线；基数标在**连线两端**；PK 属性**下划线**。
- **L5 基数**：1:1（讲师-办公室）、1:M（讲师 tutors 多学生，学生只有 1 导师）、M:M（学生-模块）；**两个方向都要读**。
- **L5 翻译**：1:M ⇒ 1 端 PK 放进 M 端当 FK；M:M ⇒ 新建连接表（PK = 两端 PK 组合）。
- **L5 易错**：degree of a relationship（参与实体数）≠ degree of a relation（列数）。
- **L6 流程**：划名词/动词 → 定实体（ID/name 归属性）→ 逐句加关系+标基数 → 加属性+主键下划线 → 拆 M:M → 合并冗余 1:1 → 写 Assumptions。
- **L6 M:M 解释题**三句：单元格单值放不下 ⇒ 整行重复（data duplication）；拆成两个 1:M；新增连接实体（Student–Enrolment–Module）。
- **L6 1:1**：若 "every A has a B and every B has an A" ⇒ 冗余 ⇒ **合并成一个实体**（Supplier + Address）。
- **L6 扣分**：基数标反、忘下划线、M:M 不拆、图不可读、漏 Assumptions（每题都可能 −1）。
- **L7 四步**：entity→table、attribute→column、type≈domain、relationship→FK。
- **L7 骨架**：`CREATE TABLE 表 (列 类型 [约束], …, PRIMARY KEY(...), FOREIGN KEY(...) REFERENCES 父(列) [ON UPDATE ...][ON DELETE ...]);` 分号结尾、最后列后不加逗号。
- **L7 FK 硬规则**：被引用列必须是 **PRIMARY KEY 或 UNIQUE**，否则约束无法执行。
- **L7 删除顺序**：先删子表再删父表；`DROP TABLE [IF EXISTS]`；不可撤销。
- **L7 SQLite**：`PRAGMA foreign_keys = ON;` 必须写；PK 可含 NULL 的 quirk 按标准答"不含"。
- **L7 类型**：INTEGER/REAL/CHAR(n)/VARCHAR(n)/TEXT/DATE；定长代码 CHAR(n)、姓名 VARCHAR(n)、金额 INTEGER。
- **L8 INSERT**：不写列名 ⇒ VALUES 必须覆盖**所有列**；值数=列数；多行用逗号；DEFAULT 自动填；省略 PK ⇒ DBMS 自动生成（唯一但**不一定连续**）。
- **L8 查询**：`SELECT [DISTINCT] 列 FROM 表 WHERE 条件 ORDER BY 列 [ASC|DESC]`；`<>` 不等于；字符串单引号；DISTINCT 整行去重。
- **L8 执行顺序**：FROM → WHERE → SELECT → ORDER BY；**WHERE 不能用 SELECT 别名**，ORDER BY 可以。
- **L9 别名**：`AS`；表别名 `Student AS s`；**WHERE 不能用列别名**（值还没算出来）。
- **L9 子查询**：先内后外；`IN/NOT IN`（集合）、`EXISTS/NOT EXISTS`（有无，大集合更快、找到即停）、`=`（单值）。
- **L9 NULL**：`= NULL` 永远不成立 ⇒ `IS NULL`/`IS NOT NULL`；`NOT IN` 遇 NULL 整体失效 ⇒ 改 `NOT EXISTS`。
- **L9 聚合**：COUNT(*) 数所有行；COUNT(col) 不数 NULL；SUM/AVG/MIN/MAX；ROUND(x,2) 对齐小数位。
- **L9 分组**：SELECT 里非聚合列**必须**出现在 GROUP BY；**WHERE 过滤行、HAVING 过滤组**。
- **L9 UNION**：行拼接（列数/域要兼容）；报告题常用 `'Overall'` 这种常量列。
- **L9 需求词**：for each → GROUP BY；total → SUM；average → AVG；range → MAX−MIN；top → ORDER BY DESC LIMIT / MAX 子查询；at least one → JOIN/EXISTS；exclude → NOT IN/NOT EXISTS。
- **L10 JOIN 五型**：CROSS（笛卡尔，慎用）、INNER（默认，只匹配）、LEFT（保左表全部，补 NULL）、NATURAL（同名属性自动等值）、FULL OUTER（两边全保，SQLite≥3.39）。
- **L10 LEFT**：RIGHT JOIN 一律改写成 LEFT JOIN + 换表序；多表 LEFT 全链靠 NULL 体现缺失。
- **L10 歧义**：多表同名列必须写 `表名.列名`，否则 "ambiguous column name"。
- **L10 UPDATE**：`UPDATE 表 SET 列=值[, ...] [WHERE]`；**WHERE 省 = 全表**；可引同行其它列（grade = grade + 10）。
- **L10 DELETE**：`DELETE FROM 表 [WHERE]`；**WHERE 省 = 全表**；返回删除行数。
- **L10 RI 修改**：动父表前想子表；NO ACTION（默认）拒绝、CASCADE 连带、SET NULL 置空；SQLite 记得 PRAGMA。
- **L10 事务**：序列语句 = 一个单元，**全做或全不做**；`BEGIN TRANSACTION; ... COMMIT; / ROLLBACK;`；SQLite 单条语句自动包隐式事务。
- **L10 ACID**：Atomic 全存、Consistent 合法态、Isolated 互不影响、Durable 崩溃后仍在——四个词各配一句英文。
- **考场检查 1**：Q2(a) 先判合法性再求值；每个中间表标算子，集合运算写 union-compatible。
- **考场检查 2**：Q2(b) 输出题写**列名 + 行**；注意 DISTINCT、边界值、NULL/NA、ORDER BY 方向。
- **考场检查 3**：Q2(c)/Q3(c) 先圈需求词再写 SQL；SELECT 非聚合列必须进 GROUP BY；别名/ROUND 对齐样例。
- **考场检查 4**：Q3(a) 图上标齐基数 + 主键下划线 + 拆 M:M + Assumptions；Q3(b) 每表都有 PK，每个 FK 都有 REFERENCES。
- **考场检查 5**：时间分配（2 小时 50 分）≈ Q1 20 分钟、Q2 30 分钟、Q3 50 分钟、检查 20 分钟——**Q3(b) DDL 与 Q3(a) ERD 是大分值，先做**。

## 附录 C · 与 [[definition]] 的对照

定义原文见 [[definition]]（按 L2–L10 分讲收 `Definition` 框与【术语】；本文件只讲**怎么用**、不重抄定义）。一句话分工：**definition 背"是什么"，point（本文）背"怎么用"，[[exam]] 是真题演练**。

**C.1 哪些内容只在本文件（definition 里不会有）**

| 内容 | 为什么只在 point |
| --- | --- |
| 每讲的 **## 套路**（卷面题型 / 解题步骤 / 扣分点） | definition 按"术语"组织，不按"题型"组织 |
| 每讲的 **## 格式**（卷面排版、模板、满分句式） | 纯应试产物 |
| SQL 四讲的**语法速查卡**与**查询执行顺序**（L8/L9/L10） | definition 不收"写法"，只收术语 |
| **自测题 + 解答**（每讲 2–3 题） | point 特有，答案用引用块便于遮住 |
| **附录 A 课件缺口**（缺失讲义、承诺未兑现、平台坑、错别字） | 事实核对类，与定义无关 |
| **附录 B 考前 30 分钟速览** | 纯复习工具 |
| 跨讲**分值锚点表**（哪讲对应哪题、多少分） | 统计分析 |
| 2024-25 Q2(4)/2022 Q2(d)/2023-24 Q2(d) 的**答题模板** | 模板属于 exam，但 point 给出"下笔前 5 分钟"的压缩版 |

**C.2 哪些内容在 definition（本文只链接、不重抄）**

| 讲 | definition 收的东西 | 本文怎么用 |
| --- | --- | --- |
| L2 | DBMS / DDL / DML / DCL / DQL / DBMS architecture 的【术语】英文原文、ANSI/SPARC 三层原句 | 用 [[definition#L2 Introduction to Databases and Networking\|L2 定义]] 的英文句答题；本文给"问题→能力"对照表 |
| L3 | `Definition (Candidate Key)`、`Definition (Primary Key)`、`Definition (Foreign Key)`、`Definition (Referential Integrity)` 逐字原文（含 `matche` 的 `[sic]` 标注） | 套路 1/2 直接套用这些框的原句；本文补"怎么在 DDL 里落地" |
| L4 | σ/π/⋈/×/∪/∩/−/ρ 的英文定义与记号对照表 | 本文给"求值步骤 + 合法性判断 + 卷面排版"；定义句子回 definition 取 |
| L5 | Entity / Entity Type / Entity Instance / Attribute / Relationship / Degree / Cardinality Ratio 的【术语】英文 | 本文给"哪句题面 ⇒ 哪种基数"的判读法 |
| L6 | M:M、1:1、redundant relationship、junction table 的英文表述 | 本文给"六步流水线"与"8 分扣分表" |
| L7 | DDL、DML、DCL、PRIMARY KEY、UNIQUE、FOREIGN KEY、RESTRICT/CASCADE/SET NULL、DEFAULT、数据类型、SQLite affinity 的英文 | 本文给可直接抄的 DDL 模板与建表顺序 |
| L8 | INSERT / SELECT / WHERE / DISTINCT / ORDER BY / DEFAULT 的英文定义 | 本文给输出题的"逐行代入法"与执行顺序 |
| L9 | Alias / Subquery / IN / EXISTS / Aggregate Functions / GROUP BY / HAVING / UNION / NULL / IFNULL 的英文 | 本文给"需求词 → 子句"映射表与模板查询 |
| L10 | JOIN 五型、UPDATE、DELETE、Transaction、ACID 的英文原文 | 本文给 Q2(d) 三段式答案模板与 JOIN 输出模拟法 |

**C.3 不重复、但要注意的两处边界**

1. **Web/Interfaces 术语不进 definition**（HTML/CSS/JS/DOM/Flask），只在 [[exam]] 的 Q1 附录就地解释；本文只在附录 A 标"讲义缺失"，不展开教。
2. **页码以 definition 为准**：若两边页码冲突，**以 definition 的【定义】页码为准**（它逐条对过页脚）；本文的页码用于"这一页有这个例子/这段讲解"，不用于背定义。

**C.4 建议的复习动作（把两份文件串起来）**

1. 过一遍 [[definition]] 的 **Definition 框 + 中文 + 易错**（每个 30 秒）。
2. 打开本文对应讲的 **## 套路**，把"步骤"抄成一张 A4 流程卡；再把 **## 格式** 里的模板抄在卡片背面。
3. 做本文 **### 自测**（遮住 `> 解答`），错的回 [[definition]] 找对应条目。
4. 考前 30 分钟：只看**附录 B**；进考场前 5 分钟：只看各讲"扣分点"汇总。
