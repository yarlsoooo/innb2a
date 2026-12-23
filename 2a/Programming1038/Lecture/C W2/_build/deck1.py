# -*- coding: utf-8 -*-
"""L02-1 Write a C Program —— 逐页中文译稿数据"""

DECK = {
    "code": "L02-1",
    "en": "Write a C Program",
    "cn": "编写 C 程序",
    "lecturer": "Nazia Anwar",
    "course": "COMP1038 程序设计与算法 · 2026 秋季",
    "total": 24,
    "slides": [
        {
            "n": 2,
            "en": "Learning objectives",
            "cn": "学习目标",
            "blocks": [
                {"k": "p", "t": "学完本讲，你将能够："},
                {"k": "num", "t": [
                    ("编写 C 程序", "结构、函数、变量、输入与输出"),
                    ("编译并运行它", "用 gcc 把源代码变成可执行程序"),
                    ("践行规范编程", "养成在缺陷发生之前就拦住它的习惯"),
                ]},
            ],
        },
        {
            "n": 3,
            "en": "Every C program has a main function",
            "cn": "每个 C 程序都有一个 main 函数",
            "blocks": [
                {"k": "three", "t": [
                    ("1　函数", "一个程序由一个或多个函数组成。"),
                    ("2　main 是起点", "执行总是从 main 函数开始。"),
                    ("3　返回类型", "int 表示 main 结束时交回一个整数。"),
                ]},
                {"k": "note", "t": "提示：请写 int main(void)（不要写 void main，后者不符合 C 标准）。"},
            ],
        },
        {
            "n": 4,
            "en": "Anatomy of a C program",
            "cn": "C 程序的结构剖析",
            "blocks": [
                {"k": "code", "t": """/* example.c */
#include <stdio.h>

int main(void)
{
    int number = 0;

    printf("Current: %d\\n", number);
    printf("Enter a number: ");
    scanf("%d", &number);
    printf("You entered: %d\\n", number);

    return 0;
}"""},
                {"k": "table", "w": [8, 34, 42], "head": ["序号", "代码", "作用"], "rows": [
                    ["1", "#include <stdio.h>", "加载体提供 printf 与 scanf 的库"],
                    ["2", "int main(void)", "入口点：程序从这里开始"],
                    ["3", "{ }", "花括号标记函数体（代码块）"],
                    ["4", "int number = 0;", "声明并初始化一个变量"],
                    ["5", "return 0;", "0 告诉系统：程序成功结束"],
                ]},
            ],
        },
        {
            "n": 5,
            "en": "Return value: 0 means success",
            "cn": "返回值：0 表示成功",
            "blocks": [
                {"k": "two", "w": [50, 50], "left": [
                    ("return 0;", "程序正常结束，shell 收到 0。"),
                ], "right": [
                    ("return 1; 或 exit(1);", "出了某种问题，shell 收到非零错误码。"),
                ]},
                {"k": "p", "t": "return 只离开当前函数；exit() 则立即结束整个程序。"},
            ],
        },
        {
            "n": 6,
            "en": "A program can have many functions",
            "cn": "一个程序可以有多个函数",
            "blocks": [
                {"k": "code", "t": """/* functions.c */
#include <stdio.h>

void myPrint(void);
int  myReturn(void);

int main(void)
{
    myPrint();
    int number = myReturn();
    printf("Number: %d\\n", number);
    return 0;
}

void myPrint(void) { printf("Hello!\\n"); }
int  myReturn(void) { return 5; }"""},
                {"k": "code_small", "t": """$ ./functions
Hello!
Number: 5"""},
                {"k": "note", "t": "void 与 int 的区别：void 不返回任何值；int 向调用者返回一个整数。"},
            ],
        },
        {
            "n": 7,
            "en": "Libraries: declare what you need",
            "cn": "库：用到什么就声明什么",
            "blocks": [
                {"k": "table", "w": [24, 60], "head": ["头文件", "提供的能力"], "rows": [
                    ["stdio.h", "printf、scanf：输入与输出"],
                    ["math.h", "sqrt、pow、sin：数学函数"],
                    ["limits.h", "INT_MAX、CHAR_MAX：各类型的极值"],
                    ["stdlib.h", "exit、rand、atoi：通用工具"],
                ]},
                {"k": "note", "t": "规则：程序里用到了谁，就包含谁的头文件。"},
            ],
        },
        {
            "n": 8,
            "en": "Variables: declare, then initialise",
            "cn": "变量：先声明，再初始化",
            "blocks": [
                {"k": "code", "t": """int number = 0;   /* 正确 */
int counter;      /* 垃圾值 */"""},
                {"k": "num", "t": [
                    ("先声明再使用", "先告诉编译器它的名字和类型。"),
                    ("给它一个起始值", "未初始化的变量里存放的是不可预测的值。"),
                ]},
                {"k": "code", "t": """int a = 10;
printf("%d", a);   /* 10 */

int b;
printf("%d", b);   /* ??? 结果不确定 */"""},
            ],
        },
        {
            "n": 9,
            "en": "Input with scanf",
            "cn": "用 scanf 输入",
            "blocks": [
                {"k": "code", "t": """scanf("%d", &number);"""},
                {"k": "bullets", "t": [
                    "从键盘（stdin）读取。",
                    "用户键入的值被存入该变量。",
                ]},
                {"k": "table", "w": [40, 46], "head": ["拆解这次调用", "含义"], "rows": [
                    ["\"%d\"", "期望读入一个 int"],
                    ["&number", "把值存到这个地址"],
                ]},
                {"k": "note", "t": "漏掉 & 会怎样？程序崩溃或行为异常。"},
            ],
        },
        {
            "n": 10,
            "en": "Output with printf",
            "cn": "用 printf 输出",
            "blocks": [
                {"k": "table", "w": [16, 26, 24, 34], "head": ["代码", "类型", "示例", "为什么重要"], "rows": [
                    ["%d", "int", "42", "printf 把数据格式化后送到屏幕，"],
                    ["%f", "float / double", "3.140000", "格式说明符必须与变量类型匹配。"],
                    ["%.2f", "保留 2 位小数", "3.14", ""],
                    ["%c", "单个字符", "A", ""],
                    ["%s", "字符串", "Hello", ""],
                ]},
            ],
        },
        {
            "n": 11,
            "en": "Useful escape sequences",
            "cn": "常用转义序列",
            "blocks": [
                {"k": "table", "w": [18, 66], "head": ["序列", "含义"], "rows": [
                    ["\\n", "换行：移到下一行行首"],
                    ["\\t", "制表：跳到下一个制表位"],
                    ["\\a", "警报：发出一声提示音"],
                    ["\\\\", "输出一个反斜杠"],
                    ["\\\"", "输出一个双引号"],
                ]},
            ],
        },
        {
            "n": 12,
            "en": "Same data, different specifier",
            "cn": "同样的数据，不同的格式说明符",
            "blocks": [
                {"k": "code", "t": """printf("%c", 'A');   /* 输出 A  */
printf("%d", 'A');   /* 输出 65 */"""},
                {"k": "p", "t": "核心观念：同一串二进制位，由格式说明符决定它被显示成什么。%c 显示为字符 A，%d 显示为 65。"},
            ],
        },
        {
            "n": 13,
            "en": "Comments explain your intent",
            "cn": "注释用来解释你的意图",
            "blocks": [
                {"k": "code", "t": """/* 块注释：可以跨越多行 */
int i = 10 % 3;   /* 余数是 1 */

/* 单行注释 */
return 0;"""},
                {"k": "table", "w": [30, 54], "head": ["写法", "用途"], "rows": [
                    ["/* ... */", "多行"],
                    ["// ...", "单行"],
                ]},
                {"k": "note", "t": "好的注释说明这段代码为什么存在，而不是逐个符号复述它做了什么。"},
            ],
        },
        {
            "n": 14,
            "en": "Compile: from source code to program",
            "cn": "编译：从源代码到程序",
            "blocks": [
                {"k": "flow", "t": ["intro.c", "源代码", "→", "gcc", "编译 + 链接", "→", "intro", "可执行文件"]},
                {"k": "code", "t": """gcc intro.c -o intro"""},
                {"k": "note", "t": "-o intro 指定输出文件名。省略它，你会得到一个名为 a.out 的文件。"},
            ],
        },
        {
            "n": 15,
            "en": "Run it: Windows vs Linux",
            "cn": "运行：Windows 与 Linux 的差别",
            "blocks": [
                {"k": "code", "t": """Windows 命令提示符              Linux 终端
> gcc intro.c -o intro           $ gcc intro.c -o intro
> intro                          $ ./intro
Hello World!!                    Hello World!!"""},
                {"k": "table", "w": [28, 56], "head": ["Windows", "Linux"], "rows": [
                    ["直接输入 intro 即可", "./intro，其中 ./ 表示“当前文件夹”"],
                ]},
            ],
        },
        {
            "n": 16,
            "en": "Example 1: add two numbers",
            "cn": "例 1：两数相加",
            "blocks": [
                {"k": "code", "t": """/* sum.c */
#include <stdio.h>

int main(void)
{
    int integer1 = 0;
    int integer2 = 0;
    int sum = 0;

    printf("Enter first integer\\n");
    scanf("%d", &integer1);
    printf("Enter second integer\\n");
    scanf("%d", &integer2);

    sum = integer1 + integer2;
    printf("Sum is %d\\n", sum);

    return 0;
}"""},
                {"k": "three", "t": [
                    ("输入", "读入两个数"),
                    ("处理", "把它们相加"),
                    ("输出", "显示和"),
                ]},
            ],
        },
        {
            "n": 17,
            "en": "Example 2: right-angled triangle?",
            "cn": "例 2：是否为直角三角形",
            "blocks": [
                {"k": "code", "t": """/* triangle.c（节选） */
scanf("%d", &x);
if (x < 1) { printf("Invalid\\n"); exit(1); }
/* 对 y 和 z 做同样的检查 */

int lhs = x * x + y * y;
int rhs = z * z;

if (lhs == rhs)
    printf("Right angled\\n");"""},
                {"k": "bullets", "t": [
                    "先校验每条边：边长必须为正，否则退出。",
                    "判定依据：a² + b² = c²。",
                ]},
            ],
        },
        {
            "n": 18,
            "en": "Style: make your intent clear",
            "cn": "风格：让意图一目了然",
            "blocks": [
                {"k": "code", "t": """/* 意图不清 */                 /* 意图清晰 */
switch (value) {               switch (value) {
    case 1:                        case 1:
        doSomething();                 doSomething();
        /* 没有 break！ */             /* falls through */
    case 2:                        case 2:
        doSomethingElse();             doSomethingElse();
        break;                         break;
}                              }"""},
                {"k": "note", "t": "规则：要么写 break，要么在确实想贯穿（fall through）时写清楚注释。"},
            ],
        },
        {
            "n": 19,
            "en": "A typo: = versus ==",
            "cn": "一个笔误：= 与 ==",
            "blocks": [
                {"k": "code", "t": """/* 有缺陷 */                    /* 正确 */
int a = 0;                          int a = 0;
if (a = 1)   /* 赋值 */              if (a == 1)  /* 比较 */
    printf("a is NOT zero\\n");         printf("a is NOT zero\\n");"""},
                {"k": "two", "w": [50, 50], "left": [
                    ["= 是赋值", "a 变成 1，条件为真，于是总走这一支。"],
                ], "right": [
                    ["== 是比较", "a 为 0，条件为假，这一支不会执行。"],
                ]},
            ],
        },
        {
            "n": 20,
            "en": "A silent error: int keeps no decimals",
            "cn": "静默错误：int 不保留小数",
            "blocks": [
                {"k": "code", "t": """int    b = 1.25;   /* 实际变成 1 */
double c = 1.25;
printf("%.2f", c + b);   /* 输出 2.25 */"""},
                {"k": "table", "w": [32, 46], "head": ["预期", "实际"], "rows": [
                    ["1.25 + 1.25 = 2.50", "1 + 1.25 = 2.25"],
                ]},
            ],
        },
        {
            "n": 21,
            "en": "A run-time error: out of bounds",
            "cn": "运行时错误：数组越界",
            "blocks": [
                {"k": "code", "t": """int arr[2];
arr[0] = 0;
arr[1] = 1;

for (i = 0; i < 10; i++)
    printf("%d\\n", arr[i]);"""},
                {"k": "bullets", "t": [
                    "数组只有 2 个元素。",
                    "合法下标只有 0 和 1。",
                ]},
                {"k": "note", "t": "C 不检查数组边界，这件事必须由你负责。"},
            ],
        },
        {
            "n": 22,
            "en": "Hygienic coding",
            "cn": "规范编程",
            "blocks": [
                {"k": "table", "w": [33, 33, 33], "head": ["正确", "安全", "可读"], "rows": [
                    ["• 初始化变量\n• 校验输入与输出\n• 校验你的算法", "• 处理错误\n• 显式管理资源\n• 检查数组边界", "• 使用注释\n• 缩进并对齐花括号\n• 让语句保持简单"],
                ]},
            ],
        },
        {
            "n": 23,
            "en": "Your turn: predict the output",
            "cn": "轮到你了：预测输出",
            "blocks": [
                {"k": "ol", "t": [
                    "printf(\"%d\", 'A');",
                    "if (a = 1) ... else ...",
                    "int b = 1.25; double c = 1.25; 求 c + b",
                ]},
            ],
        },
        {
            "n": 24,
            "en": "Recap: you can now",
            "cn": "小结：你现在已经能够……",
            "blocks": [
                {"k": "num", "t": [
                    ("编写 C 程序", "结构、函数、变量、输入与输出"),
                    ("编译并运行", "用 gcc 把源代码变成程序"),
                    ("践行规范编程", "养成在缺陷出现之前就拦住它的习惯"),
                ]},
            ],
        },
    ],
}
