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
