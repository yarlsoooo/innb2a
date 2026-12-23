# Lecture 1：课程总览（Overview）

- 对应课件：Week1_Lecture 1 - Overview.pdf（共 36 页）
- 日期：2026 年 10 月 9 日（课件首页标注）
- 讲师：Dr. Libin HONG and Dr. Heng YU
- 一句话总结：这一讲是全课程的"地图"：说明计算机是由晶体管、逻辑门、体系结构、操作系统、应用软件一层层抽象搭起来的，我们要顺着 Nand2Tetris 的路线自底向上把整台机器造一遍，并交代教材、内容范围、学习成果与考核方式。

## 1. 本节概览与学习目标

第 1 讲不教具体电路，也不要求会做题，它解决的是"这门课为什么这样安排"。本讲先立两个总纲。第一，现代计算机系统由多层功能层构成，每层只依赖下层提供的接口、隐藏下层的实现细节，这就是抽象（abstraction）；硬件与软件在这套视角下常常是等价的。第二，理解计算机最好的办法是亲手造一台：从最原始的与非门（NAND gate）开始，逐层搭出加法器、ALU、寄存器，最后得到能跑程序的 CPU。后面每一讲就是这条链上的一层，详见第 2 至第 7 讲。

学完这一讲，你应当能够：

- 说清本课程"学什么、不学什么"，以及它和 Programming、数据库（Database，DB）、软件工程（Software Engineering，SE）、编译器、操作系统等课程的分工。
- 解释计算机系统层次结构（Computer Systems Hierarchy），说明 Level 0 到 Level 5 各层做什么、相邻层之间由谁负责转换。
- 说明程序从高级语言到硬件执行、再到物理器件的完整链条，区分编译器、汇编器、汇编语言、机器语言。
- 说出 Nand2Tetris 的硬软件栈，以及硬件描述语言（Hardware Description Language，HDL）与 HardwareSimulator 在课程中的位置。
- 用四个软硬件因素分析一个程序为什么快或慢。
- 说出课程作业 40%、随堂小测 10%、期末考试 50% 的考核构成，以及 coursework 建立在实验练习之上这一复习要点。

## 2. 知识点详解

### 2.1 课程定位：从"会用"到"造得出"（What This Module Is About）

大白话：别的课教你怎么"开车"——写程序、建数据库、做软件工程，还教你怎样开得更快更安全；这门课教你怎么"造车"，甚至怎么造造车用的零件。

严谨说法（课件 Summary of Content 与 Education Aims）：本模块让你建立对计算机基本体系结构（fundamental architecture）的理解，介绍简单的数字逻辑构件（building blocks of digital logic）如何以不同方式组合成一台完整的计算机；展示现代计算机系统如何由一层层功能层（layers of functionality）构成，上层建立并抽象（abstract）下层；说明在这个语境下硬件与软件常常是等价的；并让你体会各种高级编程操作背后典型的硬件机制，以及传统存储程序数字计算机（stored-program digital computer）实现过程中关键的概念步骤。

三个关键词：抽象（abstraction，上层只用下层接口）、层次（hierarchy，每层都像一台虚拟计算机）、等价（equivalence，同一功能可用硬件或软件实现）。

课程范围：10 学分（10-credit），自底向上（bottom-up）。起点是门级逻辑（gate logic），课件用二进制串 `1101010101010110` 代表这一层；然后学怎样造出简单的计算器件、怎样把它们连起来，一路向上到高级系统。编译器、操作系统、网络、高级语言这些内容在别的课程里教，本模块只简要涉及。

课件列出的学习成果（Learning Outcome）只有三条：理解构成计算部件的数字逻辑基本元件（fundamental digital logic elements）；理解组成计算机系统的主要部件，尤其是硬件；能分析和设计简单的数字系统，把它当作一台计算机器。

教材：主教材是 Nisan 与 Schocken 的 *The Elements of Computing Systems*（MIT Press, 2021），讲课与实验"松散地"跟随该书第 1 至第 8 章；参考书为 Patterson 与 Hennessy 的 *Computer Organization and Design*（MIPS 版），配套网站 nand2tetris.org。复习以课件为准。

