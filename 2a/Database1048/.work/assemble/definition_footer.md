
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
