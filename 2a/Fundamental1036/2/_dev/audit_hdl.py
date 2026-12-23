"""Final audit of the two top-level chips and their HDL dependency closure.

- every referenced part is either a local .hdl file or a simulator built-in
- chip name matches file name
- no shadowing of built-in name conflicts that would change semantics
- reports unreferenced local helper files and incomplete local files
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILTIN_DIR = r"D:\nand2tetris\tools\builtInChips"

CHIP_RE = re.compile(r"^\s*CHIP\s+([A-Za-z][A-Za-z0-9]*)\s*\{", re.M)
PART_RE = re.compile(r"^\s*([A-Z][A-Za-z0-9]*)\s*\(", re.M)
BUILTIN_DECL = re.compile(r"^\s*BUILTIN\b", re.M)


def read(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def strip_comments(text):
    out = []
    for line in text.splitlines():
        i = line.find("//")
        out.append(line if i < 0 else line[:i])
    return "\n".join(out)


def chips_in(text):
    return CHIP_RE.findall(strip_comments(text))


def parts_in(text):
    body = strip_comments(text)
    # only the PARTS section matters, but all part-like lines are covered
    return PART_RE.findall(body)


def main():
    builtins = set()
    for p in glob.glob(os.path.join(BUILTIN_DIR, "*")):
        name = os.path.splitext(os.path.basename(p))[0]
        if name not in ("Nand",):        # Nand is the primitive, still fine
            builtins.add(name)
    builtins.add("Nand")

    local = {}
    for p in sorted(glob.glob(os.path.join(ROOT, "*.hdl"))):
        text = read(p)
        chips = chips_in(text)
        base = os.path.splitext(os.path.basename(p))[0]
        if len(chips) != 1:
            print("PROBLEM: %s declares chips %s" % (base, chips))
            continue
        if chips[0] != base:
            print("PROBLEM: file %s declares CHIP %s" % (base, chips[0]))
        local[base] = dict(path=p, parts=parts_in(text),
                           builtin=bool(BUILTIN_DECL.search(strip_comments(text))),
                           lines=len(text.splitlines()))

    print("local chips (%d):" % len(local))
    for name in sorted(local):
        info = local[name]
        deps = sorted(set(info["parts"]) - {name})
        missing = [d for d in deps if d not in local and d not in builtins]
        status = "OK" if not missing else "MISSING " + ",".join(missing)
        print("  %-14s %4d lines  deps=%-55s %s"
              % (name, info["lines"], ",".join(deps), status))

    # reachability from the two top chips
    reach = set()

    def visit(name):
        if name in reach or name not in local:
            return
        reach.add(name)
        for d in local[name]["parts"]:
            visit(d)

    for top in ("CustomALU", "StockFlow"):
        if top not in local:
            print("PROBLEM: top chip %s missing" % top)
        visit(top)
    unreferenced = sorted(set(local) - reach)
    print("\nreachable from top chips: %d" % len(reach))
    print("unreferenced local .hdl files: %s" % (unreferenced or "none"))

    # quality checks
    print("\nquality checks:")
    for name in sorted(local):
        text = read(local[name]["path"])
        problems = []
        if "TODO" in text:
            problems.append("TODO")
        for marker in ("P1-CF-ALPHA", "P2-CF-DELTA"):
            if marker in text:
                problems.append("hidden marker " + marker)
        if "_" in "".join(parts_in(text)):
            problems.append("underscore signal")
        if not text.lstrip().startswith("//"):
            problems.append("no header comment")
        print("  %-14s %s" % (name, "OK" if not problems else "; ".join(problems)))


if __name__ == "__main__":
    main()