### 2.2 计算机系统层次结构（Computer Systems Hierarchy）

大白话：一台计算机像楼房一样叠起来：最底下是晶体管和逻辑门，最上面是你写的 C 或 Java 程序。你在楼上走路，不需要知道楼下的钢筋怎么受力。

课件第 28 页给出的六层从低到高如下：

| 层次 | 名称（English） | 这一层是什么 | 与上一层的衔接 |
| --- | --- | --- | --- |
| Level 0 | 数字逻辑层（Digital logic level） | 门电路、触发器等基本逻辑器件 | 由硬件（hardware）实现 |
| Level 1 | 微体系结构层（Microarchitecture level） | 用数据通路、寄存器、ALU 实现指令 | 硬件实现，支撑 Level 2 |
| Level 2 | 指令集体系结构层（Instruction set architecture level） | 机器指令集，即机器语言 | 由微程序（microprogram）解释（interpretation），或由硬件直接执行（direct execution） |
| Level 3 | 操作系统机器层（Operating system machine level） | 系统调用、文件、内存、设备管理 | 由操作系统部分解释（partial interpretation） |
| Level 4 | 汇编语言层（Assembly language level） | 符号化的机器指令，如 MIPS 汇编 | 由汇编器翻译（translation, assembler） |
| Level 5 | 问题导向语言层（Problem-oriented language level） | C、Java 等高级语言 | 由编译器翻译（translation, compiler） |

三个要点：

- 每一层只规定"对外提供什么功能"，不规定"内部怎样实现"，所以上层可以完全不管下层的细节，这就是抽象的好处。
- 相邻层的衔接只有两大类：翻译（translation）与解释（interpretation）。翻译是再生成一份更底层的程序或文本，解释是由某个程序直接把上层语句执行掉。
- Level 2 比较特殊：既可以由微程序解释，也可以直接由硬件执行。

操作系统对外提供的系统调用相当于一台更好用的虚拟机器；编译器、汇编器每做一次转换，也等于造出一台更底层的"新机器"。

### 2.3 自底向上的构建路线：从与非门到高级系统（Bottom-Up Construction）

大白话：先学会搭积木（门电路），再用积木搭小装置（组合芯片、时序芯片），再把这些装置拼成 CPU 和内存，最后让软件跑起来。课件第 25 页的图就是这门课的路线图：

```text
applications（应用）            operating system（操作系统）
        \                        /
                 compiler（编译器）
              stack machine（栈机器）
               VM translator（虚拟机翻译器）
                  assembly（汇编语言）
                assembler（汇编器）
             machine language（机器语言）
           computer architecture（计算机体系结构）
            /                                  \
      ALU / CPU                          memory units（存储单元）
      /        \                              /
various          various sequential chips（各种时序芯片）
combinational
chips（各种组合芯片）
      \                                      /
   essential theory: Boolean algebra and gate logic
   （基础理论：布尔代数与门逻辑）
```

课件用三种图例区分模块性质：code（白色圆头框，如 stack machine、assembly、machine language）、software module（灰色直角矩形，如 compiler、VM translator、assembler）、hardware module（灰色圆角矩形，如 computer architecture、ALU/CPU、memory units、各类芯片）。

要点：

- 自底向上的顺序：门级逻辑 `1101010101010110` → 如何造出简单计算设备 → 如何把这些设备连接起来 → 一路到高级系统。
- 本课程真正深入的是图的下半部分：组合芯片、时序芯片、ALU、寄存器、CPU、内存，对应第 2 至第 7 讲的布尔逻辑、布尔运算、时序逻辑与 ALU、布尔代数与卡诺图、进阶运算、时序电路分析（各讲细节详见对应笔记）。
- 图上方的 compiler、VM translator、stack machine、操作系统、应用属于软件层，本课程只作了解，完整内容属于后续的编译原理、操作系统等课程。
- 用来"造硬件"的语言叫硬件描述语言（Hardware Description Language，HDL），本课程用它描述 `And`、`Mux`、`ALU` 这类芯片，并在 HardwareSimulator（硬件模拟器）里仿真、跑测试脚本；机器语言与汇编语言（如 MIPS assembly）是相关但要在后续模块才系统学习的内容。

