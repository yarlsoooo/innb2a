# Lecture 2：布尔逻辑（Boolean Logic）

- 对应课件：Week2_Lecture 2 - Boolean Logic Pre.pdf（共 52 页）
- 日期：2026 年 10 月 16 日
- 讲师：Dr. Libin HONG
- 一句话总结：这一讲把"计算机里一切芯片都只是布尔函数的实现"这件事讲透：从真值表出发综合出布尔表达式，化简后用门电路搭出来，再用 HDL 描述、用测试脚本在硬件仿真器里验证，最后处理多比特总线。

## 1. 本节概览与学习目标

第 1 讲说明计算机是分层抽象的；这一讲进入最底层，回答"门电路到底能表达什么"。核心只有一句话：任何一个布尔函数（Boolean function）都能用 And、Or、Not 三种运算写出来，而 And、Or、Not 又都能用与非门（NAND）搭出来，所以万能的原材料只有一个 NAND。之后课件把这条链条走通：真值表 → 布尔表达式 → 化简 → 门图 → HDL 代码 → 硬件仿真器验证 → 多比特总线。

学完这一讲，你应当能够：

- 说出布尔值、布尔函数、真值表三者的关系，独立写出任意两变量函数并识别其名字；
- 用括号与优先级正确计算布尔表达式的值（Not 最紧，其次 And，最后 Or）；
- 熟练使用布尔代数定律（幂等、结合、交换、分配、互补、双重否定、De Morgan）化简表达式；
- 由真值表综合出"最小项之或"形式的表达式，再化简成更省门的式子；
- 用 HDL 描述一个门级芯片，并写出配套的测试脚本（test script）；
- 解释多比特总线（bus）与子总线（sub-bus）的含义，读懂并写出 `a[16]`、`a[0..7]` 这类写法。

## 2. 知识点详解

### 2.1 布尔值与布尔函数（Boolean Values and Boolean Functions）

大白话：世界可以被压缩成两种状态——通电/不通电、真/假。课件用 False/True、N/Y、0/1、黑/白来类比同一件事，课程里统一写 `0` 和 `1`。

严谨说法：布尔函数（Boolean function）形如 `f(v1, ..., vn)`，其中每个输入 v 和输出 f 都只能取 0 或 1。同一个函数有多种表示法：

| 运算 | 文字写法 | 符号写法 |
| --- | --- | --- |
| 与（And） | `x And y` | `x ∧ y` |
| 或（Or） | `x Or y` | `x ∨ y` |
| 非（Not） | `Not(x)` | `¬x` 或 `x′` |

**关键结论**：所有芯片都只由三种基础门搭建——And、Or、Not；除此之外没有积分、除法、微分这类运算。这被称为布尔函数的"规范表示（canonical representation）"能力，后面会证明。

### 2.2 基本门与真值表（Logic Gates and Truth Tables）

大白话：门就是"给定输入后按规则决定输出的黑盒"。真值表是穷举所有输入组合后记录输出的表，是芯片的"身份证"。

| x | y | And | Or | Nand | Nor | Xor |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

- Not 门（inverter，反相器）：0 变 1、1 变 0，只用一个输入。符号输出端的小圆圈（bubble）表示"取反"；小圆圈也可以画在输入端，表示该输入是低电平有效（active-low），默认则是高电平有效（active-high）。
- Nand 的读法：先与再非；"x、y 都为 1 时输出 0，否则输出 1"。
- 课件强调：我们只做仿真、不做真实电路，但要始终记住电路背后的意图——电是否流过、信号通不通。

两个变量的布尔函数一共 16 种，它们构成完整的函数清单（复习时可用来对表）：

| 函数 | 名称 | x y = 00 | 01 | 10 | 11 |
| --- | --- | --- | --- | --- | --- |
| 0 | 常量 0 | 0 | 0 | 0 | 0 |
| x And y | 与 | 0 | 0 | 0 | 1 |
| x And Not y | | 0 | 0 | 1 | 0 |
| x | 选择 x | 0 | 0 | 1 | 1 |
| Not x And y | | 0 | 1 | 0 | 0 |
| y | 选择 y | 0 | 1 | 0 | 1 |
| x Xor y | 异或 | 0 | 1 | 1 | 0 |
| x Or y | 或 | 0 | 1 | 1 | 1 |
| Not (x Or y) | 或非 | 1 | 0 | 0 | 0 |
| Equivalence | 同或（等价） | 1 | 0 | 0 | 1 |
| Not y | | 1 | 0 | 1 | 0 |
| If y then x | 蕴含 | 1 | 0 | 1 | 1 |
| Not x | | 1 | 1 | 0 | 0 |
| If x then y | 蕴含 | 1 | 1 | 0 | 1 |
| Not (x And y) | 与非 | 1 | 1 | 1 | 0 |
| 1 | 常量 1 | 1 | 1 | 1 | 1 |

