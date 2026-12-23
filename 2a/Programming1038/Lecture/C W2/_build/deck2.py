# -*- coding: utf-8 -*-
"""L02-2 Data Types, Variables and Operators —— 逐页中文译稿数据"""

ROADMAP = {"k": "roadmap", "t": [
    ("1", "变量与数据类型"),
    ("2", "printf()"),
    ("3", "选择语句"),
    ("4", "算术运算符"),
    ("5", "运算符优先级"),
]}

DECK = {
    "code": "L02-2",
    "en": "Data Types, Variables and Operators",
    "cn": "数据类型、变量与运算符",
    "lecturer": "Nazia Anwar",
    "course": "COMP1038 程序设计与算法 · 2026 秋季",
    "total": 41,
    "slides": [
        {
            "n": 2,
            "en": "Learning objectives",
            "cn": "学习目标",
            "blocks": [
                {"k": "p", "t": "学完本讲，你将能够："},
                {"k": "num", "t": [
                    ("声明并初始化变量", "选择合适的数据类型，并能识别溢出"),
                    ("用 printf 格式化输出", "转义序列、格式说明符与精度"),
                    ("在代码中选择分支", "if / else if、?: 运算符与 switch"),
                    ("正确求值表达式", "算术运算、++ / -- 与运算符优先级"),
                ]},
            ],
        },
        {
            "n": 3,
            "en": "Where we are",
            "cn": "本讲路线图",
            "blocks": [ROADMAP],
        },
        {
            "n": 4,
            "en": "Declaring a variable",
            "cn": "声明一个变量",
            "blocks": [
                {"k": "code", "t": """data_type  name_of_variable;

/* 示例 */
int   a;
float b;
int   c, d, e;"""},
                {"k": "table", "w": [26, 52], "head": ["组成", "含义"], "rows": [
                    ["data_type（数据类型）", "它存放哪一类值"],
                    ["name（名字）", "你如何引用它"],
                ]},
            ],
        },
        {
            "n": 5,
            "en": "Naming rules",
            "cn": "命名规则",
            "blocks": [
                {"k": "table", "w": [24, 24, 30], "head": ["合法", "非法", "原因"], "rows": [
                    ["total_score", "2nd_place", "以数字开头"],
                    ["_temp", "my-var", "不允许连字符"],
                    ["Var2", "int", "关键字被保留"],
                    ["var / Var", "my var", "不能有空格"],
                ]},
                {"k": "note", "t": "以字母或下划线 _ 开头，其后可以是字母、数字或下划线。区分大小写。"},
            ],
        },
        {
            "n": 6,
            "en": "Reserved keywords",
            "cn": "保留关键字",
            "blocks": [
                {"k": "kw", "t": [
                    "auto", "break", "case", "char", "const", "continue", "default", "do",
                    "double", "else", "enum", "extern", "float", "for", "goto", "if",
                    "int", "long", "register", "return", "short", "signed", "sizeof", "static",
                    "struct", "switch", "typedef", "union", "unsigned", "void", "volatile", "while",
                ]},
                {"k": "note", "t": "提示：编辑器会给关键字着色。如果你的变量名忽然变了颜色，那它其实是保留字。"},
            ],
        },
        {
            "n": 7,
            "en": "Style: one idea per line",
            "cn": "风格：一行一个概念",
            "blocks": [
                {"k": "code", "t": """/* 避免 */                        /* 推荐 */
int x, y, z;   /* 互不相关 */     int x;      /* 宽 */
int year, month, day;             int y;      /* 高 */

                                  int year;
                                  int month;
                                  int day;"""},
                {"k": "table", "w": [30, 52], "head": ["避免", "推荐"], "rows": [
                    ["把互不相关的变量塞在一行里。", "一行一个，加一句短注释，并按含义分组。"],
                ]},
            ],
        },
        {
            "n": 8,
            "en": "Memory layout",
            "cn": "内存布局",
            "blocks": [
                {"k": "code", "t": """int a = 10;

地址        内容
5000        10
5001         0
5002         0
5003         0
5004        ..."""},
                {"k": "bullets", "t": [
                    "编译器为它预留 4 个字节。",
                    "每个字节都有自己的地址。",
                    "值 10 就存放在那里。",
                ]},
            ],
        },
        {
            "n": 9,
            "en": "Name, value and address",
            "cn": "名字、值与地址",
            "blocks": [
                {"k": "code", "t": """int ID = 2017233;

/* 输出 */
Value:   2017233
Address: 0060FF2C"""},
                {"k": "table", "w": [24, 44], "head": ["表达式", "含义"], "rows": [
                    ["ID", "它的值：2017233"],
                    ["&ID", "ID 的地址"],
                ]},
                {"k": "note", "t": "记住：改变值，地址不变。"},
            ],
        },
        {
            "n": 10,
            "en": "Assigning values",
            "cn": "给变量赋值",
            "blocks": [
                {"k": "table", "w": [34, 46], "head": ["先声明，再赋值", "声明的同时初始化"], "rows": [
                    ["int a;\na = 100;", "int a = 100;"],
                    ["一次赋值多个\nint a = 100, b = 200, c = 300;", "利用前面的值\nint a = 100, b = a + 100, c = b + 100;"],
                ]},
            ],
        },
        {
            "n": 11,
            "en": "Quiz: assignment order",
            "cn": "小测：赋值顺序",
            "blocks": [
                {"k": "code", "t": """/* 版本一 */
a = 100, b = a + 100, c = b + 100;
/* a + b + c = ?  →  100 + 200 + 300 = 600 */

/* 版本二 */
a = 0; b = 0; c = 0;
c = b + 100, b = a + 100, a = 100;
/* a + b + c = ?  →  100 + 100 + 100 = 300 */"""},
                {"k": "note", "t": "为什么？逗号运算符自左向右求值，所以语句的顺序会直接影响结果。"},
            ],
        },
        {
            "n": 12,
            "en": "Data types and their sizes",
            "cn": "数据类型及其大小",
            "blocks": [
                {"k": "table", "w": [14, 12, 34, 26], "head": ["类型", "大小", "存放内容", "典型范围"], "rows": [
                    ["char", "1 字节", "一个字符或很小的整数", "-128 到 127"],
                    ["short", "2 字节", "小整数", "-32768 到 32767"],
                    ["int", "4 字节", "整数", "约 ±21 亿"],
                    ["float", "4 字节", "小数（约 7 位有效数字）", "±3.4e38"],
                    ["double", "8 字节", "小数（约 15 位有效数字）", "±1.7e308"],
                ]},
                {"k": "note", "t": "在你的机器上核实：printf(\"%zu\", sizeof(int));"},
            ],
        },
        {
            "n": 13,
            "en": "Overflow: values wrap around",
            "cn": "溢出：数值回绕",
            "blocks": [
                {"k": "code", "t": """/* overflow.c */
unsigned char a = 250;
for (i = 0; i < 8; i++)
    a = a + 1;

/* 每一步之后 a 的值：
   250 → 251 → 252 → 253 → 254 → 255 → 0 → 1 → 2 */"""},
                {"k": "p", "t": "255 + 1 会回绕成 0。始终核对所选类型的取值范围。"},
                {"k": "note", "t": "为什么要紧？用一个字节存门票计数器，数到 255 之后就不对了。"},
            ],
        },
        {
            "n": 14,
            "en": "limits.h: the limits of each type",
            "cn": "limits.h：各类型的极值",
            "blocks": [
                {"k": "table", "w": [22, 26, 34], "head": ["宏", "值", "含义"], "rows": [
                    ["CHAR_BIT", "8", "一个字节的位数"],
                    ["UCHAR_MAX", "255", "unsigned char 的最大值"],
                    ["SHRT_MAX", "32767", "short 的最大值"],
                    ["INT_MIN", "-2147483648", "int 的最小值"],
                    ["INT_MAX", "2147483647", "int 的最大值"],
                    ["UINT_MAX", "4294967295", "unsigned int 的最大值"],
                ]},
                {"k": "src", "t": "来源：C 标准库 <limits.h>"},
            ],
        },
        {
            "n": 15,
            "en": "Where we are",
            "cn": "本讲路线图",
            "blocks": [ROADMAP],
        },
        {
            "n": 16,
            "en": "printf: escape sequences",
            "cn": "printf：转义序列",
            "blocks": [
                {"k": "table", "w": [16, 62], "head": ["序列", "动作"], "rows": [
                    ["\\a", "发出一声提示音"],
                    ["\\b", "删除上一个字符（退格）"],
                    ["\\n", "移到下一行行首"],
                    ["\\r", "移到当前行行首"],
                    ["\\t", "移到下一个制表位"],
                    ["\\\\", "显示一个反斜杠"],
                    ["\\\"", "显示一个双引号"],
                ]},
            ],
        },
        {
            "n": 17,
            "en": "printf: conversion specifiers",
            "cn": "printf：转换说明符",
            "blocks": [
                {"k": "table", "w": [22, 56], "head": ["说明符", "显示内容"], "rows": [
                    ["%c", "单个字符"],
                    ["%d　%i", "有符号整数"],
                    ["%u", "无符号整数"],
                    ["%f", "小数（默认 6 位）"],
                    ["%e", "科学计数法，如 1.2e+03"],
                    ["%s", "字符串"],
                    ["%p", "内存地址"],
                    ["%x", "十六进制"],
                    ["%%", "百分号 % 字符本身"],
                ]},
            ],
        },
        {
            "n": 18,
            "en": "printf: precision and width",
            "cn": "printf：精度与宽度",
            "blocks": [
                {"k": "code", "t": """float a = 1.2365;
printf("%f\\n",   a);   /* 1.236500 */
printf("%.2f\\n", a);   /* 1.24     */"""},
                {"k": "table", "w": [24, 50], "head": ["格式", "对 1.23456789 的输出"], "rows": [
                    ["%.4f", "1.2346"],
                    ["%.0f", "1"],
                    ["%11.4f", "　　　1.2346（总宽 11）"],
                ]},
            ],
        },
        {
            "n": 19,
            "en": "Where we are",
            "cn": "本讲路线图",
            "blocks": [ROADMAP],
        },
        {
            "n": 20,
            "en": "Three ways to choose in C",
            "cn": "C 中做选择的三种方式",
            "blocks": [
                {"k": "three", "t": [
                    ("1　if / else", "按顺序测试条件"),
                    ("2　?:", "一行内选定一个值"),
                    ("3　switch", "匹配某一个精确值"),
                ]},
                {"k": "code", "t": """if (...) ... else ...        x = c ? a : b;        switch (v) { case 1: ... }"""},
            ],
        },
        {
            "n": 21,
            "en": "if, else if, else",
            "cn": "if、else if、else",
            "blocks": [
                {"k": "code", "t": """/* 语法 */                     /* 示例 */
if (exp1)                      a = 2;
    statement1;                if (a > 3)
else if (exp2)                     printf("more than 3\\n");
    statement2;                else if (a > 2)
else                               printf("more than 2\\n");
    statement3;                else
                                   printf("equals 2\\n");"""},
                {"k": "p", "t": "a = 2 时的输出：equals 2"},
                {"k": "note", "t": "追踪：2 > 3 为假，2 > 2 为假，所以执行 else 分支。"},
            ],
        },
        {
            "n": 22,
            "en": "Conditions: true or false",
            "cn": "条件：真与假",
            "blocks": [
                {"k": "table", "w": [18, 30, 30], "head": ["运算符", "含义", "示例"], "rows": [
                    ["==", "等于", "x == y"],
                    ["!=", "不等于", "x != y"],
                    [">", "大于", "x > y"],
                    ["<", "小于", "x < y"],
                    [">=", "大于或等于", "x >= y"],
                    ["<=", "小于或等于", "x <= y"],
                ]},
                {"k": "note", "t": "0 为假，任何非零值都为真。小心：= 是赋值，== 是比较。"},
            ],
        },
        {
            "n": 23,
            "en": "Example: typhoon classifier (version 1)",
            "cn": "例：台风分级器（版本 1）",
            "blocks": [
                {"k": "code", "t": """/* typhoon.c（节选） */
scanf("%d", &wind);
if (wind < 0) {
    printf("Impossible\\n"); exit(1);
}
if (wind < 63) {
    printf("Tropical Depression\\n"); exit(0);
}
if (wind < 119) {
    printf("Tropical Storm\\n"); exit(0);
}
if (wind < 241) {
    printf("Typhoon\\n"); exit(0);
}
printf("Super Typhoon\\n");"""},
                {"k": "table", "w": [34, 34], "head": ["风速（km/h）", "级别"], "rows": [
                    ["< 0", "无效"],
                    ["< 63", "热带低压 Tropical Depression"],
                    ["< 119", "热带风暴 Tropical Storm"],
                    ["< 241", "台风 Typhoon"],
                    ["≥ 241", "超强台风 Super"],
                ]},
                {"k": "src", "t": "exit(1) = 出错；exit(0) = 正常"},
            ],
        },
        {
            "n": 24,
            "en": "Typhoon classifier (version 2): else if",
            "cn": "台风分级器（版本 2）：else if",
            "blocks": [
                {"k": "code", "t": """/* typhoon2.c */
if (wind < 0)
    printf("Impossible wind speed\\n");
else if (wind < 63)
    printf("Tropical Depression\\n");
else if (wind < 119)
    printf("Tropical Storm\\n");
else if (wind < 241)
    printf("Typhoon\\n");
else
    printf("Super Typhoon\\n");"""},
                {"k": "bullets", "t": [
                    "为何更好？每个条件只有在前一个不成立时才会被测试。",
                ]},
                {"k": "note", "t": "提示：把各项检查按合理的顺序排列。"},
            ],
        },
        {
            "n": 25,
            "en": "The conditional operator ?:",
            "cn": "条件运算符 ?:",
            "blocks": [
                {"k": "code", "t": """condition ? value_if_true : value_if_false

int pass = (grade >= 60) ? 1 : 0;"""},
                {"k": "code", "t": """/* 等价于 */
if (grade >= 60) pass = 1;
else             pass = 0;"""},
                {"k": "three", "t": [
                    ("第 1 个运算对象", "条件"),
                    ("第 2 个运算对象", "为真时的值"),
                    ("第 3 个运算对象", "为假时的值"),
                ]},
            ],
        },
        {
            "n": 26,
            "en": "Same task, two styles",
            "cn": "同一任务，两种写法",
            "blocks": [
                {"k": "code", "t": """/* if-else */                /* 条件运算符 */
if (A > B)                    C = (A > B)
    C = A - B;                      ? A - B
else                                : B - A;
    C = B - A;"""},
                {"k": "note", "t": "清晰优先：挑选读者能最快看懂的那种写法。"},
            ],
        },
        {
            "n": 27,
            "en": "switch-case",
            "cn": "switch-case",
            "blocks": [
                {"k": "code", "t": """switch (expression) {
    case constant1:
        statement(s);
        break;
    case constant2:
        statement(s);
        break;
    default:
        statement(s);
}"""},
                {"k": "table", "w": [24, 54], "head": ["组成部分", "作用"], "rows": [
                    ["case", "一个可能的精确取值"],
                    ["break", "离开 switch"],
                    ["default", "所有 case 都不匹配时执行"],
                ]},
            ],
        },
        {
            "n": 28,
            "en": "switch example: grades",
            "cn": "switch 示例：成绩等级",
            "blocks": [
                {"k": "code", "t": """/* grades.c */
switch (grade) {
    case 'A':
        printf("Excellent!\\n"); break;
    case 'B':
    case 'C':
        printf("Well done\\n");   break;
    case 'D':
        printf("You passed\\n");  break;
    case 'F':
        printf("Try again\\n");   break;
    default:
        printf("Invalid\\n");
}"""},
                {"k": "table", "w": [22, 50], "head": ["grade", "输出"], "rows": [
                    ["'A'", "Excellent!"],
                    ["'B'、'C'", "Well done"],
                    ["'D'", "You passed"],
                    ["'F'", "Try again"],
                    ["其他", "Invalid"],
                ]},
            ],
        },
        {
            "n": 29,
            "en": "Where we are",
            "cn": "本讲路线图",
            "blocks": [ROADMAP],
        },
        {
            "n": 30,
            "en": "Arithmetic operators",
            "cn": "算术运算符",
            "blocks": [
                {"k": "code", "t": """int A = 10, B = 20;"""},
                {"k": "table", "w": [18, 34, 30], "head": ["运算符", "说明", "示例"], "rows": [
                    ["+", "加", "A + B = 30"],
                    ["-", "减", "A - B = -10"],
                    ["*", "乘", "A * B = 200"],
                    ["/", "除", "B / A = 2"],
                    ["%", "取余", "B % A = 0"],
                ]},
                {"k": "src", "t": "来源：tutorialspoint.com/cprogramming/c_operators.htm"},
            ],
        },
        {
            "n": 31,
            "en": "Assignment operators",
            "cn": "赋值运算符",
            "blocks": [
                {"k": "table", "w": [18, 22, 26, 22], "head": ["运算符", "示例", "等价于", "结果"], "rows": [
                    ["+=", "c += 7", "c = c + 7", "c = 10"],
                    ["-=", "d -= 4", "d = d - 4", "d = 1"],
                    ["*=", "e *= 5", "e = e * 5", "e = 20"],
                    ["/=", "f /= 3", "f = f / 3", "f = 2"],
                    ["%=", "g %= 9", "g = g % 9", "g = 3"],
                ]},
            ],
        },
        {
            "n": 32,
            "en": "Increment and decrement",
            "cn": "自增与自减",
            "blocks": [
                {"k": "table", "w": [20, 26, 44], "head": ["运算符", "名称", "含义"], "rows": [
                    ["++a", "前置自增", "先加 1，再使用新值"],
                    ["a++", "后置自增", "先使用当前值，再加 1"],
                    ["--b", "前置自减", "先减 1，再使用新值"],
                    ["b--", "后置自减", "先使用当前值，再减 1"],
                ]},
                {"k": "src", "t": "来源：tutorialspoint.com/cprogramming/c_operators.htm"},
            ],
        },
        {
            "n": 33,
            "en": "Pre vs post: see the difference",
            "cn": "前置与后置：看清差别",
            "blocks": [
                {"k": "two", "w": [50, 50], "left": [
                    ("前置", "int a = 5;\nint b = ++a;"),
                    ("结果", "a = 6，b = 6\na 先变，b 再复制它。"),
                ], "right": [
                    ("后置", "int a = 5;\nint b = a++;"),
                    ("结果", "a = 6，b = 5\nb 先复制旧的 a，然后 a 才变。"),
                ]},
            ],
        },
        {
            "n": 34,
            "en": "Where we are",
            "cn": "本讲路线图",
            "blocks": [ROADMAP],
        },
        {
            "n": 35,
            "en": "Operator precedence",
            "cn": "运算符优先级",
            "blocks": [
                {"k": "table", "w": [14, 44, 26], "head": ["级别", "运算符", "结合方向"], "rows": [
                    ["1（最高）", "( )　[ ]　a++　a--", "自左向右"],
                    ["2", "!　++a　--a　一元 + 和 -", "自右向左"],
                    ["3", "*　/　%", "自左向右"],
                    ["4", "+　-", "自左向右"],
                    ["5", "<　<=　>　>=", "自左向右"],
                    ["6", "==　!=", "自左向右"],
                    ["7", "&&", "自左向右"],
                    ["8", "||", "自左向右"],
                    ["9", "?:", "自右向左"],
                    ["10（最低）", "=　+=　-=　*=　/=　%=", "自右向左"],
                ]},
            ],
        },
        {
            "n": 36,
            "en": "Worked example: evaluating by steps",
            "cn": "示例精讲：逐步求值",
            "blocks": [
                {"k": "code", "t": """y = 2 * 5 * 5 + 3 * 5 + 7;"""},
                {"k": "steps", "t": [
                    ("1", "2 * 5 = 10"),
                    ("2", "10 * 5 = 50"),
                    ("3", "3 * 5 = 15"),
                    ("4", "50 + 15 = 65"),
                    ("5", "65 + 7 = 72"),
                ], "result": "y = 72"},
            ],
        },
        {
            "n": 37,
            "en": "Operator order: your turn",
            "cn": "运算符顺序：轮到你了",
            "blocks": [
                {"k": "code", "t": """int p = 20, q = 9, r = 1, x = 2, y = 3, w = 4;
z = p * r % q + w / x - y;"""},
                {"k": "table", "w": [14, 16, 16, 16, 16, 14], "head": ["1", "2", "3", "4", "5", "6"], "rows": [
                    ["p * r", "% q", "w / x", "+", "- y", "="],
                ]},
                {"k": "p", "t": "结果：z = 1。动手运行之前，先算一遍 a*x*x + b*x + c。"},
            ],
        },
        {
            "n": 38,
            "en": "Beware of side effects",
            "cn": "当心副作用",
            "blocks": [
                {"k": "code", "t": """/* side_effect.c */
a = 10; b = 20;
c = (a >= 10) && (++b >= 15);
/* a = 10, b = 21, c = 1 —— 左侧为真，右侧执行：b 变成 21 */

a = 10; b = 20;
c = (a > 10) && (++b >= 15);
/* a = 10, b = 20, c = 0 —— 左侧为假，右侧被跳过：b 仍是 20 */"""},
                {"k": "note", "t": "规则：永远不要把重要的修改藏在条件表达式里面。"},
            ],
        },
        {
            "n": 39,
            "en": "math.h: watch the types",
            "cn": "math.h：注意类型",
            "blocks": [
                {"k": "code", "t": """/* math.c */
#include <math.h>

double d = pow(3, 2);    /* 9.0 */
double r = sqrt(25);     /* 5.0 */

if (fabs(a - b) < 1e-9)
    /* 视为相等 */;"""},
                {"k": "p", "t": "小数是近似存储的，所以用 == 比较可能失败。比较 double 请用 fabs(a - b) < epsilon。"},
            ],
        },
        {
            "n": 40,
            "en": "Your turn: predict the output",
            "cn": "轮到你了：预测输出",
            "blocks": [
                {"k": "ol", "t": [
                    "printf(\"%d\", 7 / 2 + 7 % 2);　→ ?",
                    "int x = 5; int y = x++ + 2;　→ x、y 各是多少？",
                    "unsigned char c = 255; c = c + 1;　→ c 是多少？",
                    "int r = 10 - 2 * 3 + 12 / 4;　→ r 是多少？",
                ]},
            ],
        },
        {
            "n": 41,
            "en": "Recap: you can now",
            "cn": "小结：你现在已经能够……",
            "blocks": [
                {"k": "num", "t": [
                    ("声明并初始化变量", "选择合适的数据类型，并能识别溢出"),
                    ("用 printf 格式化输出", "转义序列、格式说明符与精度"),
                    ("在代码中选择分支", "if / else if、?: 运算符与 switch"),
                    ("正确求值表达式", "算术运算、++ / -- 与运算符优先级"),
                ]},
            ],
        },
    ],
}