### 2.4 程序的层次：从高级语言到机器码（Levels of Programming Code）

大白话：人写的话机器听不懂，机器只认 0 和 1，中间要靠"翻译"一步步入 0/1。课件第 27 页用同一段 `swap` 函数展示了三级形态：

| 层级 | 形态 | 课件中的例子 | 由谁生成 |
| --- | --- | --- | --- |
| 高级语言（high-level language） | 接近人类语言 | `temp = v[k]; v[k] = v[k+1]; v[k+1] = temp;` | 程序员编写 |
| 汇编语言（assembly language） | 机器指令的符号表示（symbolic representation） | `multi $2,$5,4`、`lw $15,0($2)`、`jr $31` | 编译器（compiler） |
| 机器语言（machine language） | 机器指令的二进制表示（binary representation） | `0000000010100001...` | 汇编器（assembler） |

五个必须能区分的术语（按课件原文定义）：

- 编译器（compiler）：把高级语言语句翻译成汇编语言语句的程序。
- 汇编语言（assembly language）：机器指令的符号化表示。
- 汇编器（assembler）：把符号形式的指令翻译成二进制版本的程序。
- 机器语言（machine language）：机器指令的二进制表示。
- 指令（instruction）：计算机硬件能理解并执行的命令。

理解要点：编译器与汇编器都是"翻译器（translator）"，只是输入输出层次不同——compiler 把高级语言翻成汇编，assembler 把汇编翻成机器码；硬件真正能执行的只有机器语言中的指令。

### 2.5 从 Hello World 到硬件：一段程序怎样跑起来（What Does It Take to Run a Program）

大白话：编辑器里敲下的 `printf("Hello World!")` 只是文本文件里一堆"死字符"（dead characters），要经过一连串转换变成电信号，屏幕才会亮出字来。课件第 33 页把这条链写得很清楚：

```text
C 源程序（只是一堆死字符）
    |  解析（parsed）
    v
被重新表达为更低层的语言
    |  由编译器完成：把人类友好的东西变成人类不友好的东西
    v
机器级代码（另一个文本文件，内含 machine level code）
    |  由硬件体系结构实现（realised by a hardware architecture）
    v
硬件设备：registers（寄存器）、memory（内存）、ALU
    |  由逻辑门构建
    v
逻辑门（logic gates）
    |  由原始门构建
    v
原始门（primitive gates），例如 NAND
    |  由开关器件构建
    v
开关器件（switching devices），例如 transistors（晶体管）
    |  再往下
    v
物理（Physics）
```

这条链与 2.2 的六层图是同一件事的两种视角：一个强调机器如何分层，一个强调程序如何被翻译、实现到物理层。课件第 32 页还把 C 的 Hello World、晶体管开关构成的与门（AND）电路及真值表 `Y = A·B` 放在同一页，追问"运行 Hello World 时发生了什么、字符怎样出现在屏幕上、按下键盘时又发生了什么"。

### 2.6 理解性能：程序快慢由什么决定（Understanding Performance）

大白话：程序快不快，不能只看 CPU 主频。课件第 34 页把影响性能的因素拆成四块：

| 因素 | 决定什么 |
| --- | --- |
| 算法（algorithm） | 执行多少次 I/O 操作（number of I/O operations executed） |
| 编程语言、编译器、体系结构（programming language, compiler, architecture） | 每次操作需要执行多少条机器指令（number of machine instructions executed per operation） |
| 处理器与存储系统（processor and memory system） | 指令执行得有多快（how fast instructions can be executed） |
| I/O 系统（含操作系统）（I/O system, including OS） | I/O 操作执行得有多快 |