### 2.3 布尔表达式、括号与优先级（Expressions, Parentheses and Precedence）

大白话：表达式就是"从里往外剥洋葱"地算，括号先算。

规则（课件原文）：先算括号；Not 结合最紧；其次 And；最后 Or。数学上有人觉得优先级是"给懒人用的"，但考试和 HDL 都按这套规则来，拿不准就加括号。

例：`Not(0 Or (1 And 1)) = Not(0 Or 1) = Not(1) = 0`；`Not(0) Or (1 And 1) = 1 Or 1 = 1`。同样几个符号，括号不同结果不同。

按优先级计算：`f(a, b, c) = Not(a) Or (b) And (c)`，当 `a=1, b=1, c=0` 时，先算 `Not(a)=0`，再算 `(b) And (c)=0`，最后 `0 Or 0 = 0`。

### 2.4 布尔代数化简定律（Laws of Boolean Algebra）

大白话：化简就是"用规则把式子变短"，目的是少用门。

| 定律 | 与形式 | 或形式 / 说明 |
| --- | --- | --- |
| 幂等律（idempotent law） | `x And x = x` | `x Or x = x` |
| 结合律（associative law） | `(x And y) And z = x And (y And z)` | `(x Or y) Or z = x Or (y Or z)` |
| 交换律（commutative law） | `x And y = y And x` | `x Or y = y Or x` |
| 分配律（distributive law） | `x And (y Or z) = (x And y) Or (x And z)` | `x Or (y And z) = (x Or y) And (x Or z)` |
| 互补律（complement law） | `x And Not(x) = 0` | `x Or Not(x) = 1` |
| 双重否定（involution law） | `Not(Not(x)) = x` | 连续取反两次回到原值 |
| De Morgan 定律 | `Not(x And y) = Not(x) Or Not(y)` | `Not(x Or y) = Not(x) And Not(y)` |

课件例题：化简 `Not(Not(x) And Not(x Or y))`，每一步都要写出用了哪条定律（考试常考"写出依据"）：

1. 对 `Not(x Or y)` 用 De Morgan：变成 `Not(x) And Not(y)`；
2. 结合律：`Not(Not(x) And (Not(x) And Not(y))) = Not((Not(x) And Not(x)) And Not(y))`；
3. 幂等律：`Not(x) And Not(x) = Not(x)`，得 `Not(Not(x) And Not(y))`；
4. 再对整体用 De Morgan：`Not(Not(x) And Not(y)) = Not(Not(x)) Or Not(Not(y))`；
5. 双重否定：`x Or y`。

### 2.5 布尔函数综合：从真值表到表达式（Boolean Function Synthesis）

大白话：子主题是"反向工程"——老师只给你真值表，你要写出能产生这张表的式子。方法很机械：把所有输出为 1 的行挑出来，每行写一个"与项"，再把它们"或"起来。

步骤（标准做法，也叫最小项之和 SOP）：

1. 在真值表中找出所有 `f = 1` 的行；
2. 每一行写一个与项：变量取 1 写原变量、取 0 写 `Not(变量)`，多个变量相 And；
3. 所有与项相 Or，得到"规范表达式"；
4. 用布尔定律化简（"函数压缩"），减少门数。

课件例题：真值表在 `(x,y,z) = (0,0,0)、(0,1,0)、(1,0,0)` 三行输出 1，其余为 0。

```text
f = (Not(x) And Not(y) And Not(z))
  Or (Not(x) And y And Not(z))
  Or (x And Not(y) And Not(z))
```

化简过程：

1. 前两项用互补律（合并 `y` 与 `Not(y)`）：`Not(x) And Not(z)`；
2. 式子变成 `(Not(x) And Not(z)) Or (x And Not(y) And Not(z))`；
3. 提取公因子 `Not(z)`（分配律）：`(Not(x) Or (x And Not(y))) And Not(z)`；
4. 括号内再用分配律化简，最终得 `(Not(x) Or Not(y)) And Not(z)`。

