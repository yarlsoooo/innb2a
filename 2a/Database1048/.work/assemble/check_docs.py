#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Structural checks for generated docs + copy point.md to E:."""
import re
import shutil
from pathlib import Path

W = Path(r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work")
E = Path(r"E:\obsidian\innb2a\SQL\Definition")

def check(path: Path, want_sections=None, markers=(), min_entries=0):
    if not path.exists():
        print(f"[MISSING] {path}")
        return
    t = path.read_text(encoding="utf-8")
    h2 = re.findall(r"^## (.+)$", t, re.M)
    h3 = re.findall(r"^### (.+)$", t, re.M)
    print(f"\n=== {path.name} ({len(t)} chars, {t.count(chr(10))+1} lines) ===")
    print(f"  ## sections: {len(h2)} | ### entries: {len(h3)}")
    if want_sections:
        got = [s for s in h2 if re.match(r"L\d+\b", s.strip())]
        print(f"  L-sections: {[g.split()[0] for g in got]}")
        missing = [x for x in want_sections if not any(s.strip().startswith(x + " ") for s in h2)]
        if missing:
            print(f"  !! missing lecture sections: {missing}")
    for m in markers:
        print(f"  '{m}' count: {t.count(m)}", end="")
    print()
    if len(h3) < min_entries:
        print(f"  !! low entry count ({len(h3)} < {min_entries})")
    return t

src = W / "draft" / "final" / "point.md"
t = check(src, [f"L{i}" for i in range(2, 11)],
          ["## 知识点", "## 套路", "## 格式", "### 自测", "附录 A", "附录 B", "附录 C"], 40)
if t:
    for pat in ["课件缺口", "SQLite", "PRAGMA", "外键", "考前 30 分钟"]:
        print(f"  contains '{pat}': {pat in t}")
    if E.joinpath("point.md").exists():
        print("  E: point.md already exists ->", E.joinpath("point.md").stat().st_size, "bytes")
    shutil.copy2(src, E / "point.md")
    print(f"  COPIED -> {E / 'point.md'} ({E.joinpath('point.md').stat().st_size} bytes)")

print("\n=== definition drafts ===")
for name in ["L2", "L4", "L5", "L6"]:
    check(W / "draft" / "def-core" / f"{name}.md", markers=["【定义】", "【术语】", "【补充】", "p"], min_entries=10)
for name in ["L7", "L8", "L9", "L10"]:
    check(W / "draft" / "def-sql" / f"{name}.md", markers=["【定义】", "【术语】", "【补充】", "p"], min_entries=10)

print("\n=== exam drafts ===")
for name in ["HEAD", "P2425", "P2324", "P2022", "WEB"]:
    check(W / "draft" / "exam" / f"{name}.md", markers=["得分点", "常见错误答案", "验证"], min_entries=0)