结论：**一个程序的性能取决于硬件与软件两方面因素的综合效果**。优化前要先判断瓶颈在哪一层：瓶颈在 I/O 时换更快的 CPU 几乎没用，算法多做了几个数量级的操作时编译器也救不回来。这也是课程既讲硬件又讲软件的原因。

### 2.7 为什么学这门课：造车与开车（Why CSF）

课件从三个角度回答：

1. 汽车类比：CS 学位的大多数课程教"怎么开车"（Programming、DB、SE 等），以及怎样开得更快、更安全、更高效；这门课讲"车是怎么造出来的"，甚至"造车的零件是怎么造出来的"。不会造车也能开车，但大多数好司机知道车实际上怎样工作。
2. 补回丢失的透明度：很久以前计算机专家都完整理解计算机内部，这种理解今天某种程度上丢失了，计算机对很多计算机专业学生也是黑箱。理解计算机的最好办法就是从零造一台：晶体管（transistors）-> 逻辑门（logic gates）-> 加法器（adders）-> ALU 与寄存器（ALU and Registers）-> CPU。没见过基本元件如何相互作用，会留下不踏实感。
3. 实际收益：能写出更快、更小的程序；能在"性能与相对开销（relative cost）"之间做合适的编程取舍；为编程、编译器、操作系统等后续课程做好准备。

### 2.8 课程安排与考核（Module Arrangement and Assessment）

- 学分与考核：10 学分（10 credits）；课程作业（Coursework）40% + 随堂小测（In-class Quiz）10% + 期末考试（Exam）50%。coursework 约第 6 周发布、约 1 个月完成，小测约第 8 周，考试 1 小时。
- coursework 用 HardwareSimulator 按要求写程序、用测试脚本检验（只给样例脚本）；可以问调试，但不能问实现或"这样对不对"。
- 实验要独立完成（coursework 题目通常建立在 lab 练习之上）；Moodle 是正式信息渠道，不提供录播。
- 教学计划（provisional 2026-2027）：第 1 周 Overview、2 Boolean Logic、3 Boolean Arithmetic、4 Sequential Logic and ALU、5 Boolean Algebra and K-Map、6 Sequential Circuit Analysis、7 Sequential Circuit Design、8 Von Neumann Architecture、9 至 10 Memory Hierarchy、11 Revision；该页标注暂定，实际以 Moodle 为准。

## 3. 本节小结

- 本课程是 10 学分、自底向上（bottom-up）的课：从门级逻辑出发，一路造到能跑程序的整机。
- 核心思想是抽象（abstraction）与层次（hierarchy）：每层只依赖下层接口、隐藏下层实现，每层都可视为一台虚拟计算机。
- 计算机系统层次结构共六级：Level 0 数字逻辑层、Level 1 微体系结构层、Level 2 指令集体系结构层、Level 3 操作系统机器层、Level 4 汇编语言层、Level 5 问题导向语言层。
- 层间衔接分两类：编译器与汇编器做翻译（translation），操作系统与微程序做解释（interpretation），指令集层也可以由硬件直接执行。
- 程序从高级语言到物理层的链条：C 源码 → 编译器 → 汇编 → 汇编器 → 机器码 → 硬件（寄存器、内存、ALU）→ 逻辑门 → NAND → 晶体管 → 物理。
- Nand2Tetris 栈从下到上大致是：布尔代数与门逻辑 → 组合芯片 → 时序芯片 → ALU/CPU 与存储单元 → 计算机体系结构 → 机器语言 → 汇编器 → 汇编 → VM 翻译器 → 栈机器 → 编译器 → 应用与操作系统。
- 本课程用 HDL 描述芯片、用 HardwareSimulator 仿真；机器语言与 MIPS 汇编在后续模块系统学习。
- 一个程序的性能由算法、语言/编译器/体系结构、处理器与存储系统、I/O 系统（含 OS）共同决定。
- 学这门课的价值：把计算机从黑箱变透明，写出更快更小的程序，在性能与开销之间做权衡，并为后续课程打基础。
- 考核为 coursework 40%、quiz 10%、exam 50%；coursework 以实验练习为基础，实验须独立完成。

## 4. 易错点与复习提示