**为什么要化简**：两种写法功能都对，但化简后有三大好处——更简单、更透明；门更少意味着硅片更小、更便宜、更快、更省电、周期更少、更可靠；对作业（coursework）的评分也有直接影响。

### 2.6 万物皆可由 NAND 搭建（Every Chip from NAND Gates）

大白话：Nand 是"万能积木"，Not、And、Or 都能用它拼出来。

推导链（课件要求会背）：

- 所有布尔逻辑都能由 And、Or、Not 实现——因为"真值表转表达式"的方法只用到这三样；
- 所有布尔逻辑都能由 And 和 Not 实现——因为 `x Or y = Not(Not(x) And Not(y))`；
- 所有布尔逻辑都能由 Nand 实现——因为 `Not(x) = Nand(x, x)`，`And(x, y) = Not(Nand(x, y))`。

课件同时提醒：只用 NAND 一种门"既精简又优雅，但通常不是最优"（seldom optimal），实际设计会在门数、延迟、功耗之间折中。

### 2.7 门逻辑与 HDL（Gate Logic and HDL）

大白话：门是物理器件，HDL 是描述"门怎么连"的语言，仿真器是验证连得对不对的工具。

- 基本门（elementary gates）只有 1 个或 2 个输入；输入为 3 个以上的门必须由多个门组合而成，叫复合门（composite gates）。
- 设计一个门的完整流程：设计门的结构 → 用 HDL 写出结构 → 在硬件仿真器（hardware simulator）里测试 → 优化设计 → 用硅片实现。

HDL 的门级结构（以课件 Xor 为例）：上面是接口声明（`IN`、`OUT`），下面是 `PARTS:` 里的具体连接。

```text
/** Xor gate: out = (a And Not(b)) Or (Not(a) And b) */
CHIP Xor {
    IN a, b;
    OUT out;
    PARTS:
    Not (in=a, out=nota);
    Not (in=b, out=notb);
    And (a=a, b=notb, out=aAndNotb);
    And (a=nota, b=b, out=notaAndb);
    Or (a=aAndNotb, b=notaAndb, out=out);
}
```

写 HDL 时的三个常见错误（课件专门列了）：

1. HDL 文件名与芯片名要一致，保存成 `xor1.hdl`，不要变成 `xor1.hdl.txt`——记事本有时会自动加 `.txt`；
2. 文件名只能用简单字符，`%`、`$`、`_` 等不允许；
3. 仿真器自带基础芯片的实现，但只要目录中存在你写的同名芯片，它就会用你的版本；你的版本写错，所有上层芯片都会报错或算错。

### 2.8 硬件仿真器与测试脚本（Hardware Simulator and Test Scripts）

大白话：测试脚本就是"把输入逐个摆一遍、每摆一次就让仿真器算输出"的程序。

仿真器有两条路：加载芯片（Load Chip，纯交互式地改输入看输出）和加载脚本（Load Script，自动跑完整个测试）。脚本可以带输出文件（output file）和比较文件（compare file），用来自动判对错。

课件给出的 Xor 测试脚本：

```text
load Xor.hdl,
output-file And.out,
output-list a b out;
set a 0, set b 0, eval, output;
set a 0, set b 1, eval, output;
set a 1, set b 0, eval, output;
set a 1, set b 1, eval, output;
```

四条关键命令的含义：

- `load`：加载 HDL 文件；
- `output-file`、`output-list`：指定输出文件和列格式；
- `set ... , eval`：给引脚赋值，然后让电路重新计算；
- `output`：把当前引脚值写入输出文件。

### 2.9 多比特总线与子总线（Multi-bit Buses and Sub-buses）

大白话：总线就是把一排 0/1 当成一个整体来搬，像一列火车而不是一节车厢。

- 总线的本质是比特数组（arrays of bits），HDL 用 `a[16]` 这种写法表示 16 位；
- 例：`CHIP Add16 { IN a[16], b[16]; OUT out[16]; ... }`；多个加法器可以串起来，如 `Add3Way16` 用两个 `Add16` 把三个 16 位数相加；
- 访问单个比特：`a[0]` 是该总线最右边的位；注意 `a[4]` 表示"总宽度为 4 位"，不是"第 4 位"，下标最大到 `a[3]`；
- 逐位运算：`And4(a[4], b[4], out[4])` 对两个 4 位输入逐位相 And；`And4Way(a[4], out)` 把 4 位输入的所有位"全 And 成 1 位"；
- 子总线（sub-bus）：总线可以由子总线拼成，也可以拆成子总线，例如 `Add16(a[0..7]=lsb, a[8..15]=msb, b=..., out=...)`、`Add16(..., out[0..3]=t1, out[4..15]=t2)`。

