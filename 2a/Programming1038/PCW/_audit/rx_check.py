import os, re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
TXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lecture_text")

pats = [
    r"(==|!=|>=|<=)\s*'[^']*'",
    r"'[^']'\s*(==|!=|>=|<=)",
    r"\bisalpha\b|\bisdigit\b|\bisspace\b|\bisupper\b|\bislower\b",
    r"ctype\.h",
    r"getchar",
    r"\bEOF\b",
    r"\bwhile\s*\(\s*1\s*\)",
]
for fn in sorted(os.listdir(TXT)):
    if not fn.endswith(".txt"):
        continue
    pages = open(os.path.join(TXT, fn), encoding="utf-8", errors="replace").read().split("\f")
    for i, pg in enumerate(pages, 1):
        for ln in pg.splitlines():
            s = ln.strip()
            for p in pats:
                if re.search(p, s):
                    print(f"{fn} p{i}: {s[:160]}")
                    break
