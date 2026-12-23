#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Final acceptance report for the three DB docs (ASCII-safe output -> report file)."""
import re
from pathlib import Path

E = Path(r"E:\obsidian\innb2a\SQL\Definition")
report = []


def p(s=""):
    report.append(str(s))


def heads(text, level):
    return re.findall(r"^" + "#" * level + r" (.*)$", text, re.M)


docs = {}
for name in ["definition.md", "point.md", "exam.md"]:
    f = E / name
    docs[name] = f.read_text(encoding="utf-8") if f.exists() else ""

for name, t in docs.items():
    p(f"=== {name}: {len(t)} chars, {t.count(chr(10))+1} lines ===")
    if not t:
        p("  MISSING")
        continue
    p("  H1:")
    for h in heads(t, 1):
        p("    - " + h[:80])
    p(f"  H2 count={len(heads(t,2))}  H3 count={len(heads(t,3))}")
    p("  tail: " + repr(t.strip().splitlines()[-1][:100]))
    for marker in ["TODO", "待补", "占位符", "XXX", "〈"]:
        n = t.count(marker)
        if n:
            p(f"  marker '{marker}' x{n}")
    p()

# definition details
d = docs["definition.md"]
p("definition.md markers: 【定义】=%d 【术语】=%d 【补充】=%d page-refs=%d"
  % (d.count("【定义】"), d.count("【术语】"), d.count("【补充】"), len(re.findall(r"L\d+\s+p\d+", d))))
p("definition.md contains footer self-check: %s" % ("自检清单" in d))
p()

# point details
pt = docs["point.md"]
p("point.md: 知识点=%d 套路=%d 格式=%d 自测=%d 解答=%d"
  % (pt.count("## 知识点"), pt.count("## 套路"), pt.count("## 格式"),
     pt.count("### 自测"), pt.count("> **解答**")))
p("point.md appendix headings:")
for h in heads(pt, 2) + heads(pt, 1):
    if "附录" in h:
        p("   * " + h)
p()

# exam details
ex = docs["exam.md"]
p("exam.md: 得分点=%d 常见错误答案=%d SQLite验证行=%d 来源行=%d Mermaid=%d"
  % (ex.count("得分点"), ex.count("常见错误答案"), ex.count("验证（SQLite"),
     ex.count("**来源**"), ex.count("```mermaid")))
p("exam.md paper sections:")
for h in heads(ex, 1):
    p("   # " + h[:90])
p()

# ---- cross-doc wikilink anchor check ----
def norm(s):
    s = s.strip()
    s = re.sub(r"^#+\s*", "", s)
    return s.strip()

anchors = {}
for name, t in docs.items():
    anchors[name] = {norm(h) for h in heads(t, 1) + heads(t, 2) + heads(t, 3)}

bad = []
for name, t in docs.items():
    for m in re.finditer(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", t):
        target = m.group(1).strip()
        if "#" in target:
            fn, anc = target.split("#", 1)
            fn = fn.strip() or name
            if not fn.endswith(".md"):
                fn = fn + ".md"
            if fn not in anchors:
                bad.append(f"{name}: link to unknown file '{target}'")
                continue
            if norm(anc) not in anchors[fn]:
                bad.append(f"{name}: anchor '{target}' not found in {fn}")
        else:
            fn = target.strip()
            if not fn.endswith(".md"):
                fn = fn + ".md"
            if fn not in anchors:
                bad.append(f"{name}: link to unknown file '{target}'")
p(f"wikilink problems: {len(bad)}")
for b in bad[:40]:
    p("  ! " + b)

OUT = Path(r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work\assemble\acceptance.txt")
OUT.write_text("\n".join(report), encoding="utf-8")
print("report written:", OUT, "lines:", len(report))
