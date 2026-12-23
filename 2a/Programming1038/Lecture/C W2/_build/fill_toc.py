# -*- coding: utf-8 -*-
"""从预览 PDF 中定位各章节所在页码，写入 toc_pages.json。"""

import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PDF = os.path.join(HERE, "preview.pdf")
TXT = os.path.join(HERE, "preview.txt")
OUT = os.path.join(HERE, "toc_pages.json")

ENTRIES = [
    ("说明　关于这份文档", "关于这份文档"),
    ("第一部分　授课框架", "第一部分授课框架"),
    ("　　一、课程与本讲的定位", "一、课程与本讲的定位"),
    ("　　二、三次课的逻辑主线", "二、三次课的逻辑主线"),
    ("　　三、教学目标与能力矩阵", "三、教学目标与能力矩阵"),
    ("　　四、课时分配总表", "四、课时分配总表"),
    ("　　五、L02-1《编写 C 程序》授课流程（90 分钟）",
     "五、L02-1《编写C程序》授课流程（90分钟）"),
    ("　　六、L02-2《数据类型、变量与运算符》授课流程（90 分钟）",
     "六、L02-2《数据类型、变量与运算符》授课流程（90分钟）"),
    ("　　七、L02-3《控制语句：循环》授课流程（90 分钟）",
     "七、L02-3《控制语句：循环》授课流程（90分钟）"),
    ("　　八、教学重点与难点", "八、教学重点与难点"),
    ("　　九、课堂演示代码清单", "九、课堂演示代码清单"),
    ("　　十、课堂提问脚本", "十、课堂提问脚本"),
    ("　　十一、学生常见错误预警", "十一、学生常见错误预警"),
    ("　　十二、练习、作业与评价", "十二、练习、作业与评价"),
    ("　　十三、时间弹性方案", "十三、时间弹性方案"),
    ("　　十四、与后续内容的衔接", "十四、与后续内容的衔接"),
    ("　　十五、课前准备清单", "十五、课前准备清单"),
    ("第二部分　L02-1《编写 C 程序》全文中译", "第二部分L02-1《编写C程序》全文中译"),
    ("第三部分　L02-2《数据类型、变量与运算符》全文中译",
     "第三部分L02-2《数据类型、变量与运算符》全文中译"),
    ("第四部分　L02-3《控制语句：循环》全文中译", "第四部分L02-3《控制语句：循环》全文中译"),
    ("附录 A　术语对照表", "附录A术语对照表"),
    ("附录 B　课堂练习参考答案", "附录B课堂练习参考答案"),
]


def squash(text):
    text = text.replace("\u3000", "")
    return re.sub(r"\s+", "", text)


def main():
    if not os.path.exists(TXT):
        try:
            subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", PDF, TXT],
                           check=True, capture_output=True)
        except Exception as exc:                      # 该 pdftotext 会以非零码退出
            if not os.path.exists(TXT):
                raise SystemExit("cannot extract text: %s" % exc)
    with open(TXT, encoding="utf-8") as fh:
        pages = fh.read().split("\f")

    squashed = [squash(p) for p in pages]
    mapping = {}
    for label, needle in ENTRIES:
        found = None
        for idx in range(2, len(squashed)):     # 跳过封面与目录页
            if needle in squashed[idx]:
                found = idx + 1
                break
        mapping[label] = found
        if found is None:
            print("NOT FOUND:", label, file=sys.stderr)

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(mapping, fh, ensure_ascii=False, indent=1)
    print("pages:", len(pages))
    for k, v in mapping.items():
        print("%4s  %s" % (v, k))


if __name__ == "__main__":
    main()
