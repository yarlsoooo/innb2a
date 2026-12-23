# -*- coding: utf-8 -*-
"""L02-3 Control Statements: Iteration —— 逐页中文译稿数据"""

ROADMAP = {"k": "roadmap", "t": [
    ("1", "C 的控制结构"),
    ("2", "scanf 的返回值"),
    ("3", "break 与 continue"),
]}

DECK = {
    "code": "L02-3",
    "en": "Control Statements: Iteration",
    "cn": "控制语句：循环（迭代）",
    "lecturer": "Nazia Anwar",
    "course": "COMP1038 程序设计与算法 · 2026 秋季",
    "total": 30,
    "slides": [
        {
            "n": 2,
            "en": "Learning objectives",
            "cn": "学习目标",
            "blocks": [
                {"k": "p", "t": "学完本讲，你将能够："},
                {"k": "num", "t": [
                    ("选对循环", "for、while 还是 do-while"),
                    ("校验输入", "使用 scanf 的返回值"),
                    ("控制循环", "break 离开循环，continue 跳过一次"),
                    ("给常量起名字", "const 与 #define，以及加括号"),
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
            "en": "Three control structures",
            "cn": "三种控制结构",
            "blocks": [
                {"k": "three", "t": [
                    ("1　顺序 Sequence", "• 语句 1\n• 语句 2\n\n按顺序执行"),
                    ("2　选择 Selection", "• if\n• if ... else\n• switch\n\n选择一条路径"),
                    ("3　迭代 Iteration", "• while\n• do ... while\n• for\n\n重复执行"),
                ]},
            ],
        },
        {
            "n": 5,
            "en": "Why loops? Do not repeat yourself",
            "cn": "为什么需要循环？不要重复自己",
            "blocks": [
                {"k": "code", "t": """/* 重复的代码 */                  /* 用循环 */
printf("Enter: ");                    for (counter = 0; counter < 2; counter++)
scanf("%d", &input);                  {
sum = sum + input;                        printf("Enter: ");
                                          scanf("%d", &input);
printf("Enter: ");                        sum = sum + input;
scanf("%d", &input);                  }
sum = sum + input;"""},
                {"k": "p", "t": "把 2 改成 10，循环照样处理十次输入；而复制粘贴的写法就得再抄十遍。"},
            ],
        },
        {
            "n": 6,
            "en": "The for loop",
            "cn": "for 循环",
            "blocks": [
                {"k": "code", "t": """for (init; condition; update)
{
    /* statements */
}"""},
                {"k": "table", "w": [24, 30, 24], "head": ["组成部分", "何时执行", "流程"], "rows": [
                    ["initialisation 初始化", "只在开始时执行一次", "→ 判断 condition？"],
                    ["condition 条件", "每一轮之前测试", "假 → 结束循环"],
                    ["update 更新", "每一轮之后执行", "真 → 执行循环体 → 更新 → 回到测试"],
                ]},
            ],
        },
        {
            "n": 7,
            "en": "for example: sum of inputs",
            "cn": "for 示例：输入求和",
            "blocks": [
                {"k": "code", "t": """/* for_sum.c */
#include <stdio.h>

int main(void)
{
    int counter = 0;
    int input = 0;
    int sum = 0;

    for (counter = 0; counter < 2; counter++)
    {
        printf("Please enter an input: ");
        scanf("%d", &input);
        sum = sum + input;
    }

    printf("Sum is %d\\n", sum);
    return 0;
}"""},
                {"k": "code_small", "t": """运行：
Enter: 4
Enter: 6
Sum is 10

追踪：第 1 轮 sum = 4；第 2 轮 sum = 10"""},
            ],
        },
        {
            "n": 8,
            "en": "for loop patterns",
            "cn": "for 循环的常用模式",
            "blocks": [
                {"k": "table", "w": [34, 44], "head": ["目标", "代码"], "rows": [
                    ["1 到 100，步长 1", "for (i = 1; i <= 100; ++i)"],
                    ["100 递减到 1", "for (i = 100; i >= 1; --i)"],
                    ["7 到 77，步长 7", "for (i = 7; i <= 77; i += 7)"],
                    ["20 递减到 2，步长 2", "for (i = 20; i >= 2; i -= 2)"],
                    ["2, 5, 8 … 17", "for (j = 2; j <= 17; j += 3)"],
                    ["44, 33 … 0", "for (j = 44; j >= 0; j -= 11)"],
                ]},
            ],
        },
        {
            "n": 9,
            "en": "Omitting expressions",
            "cn": "省略表达式",
            "blocks": [
                {"k": "table", "w": [42, 40], "head": ["代码", "行为"], "rows": [
                    ["for (; a < 5; a++)", "无初始化：a 在前面已设好"],
                    ["for (a = 0; a < 5;) { a++; }", "更新写在循环体里"],
                    ["for (a = 0; ; a++)", "无终止条件：死循环"],
                    ["for (;;)", "死循环"],
                    ["for (; a < 5; )", "等价于 while (a < 5)"],
                ]},
                {"k": "note", "t": "除非有 break 能跳出，否则死循环就是缺陷。"},
            ],
        },
        {
            "n": 10,
            "en": "while and do-while",
            "cn": "while 与 do-while",
            "blocks": [
                {"k": "code", "t": """/* while：先测试 */            /* do-while：后测试 */
while (test)                     do
{                                {
    /* statements */                 /* statements */
}                                } while (test);"""},
                {"k": "table", "w": [32, 50], "head": ["while", "do-while"], "rows": [
                    ["执行零次或多次", "执行一次或多次；注意 while(test) 之后的分号"],
                ]},
            ],
        },
        {
            "n": 11,
            "en": "while example: counting loop",
            "cn": "while 示例：计数循环",
            "blocks": [
                {"k": "code", "t": """/* while_sum.c */
while (counter < 2)
{
    printf("Please enter an input: ");
    scanf("%d", &input);
    sum = sum + input;
    counter = counter + 1;
}"""},
                {"k": "bullets", "t": [
                    "三件事：初始化在循环之前，测试在 ( ) 里，更新在循环体内。",
                    "忘写更新？死循环。",
                ]},
                {"k": "note", "t": "for 把这三件事都放在一行，因此更不容易漏掉其中一件。"},
            ],
        },
        {
            "n": 12,
            "en": "do-while example: stop on 0 or less",
            "cn": "do-while 示例：遇到 0 或负数停止",
            "blocks": [
                {"k": "code", "t": """/* sentinel.c */
do
{
    printf("Enter a number: ");
    scanf("%d", &input);

    if (input > 0)
    {
        sum = sum + input;
    }
} while (input > 0);"""},
                {"k": "code_small", "t": """运行：
Enter: 1
Enter: 2
Enter: 0
Sum is 3"""},
                {"k": "p", "t": "为什么用 do-while？因为必须先问一次，才有条件可测。0 就是停止信号（sentinel）。"},
            ],
        },
        {
            "n": 13,
            "en": "Two ways to control a loop",
            "cn": "控制循环的两种方式",
            "blocks": [
                {"k": "two", "w": [50, 50], "left": [
                    ("计数循环 Counted loop", "先问要输入几个，然后重复那么多次。"),
                    ("代码", "while (counter < limit)"),
                ], "right": [
                    ("哨兵循环 Sentinel loop", "一直重复，直到用户输入一个停止值。"),
                    ("代码", "while (input != -1)"),
                ]},
            ],
        },
        {
            "n": 14,
            "en": "Classic bug: a stray semicolon",
            "cn": "经典缺陷：多余的分号",
            "blocks": [
                {"k": "code", "t": """/* 有缺陷 */                       /* 正确 */
while (counter < limit);              while (counter < limit)
{                                     {
    scanf("%d", &input);                  scanf("%d", &input);
    counter = counter + 1;                counter = counter + 1;
}                                     }"""},
                {"k": "p", "t": "为什么它会卡死：那个分号本身就构成了循环体，counter 永远不变，条件也就永远为真。"},
            ],
        },
        {
            "n": 15,
            "en": "Example: a menu with do-while",
            "cn": "示例：用 do-while 做菜单",
            "blocks": [
                {"k": "code", "t": """/* menu.c（框架） */
int keepGoing = 1;
do
{
    printf("1) Add\\n2) Multiply\\n");
    printf("3) Mod\\n4) Quit\\n");
    int option = 0;
    scanf("%d", &option);

    if (option == 1)      { /* add */ }
    else if (option == 2) { /* multiply */ }
    else if (option == 3) { /* mod */ }
    else if (option == 4) keepGoing = 0;
} while (keepGoing);"""},
                {"k": "code_small", "t": """1) Add
2) Multiply
3) Mod
4) Quit
Enter option:"""},
                {"k": "note", "t": "标志变量：keepGoing 控制循环是否继续。"},
            ],
        },
        {
            "n": 16,
            "en": "Where we are",
            "cn": "本讲路线图",
            "blocks": [ROADMAP],
        },
        {
            "n": 17,
            "en": "scanf returns a count",
            "cn": "scanf 返回的是读取个数",
            "blocks": [
                {"k": "code", "t": """int myInt1 = 0, myInt2 = 0;
int count = 0;

count = scanf("%d %d", &myInt1, &myInt2);"""},
                {"k": "table", "w": [26, 50], "head": ["你输入", "count"], "rows": [
                    ["2 3", "2"],
                    ["2,3", "1（逗号让它停下）"],
                ]},
                {"k": "bullets", "t": [
                    "为什么要管它？count = 2 表示输入正常；count < 2 表示输入有问题。",
                    "在使用读到的值之前先检查。",
                ]},
            ],
        },
        {
            "n": 18,
            "en": "Example: date of birth",
            "cn": "示例：出生日期",
            "blocks": [
                {"k": "code", "t": """count = scanf("%d/%d/%d", &day, &month, &year);"""},
                {"k": "table", "w": [26, 14, 32], "head": ["你输入", "count", "day, month, year"], "rows": [
                    ["01/02/1234", "3", "1, 2, 1234"],
                    ["01 02 1234", "1", "1, 0, 0"],
                ]},
                {"k": "note", "t": "格式必须与输入匹配：格式串里的字符必须在输入中原样出现，不一致就停止读取。"},
            ],
        },
        {
            "n": 19,
            "en": "The input buffer",
            "cn": "输入缓冲区",
            "blocks": [
                {"k": "code", "t": """scanf("%d", &input);   /* 读到 1 */
scanf("%d", &input);   /* 读到 2 */
/* 缓冲区里还留着 " 3" */"""},
                {"k": "code_small", "t": """第一个提示处输入 1 2 3：
Enter an input: 1 2 3
Enter an input: sum is 3      ← 第二个提示根本没等你输入"""},
                {"k": "p", "t": "核心观念：scanf 先从缓冲区取数据，只有当缓冲区空了才去等键盘。"},
            ],
        },
        {
            "n": 20,
            "en": "Where we are",
            "cn": "本讲路线图",
            "blocks": [ROADMAP],
        },
        {
            "n": 21,
            "en": "break vs continue",
            "cn": "break 与 continue",
            "blocks": [
                {"k": "code", "t": """/* break */                     /* continue */
for (i = 1; i < 10; i++) {      for (i = 1; i < 10; i++) {
    if (i == 5)                     if (i <= 5)
        break;                          continue;
    printf("%d ", i);               printf("%d ", i);
}                               }"""},
                {"k": "table", "w": [44, 44], "head": ["break", "continue"], "rows": [
                    ["完全停止循环", "只跳过 1..5 这几轮"],
                    ["输出 1 2 3 4　结束 i = 5", "输出 6 7 8 9　结束 i = 10"],
                ]},
            ],
        },
        {
            "n": 22,
            "en": "break or continue?",
            "cn": "用 break 还是 continue？",
            "blocks": [
                {"k": "two", "w": [50, 50], "left": [
                    ("break", "• 终止整个循环\n• 执行转到循环之后"),
                ], "right": [
                    ("continue", "• 只结束这一轮\n• 循环随后再次测试"),
                ]},
                {"k": "note", "t": "break 放在哪儿很关键：同一轮里位于它之后的代码会被跳过。"},
            ],
        },
        {
            "n": 23,
            "en": "Using break: sentinel with average",
            "cn": "使用 break：哨兵值求平均",
            "blocks": [
                {"k": "code", "t": """/* average.c */
do {
    scanf("%d", &input);
    if (input == -1)
        break;
    sum = sum + input;
    count++;
} while (input != -1);"""},
                {"k": "table", "w": [30, 44], "head": ["问题", "修正"], "rows": [
                    ["int average：7 / 2 得到 3", "(float)sum / count"],
                ]},
                {"k": "note", "t": "防护：相除之前先判断 if (count > 0)。永远不要除以零。"},
            ],
        },
        {
            "n": 24,
            "en": "Avoid while (1)",
            "cn": "避免使用 while (1)",
            "blocks": [
                {"k": "code", "t": """/* 不推荐 */                     /* 推荐 */
while (1)                        while (quit == 0)
{                                {
    scanf("%d", &input);             scanf("%d", &input);
    if (input == -1)                 if (input == -1)
        break;                           quit = 1;
}                                }"""},
                {"k": "p", "t": "读者应当能从循环头部就看出它为什么会结束。"},
            ],
        },
        {
            "n": 25,
            "en": "Named constants",
            "cn": "具名常量",
            "blocks": [
                {"k": "code", "t": """/* const */                        /* #define */
const int NUM_MONTHS = 12;           #define NUM_MONTHS 12   /* 无分号 */

for (int i = 0; i < NUM_MONTHS; i++)"""},
                {"k": "table", "w": [22, 54], "head": ["const", "#define"], "rows": [
                    ["之后再给它赋值会编译报错。", "在编译之前就做文本替换。"],
                ]},
            ],
        },
        {
            "n": 26,
            "en": "#define pitfall",
            "cn": "#define 的陷阱",
            "blocks": [
                {"k": "code", "t": """/* pitfall.c */
#define SIZE 10 + 10

printf("%d\\n", SIZE);          /* 20  */
printf("%d\\n", SIZE * SIZE);   /* 120 */"""},
                {"k": "table", "w": [44, 32], "head": ["为什么是 120？", "修正"], "rows": [
                    ["SIZE * SIZE = 10 + 10 * 10 + 10", "#define SIZE (10 + 10)"],
                ]},
            ],
        },
        {
            "n": 27,
            "en": "Take-home exercise: compound interest",
            "cn": "课后练习：复利计算",
            "blocks": [
                {"k": "p", "t": "某人存入 $1000.00，年利率 5%，利息继续留在账户内。请打印 10 年内每年年末的账户金额。"},
                {"k": "code", "t": """a = p (1 + r)^n"""},
                {"k": "table", "w": [24, 34, 26], "head": ["符号", "含义", "取值"], "rows": [
                    ["p", "本金", "1000.0"],
                    ["r", "年利率", "0.05"],
                    ["n", "年数", "1..10"],
                    ["a", "年末金额", "—"],
                ]},
                {"k": "note", "t": "提示：让 year 从 1 循环到 10，每轮打印一次金额。"},
            ],
        },
        {
            "n": 28,
            "en": "Take-home: check your answer",
            "cn": "课后练习：核对答案",
            "blocks": [
                {"k": "code", "t": """/* compound.c */
double principal = 1000.0;
double rate = 0.05;
double amount;
unsigned int year;

printf("%4s%21s\\n", "Year", "Amount");
for (year = 1; year <= 10; ++year)
{
    amount = principal * pow(1.0 + rate, year);
    printf("%4u%21.2f\\n", year, amount);
}"""},
                {"k": "table", "w": [22, 32], "head": ["年份", "金额"], "rows": [
                    ["1", "1050.00"], ["2", "1102.50"], ["3", "1157.63"],
                    ["4", "1215.51"], ["5", "1276.28"], ["…", "…"],
                    ["10", "1628.89"],
                ]},
            ],
        },
        {
            "n": 29,
            "en": "Your turn: predict the output",
            "cn": "轮到你了：预测输出",
            "blocks": [
                {"k": "ol", "t": [
                    "for (i = 0; i < 3; i++) printf(\"%d \", i);",
                    "for (i = 3; i < 6; i++) printf(\"%d \", i);",
                    "for (i = 1; i < 9; i++) { if (i % 3 == 0) break; }　→ i 是多少？",
                    "int n = 0; do { n++; } while (n < 0);　→ n 是多少？",
                ]},
            ],
        },
        {
            "n": 30,
            "en": "Recap: you can now",
            "cn": "小结：你现在已经能够……",
            "blocks": [
                {"k": "num", "t": [
                    ("选对循环", "for、while 还是 do-while"),
                    ("校验输入", "使用 scanf 的返回值"),
                    ("控制循环", "break 离开循环，continue 跳过一次"),
                    ("给常量起名字", "const 与 #define，以及加括号"),
                ]},
            ],
        },
    ],
}