Nand2Tetris HDL 的几条语法约定（课件原文）：

- 总线从右往左编号：`a[16]` 时 `a[0]` 是最右位，`a[15]` 是最左位；
- 在 parts 的输出总线上允许子总线重叠；
- 内部引脚总线的宽度由仿真器自动推断；
- `false` 和 `true` 常量可以作为任意宽度的总线使用。

## 3. 本节小结

- 布尔函数 `f(v1,...,vn)` 的输入输出都只取 0/1，可用表达式、真值表、门电路、HDL 四种形式表示，四者可以互转。
- 三种基础运算 And、Or、Not；Nand 是万能门：`Not(x)=Nand(x,x)`，`And(x,y)=Not(Nand(x,y))`，`Or(x,y)=Not(Not(x) And Not(y))`。
- 表达式计算顺序：括号 → Not → And → Or；拿不准就加括号。
- 化简定律七件套：幂等、结合、交换、分配、互补、双重否定、De Morgan；化简过程要写清每一步依据。
- 真值表综合法：挑出 f=1 的行，每行一个最小项（取 1 写原变量、取 0 写非），再全部 Or，最后化简。
- 化简的意义：门少 → 更便宜、更快、更省电、更可靠，作业也看这个。
- 门的完整设计流程：设计结构 → HDL 描述 → 仿真器测试 → 优化 → 硅片实现。
- HDL 三常见错误：`.hdl.txt` 后缀、非法字符、用错误的自制芯片覆盖内置芯片。
- 测试脚本用 `set` 摆输入、`eval` 重算、`output` 记录，可配合 output-file 自动判分。
- 总线把多比特当整体处理；`a[0]` 是最右位，`a[15]` 是最左位；子总线用 `a[0..7]`、`a[8..15]` 表示。

## 4. 易错点与复习提示

- `Not` 的优先级高于 `And` 和 `Or`，而 `And` 又高于 `Or`；`Not(a) Or (b) And (c)` 不等于 `Not(a Or (b And c))`，写式子时括号别乱省。
- 真值表转表达式时，取 0 的变量要写"非"，取 1 的写原变量；不要反过来。
- 化简要一步一律，写出定律名称；只写结果的化简题通常拿不到步骤分。
- `Nand` 不是"与非门再取反"，它本身就是"先与后非"，真值表是 And 的取反。
- `Xor` 输出 1 的条件是"恰好一个输入为 1"，不是"至少一个为 1"（那是 Or）。
- HDL 中 `Not(in=a, out=out)` 的 `in` 名是芯片内置接口名，不能随便把 `in` 改成 `a`；参数名要和芯片接口一致。
- `a[4]` 表示 4 位宽总线，不是第 4 位，也没有 `a[4]` 这个位（最高位是 `a[3]`）；这是作业里最常见的错误来源。
- 测试脚本最后一行也要有 `output`，否则最后一个输入组合不会被记录。

## 5. 关键术语中英对照

| 中文 | English | 简要说明 |
| --- | --- | --- |
| 布尔逻辑 | Boolean logic | 用 0/1 表示真假并做运算的逻辑体系 |
| 布尔函数 | Boolean function | 输入输出都只取 0/1 的函数 |
| 真值表 | truth table | 穷举输入组合并列出输出的表 |
| 与门 | And gate | 全 1 才输出 1 |
| 或门 | Or gate | 有 1 就输出 1 |
| 非门 / 反相器 | Not gate / inverter | 输出取反，符号上的小圆圈表示取反 |
| 与非门 | Nand gate | And 后取反，课程默认的原始门 |
| 或非门 | Nor gate | Or 后取反 |
| 异或门 | Xor gate | 恰好一个输入为 1 时输出 1 |
| 规范表示 | canonical representation | 用 And/Or/Not 写出任意布尔函数的标准形式 |
| 最小项 | minterm | 真值表某一行对应的"与项" |
| 与或式 | sum of products, SOP | 最小项之或，真值表综合的标准结果 |
| 幂等律 | idempotent law | x And x = x，x Or x = x |
| 结合律 | associative law | 同类运算可以任意结合 |
| 交换律 | commutative law | 同类运算可以交换顺序 |
| 分配律 | distributive law | And 对 Or、Or 对 And 的展开 |
| 互补律 | complement law | x And Not(x)=0，x Or Not(x)=1 |
| 双重否定 | involution law / double negation | Not(Not(x)) = x |
| 德摩根定律 | De Morgan's law | 整体取反等于逐项取反再换运算符 |
| 复合门 | composite gate | 由多个基本门组成的多输入门 |
| 硬件描述语言 | Hardware Description Language, HDL | 描述芯片结构与连接的语言 |
| 硬件仿真器 | hardware simulator | 运行 HDL、验证芯片功能的工具 |
| 测试脚本 | test script | 自动设置输入、执行、记录输出的脚本 |
| 总线 | bus | 把多个比特当作一个整体处理的数组 |
| 子总线 | sub-bus | 从总线中切出的一段连续比特 |
| 低电平有效 | active-low | 用 0 表示"有效"的输入约定 |

