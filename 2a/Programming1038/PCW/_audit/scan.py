import os, re, sys, json

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

TXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lecture_text")

PATS = {
    "include_stdio": r"#include\s*<\s*stdio\.h\s*>",
    "include_other": r"#include\s*<\s*(\w+)\.h\s*>",
    "define": r"#define\s+\w+",
    "int_type": r"\bint\b",
    "char_type": r"\bchar\b",
    "modulus": r"[^%/]\s*%\s*[^%\s]|remainder|modulus|modulo",
    "printf": r"\bprintf\b",
    "pct_d": r"%[-+ 0#]*\d*(?:\.\d+)?d",
    "pct_c": r"%c",
    "pct_02d": r"%0\d*d",
    "pct_width": r"%[-+ 0#]*\d+(?:\.\d+)?[dfcs]",
    "scanf": r"\bscanf\b",
    "scanf_space_pctc": r'scanf\s*\(\s*"\s+%c',
    "scanf_ret_1": r"scanf[^;\n]*(!=|==)\s*1|(!=|==)\s*1[^;\n]*scanf",
    "scanf_assign": r"\w+\s*=\s*scanf\s*\(",
    "scanf_return_word": r"return value|returns? the number|number of .*read|how many",
    "EOF": r"\bEOF\b",
    "array": r"\barray\b",
    "array_decl": r"\b(int|char|double|float)\s+\w+\s*\[\s*\w*\s*\]",
    "struct": r"\bstruct\b",
    "struct_tag": r"struct\s+\w+\s*\{|struct\s+\w+\s+\w+\s*[;,\[\)]",
    "typedef": r"\btypedef\b",
    "member_dot": r"\w+\.\w+",
    "array_of_structs_param": r"struct\s+\w+\s+\w+\s*\[\s*\]",
    "pointer_param": r"\(\s*(const\s+)?(int|char|double|float|struct\s+\w+)\s*\*\s*\w+",
    "function_void": r"void\s+\w+\s*\(",
    "function_int": r"int\s+\w+\s*\(",
    "prototype": r"function prototype|prototype",
    "multi_function": r"function",
    "local_var": r"local",
    "global_var": r"global",
    "for": r"\bfor\s*\(",
    "while": r"\bwhile\s*\(",
    "while_1": r"while\s*\(\s*1\s*\)",
    "if": r"\bif\s*\(",
    "else_if": r"else\s+if",
    "nested_if": r"nested",
    "logical_andand": r"&&",
    "logical_oror": r"\|\|",
    "not_op": r"!\s*\w|!\s*\(",
    "relational": r"==|!=|<=|>=|<|>",
    "inc": r"\+\+",
    "dec": r"--",
    "compound_plus": r"\+=",
    "compound_other": r"[-*/%]=|<<=|>>=|&=",
    "break": r"\bbreak\b",
    "continue": r"\bcontinue\b",
    "static": r"\bstatic\b",
    "const": r"\bconst\b",
    "sizeof": r"\bsizeof\b",
    "malloc": r"\bmalloc\b",
    "free": r"\bfree\s*\(",
    "calloc": r"\bcalloc\b",
    "realloc": r"\brealloc\b",
    "char_array": r"char\s+\w+\s*\[",
    "string": r"\bstring\b",
    "exit": r"\bexit\s*\(",
    "main_void": r"int\s+main\s*\(\s*void\s*\)",
    "main_empty": r"int\s+main\s*\(\s*\)",
    "return_main": r"return\s+0\s*;",
    "input_error": r"Input error",
    "compiler": r"\bgcc\b",
    "hygienic": r"hygien",
    "format_spec": r"format specifier",
}

def pages(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    return raw.split("\f")

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "index"
    files = sorted(os.listdir(TXT))
    if mode == "index":
        for f in files:
            if not f.endswith(".txt"):
                continue
            ps = pages(os.path.join(TXT, f))
            print("=" * 70)
            print(f, "pages:", len(ps))
            for i, p in enumerate(ps, 1):
                lines = [l.strip() for l in p.splitlines() if l.strip()]
                head = " | ".join(lines[:2])[:120]
                print(f"  p{i:02d}: {head}")
    elif mode == "scan":
        keys = sys.argv[2:] if len(sys.argv) > 2 else list(PATS)
        for k in keys:
            pat = re.compile(PATS[k], re.IGNORECASE if k in ("string",) else 0)
            print("\n" + "#" * 70)
            print("##", k, "=>", PATS[k])
            total = 0
            for f in files:
                if not f.endswith(".txt"):
                    continue
                ps = pages(os.path.join(TXT, f))
                for i, p in enumerate(ps, 1):
                    hits = []
                    for line in p.splitlines():
                        if pat.search(line):
                            hits.append(line.strip()[:150])
                    if hits:
                        total += len(hits)
                        print(f"  {f} p{i}: {len(hits)} hit(s)")
                        for h in hits[:3]:
                            print("      >", h)
            print("  TOTAL lines with match:", total)
    elif mode == "brief":
        keys = sys.argv[2:]
        for k in keys:
            pat = re.compile(PATS[k])
            print("\n##", k, "=>", PATS[k])
            hits = []
            for f in files:
                if not f.endswith(".txt"):
                    continue
                ps = pages(os.path.join(TXT, f))
                for i, p in enumerate(ps, 1):
                    n = len(pat.findall(p))
                    if n:
                        hits.append(f"{f}:p{i}({n})")
            print("  ", "; ".join(hits) if hits else "NONE")
    elif mode == "page":
        # full text of one file, page N
        f, n = sys.argv[2], int(sys.argv[3])
        ps = pages(os.path.join(TXT, f))
        print(ps[n - 1])

if __name__ == "__main__":
    main()
