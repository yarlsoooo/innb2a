#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Repair wikilink anchors: anchor is a prefix (or near-prefix) of a real heading -> rewrite to full heading.
Keeps display aliases (|label) intact."""
import re
from pathlib import Path

E = Path(r"E:\obsidian\innb2a\SQL\Definition")
FILES = ["definition.md", "point.md", "exam.md"]


def headings(text):
    return [m.group(2).strip() for m in re.finditer(r"^(#{1,4})\s+(.*)$", text, re.M)]


def best_match(anchor, heads):
    a = anchor.strip()
    if a in heads:
        return a
    cands = [h for h in heads if h.startswith(a) or a.startswith(h)]
    if not cands:
        sig = lambda s: re.sub(r"[^0-9A-Za-z]", "", s).lower()  # noqa: E731
        cands = [h for h in heads if sig(h).startswith(sig(a)) and len(sig(a)) >= 4]
    if not cands:
        return None
    cands.sort(key=len)
    return cands[0]


def main() -> None:
    texts = {f: (E / f).read_text(encoding="utf-8") for f in FILES}
    heads = {f: headings(t) for f, t in texts.items()}
    total = 0

    for f, t in texts.items():
        def repl(m):
            nonlocal total
            inner = m.group(1)
            alias = ""
            if "|" in inner:
                inner, alias = inner.split("|", 1)
                alias = "|" + alias
            if "#" not in inner:
                return m.group(0)
            fpart, anchor = inner.split("#", 1)
            fpart = fpart.strip()
            base = fpart or f
            fn = base if base.endswith(".md") else base + ".md"
            if fn not in texts:
                return m.group(0)
            fixed = best_match(anchor, heads[fn])
            if fixed and fixed != anchor:
                total += 1
                return "[[" + (fpart + "#" if fpart else "#") + fixed + alias + "]]"
            return m.group(0)

        new = re.sub(r"\[\[([^\[\]]+?)\]\]", repl, t)
        if new != t:
            (E / f).write_text(new, encoding="utf-8")
            print("fixed", f)
    print("rewritten links:", total)


if __name__ == "__main__":
    main()
