#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Merge definition.md parts: prefix + L2 + L3(existing) + L4..L10 + footer.

Usage:
  python build_definition.py            # dry-run -> .work/assemble/definition_merged.md + stats
  python build_definition.py --write    # also write to E:\\obsidian\\innb2a\\SQL\\Definition\\definition.md
"""
import re
import sys
from collections import Counter
from pathlib import Path

WORK = Path(r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work")
ASM = WORK / "assemble"
TARGET = Path(r"E:\obsidian\innb2a\SQL\Definition\definition.md")

PREFIX = ASM / "definition_prefix.md"
FOOTER = ASM / "definition_footer.md"

CANON = {
    "L2": "L2 Introduction to Databases and Networking · 数据库与网络基础",
    "L3": "L3 Relational Model · 关系模型",
    "L4": "L4 Relational Algebra · 关系代数",
    "L5": "L5 Entity Relationship Modelling · ER 建模",
    "L6": "L6 Draw ER Diagram · 画 ER 图",
    "L7": "L7 SQL 1: Create and Drop · 建表与删表",
    "L8": "L8 SQL 2: Insert and Select · 插入与查询",
    "L9": "L9 SQL 3: Alias, Subqueries, Aggregate Functions, Grouping · 别名/子查询/聚合/分组",
    "L10": "L10 SQL 4: Join, Update, Delete, Transactions · 连接/更新/删除/事务",
}

ORDER = [
    ("L2", WORK / "draft" / "def-core" / "L2.md"),
    ("L3", None),  # extracted from existing target
    ("L4", WORK / "draft" / "def-core" / "L4.md"),
    ("L5", WORK / "draft" / "def-core" / "L5.md"),
    ("L6", WORK / "draft" / "def-core" / "L6.md"),
    ("L7", WORK / "draft" / "def-sql" / "L7.md"),
    ("L8", WORK / "draft" / "def-sql" / "L8.md"),
    ("L9", WORK / "draft" / "def-sql" / "L9.md"),
    ("L10", WORK / "draft" / "def-sql" / "L10.md"),
]

FORBIDDEN = ["Flask", "JavaScript", "Document Object Model", "CSS", "<html>", "<div>"]


def extract_l3(text: str) -> str:
    start = text.find("# L3 Relational Model")
    if start < 0:
        raise SystemExit("cannot find '# L3 Relational Model' in existing definition.md")
    end = text.find("## 体例定稿", start)
    if end < 0:
        raise SystemExit("cannot find end marker '## 体例定稿'")
    return text[start:end].rstrip() + "\n"


def normalise(body: str, key: str) -> str:
    body = body.strip()
    # strip leading HTML comment lines produced by drafters
    lines = body.split("\n")
    while lines and lines[0].strip().startswith("<!--") and lines[0].strip().endswith("-->"):
        lines.pop(0)
    body = "\n".join(lines).lstrip("\n")
    # replace the lecture heading (## Lx ...  or # Lx ...) with canonical H1
    m = re.search(r"^#{1,2}\s+L\d+.*$", body, re.M)
    if m:
        body = body[: m.start()] + "# " + CANON[key] + body[m.end():]
    else:
        body = "# " + CANON[key] + "\n\n" + body
    return body.strip() + "\n"


def main() -> None:
    existing = TARGET.read_text(encoding="utf-8")
    l3 = extract_l3(existing)

    parts = [PREFIX.read_text(encoding="utf-8").rstrip() + "\n"]
    missing = []
    for key, path in ORDER:
        if path is None:
            parts.append("\n---\n\n" + l3)
            continue
        if not path.exists():
            missing.append(f"{key}: {path}")
            continue
        parts.append("\n---\n\n" + normalise(path.read_text(encoding="utf-8"), key))

    parts.append(FOOTER.read_text(encoding="utf-8").rstrip() + "\n")
    merged = "\n".join(parts)

    out = ASM / "definition_merged.md"
    out.write_text(merged, encoding="utf-8")

    # ---- stats ----
    h1 = re.findall(r"^# (.+)$", merged, re.M)
    h2 = re.findall(r"^## (.+)$", merged, re.M)
    h3 = re.findall(r"^### (.+)$", merged, re.M)
    print(f"merged -> {out} ({len(merged)} chars, {merged.count(chr(10))+1} lines)")
    print(f"\nH1({len(h1)}): " + " | ".join(x[:34] for x in h1))
    print(f"H2={len(h2)} H3(entries)={len(h3)}")
    print(f"【定义】={merged.count('【定义】')} 【术语】={merged.count('【术语】')} 【补充】={merged.count('【补充】')}")
    refs = re.findall(r"L(\d+)\s+p(\d+)", merged)
    print(f"page refs={len(refs)}  max page per lecture: "
          + str({k: max(int(p) for l, p in refs if l == k) for k in sorted({l for l, _ in refs}, key=int)}))
    dup = [t for t, c in Counter(h3).items() if c > 1]
    if dup:
        print(f"\nDUPLICATE entry titles ({len(dup)}): " + " | ".join(dup))
    if missing:
        print("\nMISSING PARTS:")
        for m in missing:
            print("   ", m)
    bad = [w for w in FORBIDDEN if w in merged]
    if bad:
        print("\nWARNING forbidden web terms:", bad)

    if "--write" in sys.argv:
        TARGET.write_text(merged, encoding="utf-8")
        print(f"\nWROTE -> {TARGET}")


if __name__ == "__main__":
    main()