- 翻译与解释不要混：编译器、汇编器做翻译（translation），会生成更低层的程序或文件；操作系统做部分解释（partial interpretation），微程序做解释；指令集层也可以直接由硬件执行（direct execution）。
- 编译器与汇编器不要混：compiler 是"高级语言 → 汇编语言"，assembler 是"汇编语言 → 二进制机器码"，两者输入输出层次各差一级。
- 层次高低方向不要弄反：Level 0 是最低层（数字逻辑），Level 5 是最高层（高级语言）；层数低只表示接近物理，不表示不重要。
- "硬件与软件等价"不是"硬件等于软件"，而是同一功能两种实现方式都可行，选择取决于速度、成本与灵活性。
- HDL 不是普通编程语言：它描述电路结构与连接（如 `And`、`Mux`、`ALU` 芯片），要用 HardwareSimulator 和测试脚本验证，不能按 C 语言思维写。
- 性能不是只看主频：指令条数（受算法、语言、编译器、体系结构影响）、处理器与存储系统、I/O 与操作系统都会影响最终快慢，答题要四个因素一起说。
- 两张图不要混淆：一张是计算机系统层次结构（整机六层，第 28 页），另一张是编程代码层次（高级语言、汇编、机器码，第 27 页）；教学计划（第 30 页）标注 provisional（暂定），实际以 Moodle 为准。

## 5. 关键术语中英对照

| 中文 | English | 简要说明 |
| --- | --- | --- |
| 抽象 | abstraction | 上层只用下层接口，隐藏下层实现细节 |
| 层次 / 分层 | hierarchy / layers | 计算机系统由多层功能层叠成 |
| 数字逻辑层 | digital logic level | 最低层，由门电路与触发器构成 |
| 微体系结构层 | microarchitecture level | 用寄存器、ALU、数据通路实现指令 |
| 指令集体系结构层 | instruction set architecture level | 机器指令集所在层，可被微程序解释或直接执行 |
| 操作系统机器层 | operating system machine level | 操作系统提供的系统调用与资源管理 |
| 汇编语言层 | assembly language level | 符号化的机器指令 |
| 问题导向语言层 | problem-oriented language level | C、Java 等高级语言所在层 |
| 翻译 / 解释 | translation / interpretation | 前者生成更低层程序，后者直接执行上层语句 |
| 晶体管 | transistor | 最底层的开关器件 |
| 逻辑门 / 与非门 | logic gate / NAND gate | 由晶体管构成，NAND 是课程默认的原始门 |
| 组合芯片 / 时序芯片 | combinational chip / sequential chip | 前者输出只看当前输入，后者还与历史状态有关 |
| 硬件描述语言 | Hardware Description Language, HDL | 用于描述和构造芯片的语言 |
| 硬件模拟器 | HardwareSimulator | nand2tetris 的电路仿真与测试工具 |
| 编译器 | compiler | 把高级语言翻译成汇编语言的程序 |
| 汇编器 | assembler | 把汇编语言翻译成机器码的程序 |
| 机器语言 / 指令 | machine language / instruction | 指令的二进制表示；硬件能理解并执行的命令 |
| 性能 | performance | 程序快慢，受软硬件多方面因素影响 |

## 6. 习题

### 6.1 概念题

1. 用一两句话说明本课程"自底向上（bottom-up）"的含义，并指出这条路线的起点与终点，以及为什么编译器、操作系统、网络等内容只作简要介绍。
2. 分别用一句话定义编译器（compiler）、汇编器（assembler）、汇编语言（assembly language）、机器语言（machine language）、指令（instruction），并说明"编译"与"汇编"这两步的输入输出层次差别。
3. 课件说硬件与软件"常常是等价的（often equivalent）"。请准确解释这句话的含义（它不意味着什么），并举出课件中支持这一说法的例子。
4. 写出本课程的三个学习成果（Learning Outcome），并各用一句你自己的话解释它要求你具备什么能力。

### 6.2 计算与推导题