## 6. 习题

### 6.1 概念题

1. 课件说"每个芯片都只由 And、Or、Not 搭建"，又说"只用 Nand 一种门就够了"。请写出从 And/Or/Not 到只用 Nand 的完整推导（三条式子），并解释课件为什么说 Nand 方案"精简但不一定最优"。
2. 解释 Not 门符号上小圆圈（bubble）的两种用法：画在输出端表示什么，画在输入端表示什么；再说明"默认高电平有效（active-high）"的含义。
3. 列出写 HDL 时的三个常见错误，并说明每个错误会造成什么后果。特别是：如果自己写的 `And.hdl` 是错的，为什么整个作业会大面积失败？
4. 真值表、布尔表达式、门电路、HDL 四种表示形式之间是什么关系？为什么说它们之间可以"互转"？

### 6.2 计算与推导题

1. 按优先级计算：`f = Not(x) Or (y And z)`，分别求 `(x,y,z)=(0,1,0)`、`(1,0,1)`、`(1,1,1)` 时的 f 值。
2. 用真值表法写出函数 `f(x,y,z)` 的表达式并化简，已知 f 仅在 `(0,0,0)`、`(0,1,0)`、`(1,0,0)` 三处为 1。
3. 逐步化简 `Not(Not(x) And Not(x Or y))`，每一步写出所用定律名称，最后说明它等于什么。
4. 用真值表验证 `Not(x And y) = Not(x) Or Not(y)`，并用它推导 `Or(x,y)` 只用 Nand 的写法。

### 6.3 综合应用题

1. 用 4 个 Nand 门实现 Xor：`out = Nand(Nand(a, Nand(a,b)), Nand(b, Nand(a,b)))`。先用真值表验证这个式子，再写出对应的 HDL（内部引脚命名自选）。
2. 写出 `And4` 的 HDL：输入 `a[4], b[4]`，输出 `out[4]`，逐位相 And；再写出 `And4Way` 的 HDL：输入 `a[4]`，输出 1 位 `out`，把 4 位全部相 And。说明两者输入输出宽度的差别。
3. 为 `Xor` 芯片写一个测试脚本：加载 `Xor.hdl`、把结果写入 `Xor.out`、输出 a、b、out 三列，并穷举四种输入组合。

## 7. 参考答案

### 6.1 概念题答案

1. 三条推导：`Not(x) = Nand(x, x)`；`And(x, y) = Not(Nand(x, y))`；`Or(x, y) = Not(Not(x) And Not(y))`。因为"真值表综合"只用到 And/Or/Not，而这三者都可由 Nand 表达，所以任意布尔函数都能用 Nand 搭出。课件说"精简但不一定最优"，是因为只用单一门往往门数更多、延迟更大，实际设计要在门数、延迟、功耗、成本之间折中，通常不会真的只用 Nand。
2. 画在输出端的小圆圈表示对输出取反（complementation），即 Not；画在输入端的小圆圈表示该输入是低电平有效（active-low）：输入 0 时该信号才被视为"有效/为真"。默认高电平有效意味着不画小圆圈时，输入 1 表示有效。
3. 三个错误与后果：(1) 存成 `xor1.hdl.txt`，仿真器按 `xor1.hdl` 找不到文件或加载失败；(2) 文件名含 `%`、`$`、`_` 等不允许的字符，芯片无法被正确加载；(3) 仿真器自带基础芯片实现，但同名自制芯片优先，如果自己的 `And.hdl` 写错，所有用到 And 的上层芯片（Xor、Adder、ALU 等）都会跟着算错，所以作业会大面积失败。
4. 四种形式描述的是同一个布尔函数：真值表是输入组合到输出的完整清单；表达式是代数形式；门电路是表达式的物理实现；HDL 是对门电路的文本描述。因为四者都精确规定了"给定输入对应的输出"，所以可以互换：真值表可综合出表达式，表达式可画出电路，电路可用 HDL 写出，仿真 HDL 又能还原真值表。