1. 将课件第 28 页的六个层次从低到高排序，并为每一对相邻层次标注转换方式：翻译（translation）、解释（interpretation）或直接执行（direct execution）。
2. 课件用 `1101010101010110` 代表门级逻辑这一层。请把这个二进制串转成十六进制和十进制，并说明它与"Level 0 数字逻辑层"的关系。
3. 课件第 27 页的 C 函数 `swap` 编译后得到 7 条 MIPS 指令：`multi`、`add`、`lw`、`lw`、`sw`、`sw`、`jr`。假设每条指令平均需要 2 个时钟周期（CPI = 2），时钟频率为 1 GHz，估算执行一次 `swap` 需要多少时间；若时钟频率提高到 3 GHz 呢？
4. 某程序负责大量 I/O：共执行 10^6 次 I/O 操作，为保证每次 I/O 正确，前后平均需要执行 500 条机器指令；处理器平均 CPI = 2，主频 1 GHz；I/O 系统每次操作还要额外花 100 ns。忽略并行与等待，求该程序的纯 CPU 执行时间和总执行时间，并指出哪一部分是主要的性能瓶颈。

### 6.3 综合应用题

1. 以课件里的 Hello World 程序为例，把"运行程序 → 屏幕上出现文字"的过程按层次拆成至少六个环节，并指出每个环节大致属于硬件还是软件、位于哪个层次。
2. 课件第 25 页的 Nand2Tetris 栈包含以下框（从下到上大致为）：essential theory（Boolean algebra and gate logic）、various combinational chips、various sequential chips、ALU/CPU、memory units、computer architecture、machine language、assembly、assembler、VM translator、stack machine、compiler，最上方还有 applications 与 operating system。请把这 14 个框从低到高排序，并按图例把它们分成 code、software module、hardware module 三类（并说明 essential theory 属于哪一类）。
3. 用"开车与造车"的类比回答：(a) 本课程与 Programming、DB、SE 等课程是什么关系；(b) 为什么理解底层能让程序更快、更省；(c) 结合理解性能的四个因素，说明一个程序员在算法、语言/编译器、处理器与存储、I/O 与操作系统这四个层面分别能做什么优化。

## 7. 参考答案

### 6.1 概念题答案

1. 自底向上指从最底层的门级逻辑（gate logic）开始，先造出简单计算器件，再把这些器件连成更大模块，逐层向上直到完整计算机与高级系统。起点是门级逻辑，终点是能运行高级语言程序的高层系统（课件图中到 applications 与操作系统为止）。编译器、OS、网络和高级语言各有专门课程，本模块只关心"硬件如何被搭起来"以及它们位于哪一层，所以只简要涉及。
2. 编译器是把高级语言语句翻译成汇编语言语句的程序；汇编器是把符号形式的指令翻译成二进制版本的程序；汇编语言是机器指令的符号化表示；机器语言是机器指令的二进制表示；指令是计算机硬件能理解并执行的命令。编译的输入是高级语言、输出是汇编；汇编的输入是汇编、输出是二进制机器码，二者各降一层。
3. 含义是：同一个功能既可以用硬件电路实现，也可以用软件程序实现，二者能完成同样的计算，选择取决于速度、成本、灵活性等权衡；它并不意味着硬件和软件没有区别、或硬件可以直接运行高级语言。课件把一段 C 的 Hello World 与一个由晶体管开关构成的与门电路及其真值表 `Y = A·B` 放在同一页，说明同一类逻辑功能在不同层次上可以用不同方式实现。
4. 三条：理解构成计算部件的数字逻辑基本元件；理解组成计算机系统的主要部件（尤其是硬件）；能分析和设计简单的数字系统。对应能力是：认识门与触发器这类基础元件；说清 CPU、内存、寄存器等部件如何组成整机；能把一个小型数字系统（如若干芯片组合）设计并验证出来。

### 6.2 计算与推导题答案

1. 从低到高：Level 0 数字逻辑层 → Level 1 微体系结构层 → Level 2 指令集体系结构层 → Level 3 操作系统机器层 → Level 4 汇编语言层 → Level 5 问题导向语言层。相邻层转换方式：Level 0 到 Level 1 由硬件实现；Level 1 到 Level 2 由微程序解释或直接执行；Level 2 到 Level 3 由操作系统部分解释；Level 3 到 Level 4 由汇编器翻译；Level 4 到 Level 5 由编译器翻译。
2. 先按每四位一组：`1101 0101 0101 0110`，即十六进制 `0xD556`；按权展开得 `13×4096 + 5×256 + 5×16 + 6 = 53248 + 1280 + 80 + 6 = 54614`，所以十进制为 54614。它只是课件用来示意"门级逻辑处理的是 0/1 电平"的一个二进制串，本身不代表某个特定芯片的输出；Level 0 层处理的就是这种逐位的 0/1 信号，往上才逐步组合成加法、指令等有意义的功能。
3. 7 条指令 × 2 个周期 = 14 个时钟周期。1 GHz 时每周期 1 ns，故约 14 ns；3 GHz 时每周期约 0.333 ns，故约 4.7 ns。这只是忽略访存延迟等开销的估算；`lw`、`sw` 访问内存通常更慢，实际时间会更长。
4. 指令总数 = 10^6 × 500 = 5×10^8 条；总周期数 = 5×10^8 × 2 = 10^9 个周期；1 GHz 下纯 CPU 时间 = 1 s。I/O 额外时间 = 10^6 × 100 ns = 0.1 s。总时间约 1.1 s。纯 CPU 部分占约 91%，是主要瓶颈；若要加速，应优先优化指令条数或 CPI（算法、编译器、处理器），而不是只改进 I/O。

### 6.3 综合应用题答案

1. 可拆成六个环节：(1) 源文件中的 C 代码由编译器翻译成汇编语言，属于软件层，对应问题导向语言层到汇编语言层的翻译；(2) 汇编器把汇编翻译成二进制机器码，属于软件层，对应汇编语言层到机器语言（指令集层）的翻译；(3) 操作系统把程序装入内存并建立运行环境，属于软件层，对应操作系统机器层；(4) 处理器按机器指令驱动寄存器、ALU、内存等硬件设备完成计算与字符串处理，属于硬件层，对应微体系结构层与指令集层；(5) 字符数据经 I/O 系统送到显示设备并刷新屏幕，属于 I/O 系统与操作系统协作；(6) 最底层所有电信号都由逻辑门、NAND、晶体管等物理器件实现，对应数字逻辑层与更低的物理层。要点是：越往上越接近人的写法，越往下越接近电信号，中间靠翻译与解释衔接。
2. 从低到高（同一层并列）：essential theory（布尔代数与门逻辑）→ various combinational chips 与 various sequential chips → ALU/CPU 与 memory units → computer architecture → machine language → assembler → assembly → VM translator → stack machine → compiler → applications 与 operating system。按图例分类：code（白色圆头框）为 machine language、assembly、stack machine、applications、operating system；software module（灰色直角矩形）为 assembler、VM translator、compiler；hardware module（灰色圆角矩形）为 various combinational chips、various sequential chips、ALU/CPU、memory units、computer architecture；essential theory 位于最底部，是纯文字的理论基础，不属于三类模块框。
3. (a) 其他课程教"怎么开车"——用高级语言编程、建数据库、做软件工程，关注更快更安全更高效；本课程教"车怎么造"，即底层硬件与系统如何搭起来。二者互补：会造车不替代会开车，但懂底层能让编程选择更有依据。(b) 因为知道指令怎样被编译、数据怎样在存储层次中流动，程序员才能选合适的数据结构、减少访存、避免让编译器无法优化的写法，从而得到更快更小的程序；课件也强调这有助于在性能与相对开销之间做权衡。(c) 算法层：减少操作次数与 I/O 次数；语言/编译器层：选择合适语言与编译选项、写出利于优化的代码；处理器与存储层：理解指令级性能与存储层次，选择合适的数据布局与访问模式；I/O 与操作系统层：减少 I/O 次数、使用缓冲与批量传输，避免频繁系统调用带来的开销。