### 6.2 计算与推导题答案

1. 按"Not 先、And 次、Or 后"：(0,1,0)：`Not(0) Or (1 And 0) = 1 Or 0 = 1`；(1,0,1)：`Not(1) Or (0 And 1) = 0 Or 0 = 0`；(1,1,1)：`Not(1) Or (1 And 1) = 0 Or 1 = 1`。
2. 三个为 1 的行分别是 `Not(x) And Not(y) And Not(z)`、`Not(x) And y And Not(z)`、`x And Not(y) And Not(z)`。合并前两项：`Not(x) And Not(z)`；再与第三项提取 `Not(z)`，得 `(Not(x) Or (x And Not(y))) And Not(z)`，化简为 `(Not(x) Or Not(y)) And Not(z)`。
3. `Not(Not(x) And Not(x Or y))` → 对 `Not(x Or y)` 用 De Morgan 得 `Not(x) And Not(y)` → 式子为 `Not(Not(x) And (Not(x) And Not(y)))` → 结合律 → `Not((Not(x) And Not(x)) And Not(y))` → 幂等律 → `Not(Not(x) And Not(y))` → 整体 De Morgan → `Not(Not(x)) Or Not(Not(y))` → 双重否定 → `x Or y`。结果等于 `x Or y`。
4. 真值表四行：(0,0) 时 `Not(0 And 0)=Not(0)=1`，右侧 `Not(0) Or Not(0)=1`；(0,1) 时 `Not(0)=1`，右侧 `1 Or 0=1`；(1,0) 时 `Not(0)=1`，右侧 `0 Or 1=1`；(1,1) 时 `Not(1)=0`，右侧 `0 Or 0=0`，两列完全一致。由 `Or(x,y)=Not(Not(x) And Not(y))`，把 `Not(x)` 换成 `Nand(x,x)`、`Not(y)` 换成 `Nand(y,y)`，外层 Not 换成 `Nand(z,z)`，即 `Or(x,y)=Nand(Nand(x,x), Nand(y,y))`。

### 6.3 综合应用题答案

1. 设 `n1 = Nand(a,b)`，`n2 = Nand(a,n1)`，`n3 = Nand(b,n1)`，`out = Nand(n2,n3)`。验证：`(a,b)=(0,0)` 时 `n1=1, n2=1, n3=1, out=0`；`(0,1)` 时 `n1=1, n2=1, n3=0, out=1`；`(1,0)` 时 `n1=1, n2=0, n3=1, out=1`；`(1,1)` 时 `n1=0, n2=1, n3=1, out=0`，正是 Xor。HDL 如下：

```text
CHIP Xor {
    IN a, b;
    OUT out;
    PARTS:
    Nand (a=a, b=b, out=n1);
    Nand (a=a, b=n1, out=n2);
    Nand (a=b, b=n1, out=n3);
    Nand (a=n2, b=n3, out=out);
}
```

2. `And4` 是两个 4 位输入的逐位与，输出 4 位；`And4Way` 是单个 4 位输入内部各位全部相与，输出 1 位。

```text
CHIP And4 {
    IN a[4], b[4];
    OUT out[4];
    PARTS:
    And (a=a[0], b=b[0], out=out[0]);
    And (a=a[1], b=b[1], out=out[1]);
    And (a=a[2], b=b[2], out=out[2]);
    And (a=a[3], b=b[3], out=out[3]);
}

CHIP And4Way {
    IN a[4];
    OUT out;
    PARTS:
    And (a=a[0], b=a[1], out=t01);
    And (a=t01, b=a[2], out=t012);
    And (a=t012, b=a[3], out=out);
}
```

3. 测试脚本如下（每一行先 `set` 输入，再 `eval` 求值，最后 `output` 记录）：

```text
load Xor.hdl,
output-file Xor.out,
output-list a b out;
set a 0, set b 0, eval, output;
set a 0, set b 1, eval, output;
set a 1, set b 0, eval, output;
set a 1, set b 1, eval, output;
```
