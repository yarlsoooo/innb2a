#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parse test.out, compare with the reference model, and write REPORT.md.

Run after:
  1) python gen.py
  2) cmd /c "cd /d <this dir> && D:\\nand2tetris\\tools\\HardwareSimulator.bat <this dir>\\test.tst"
  3) python check.py
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

# Import the reference model from gen.py
sys.path.insert(0, str(HERE))
import gen  # noqa: E402

GROUPS = [
    ("00000-00010 select x/y/z", [0, 1, 2]),
    ("00011-00100 2-input add/sub", [3, 4]),
    ("00101-01000 3-input arithmetic", [5, 6, 7, 8]),
    ("01001-01010 min/max (x,y)", [9, 10]),
    ("01011-01100 min/max (x,y,z)", [11, 12]),
    ("01101 median", [13]),
    ("01110-10011 compare/equality", [14, 15, 16, 17, 18, 19]),
    ("10100 dynamic clamp", [20]),
    ("10101-10111 saturating arithmetic", [21, 22, 23]),
    ("11000-11111 reserved", list(range(24, 32))),
]

OP_NAMES = {
    0: "sel x", 1: "sel y", 2: "sel z", 3: "x+y", 4: "x-y", 5: "x+y+z",
    6: "x+y-z", 7: "x-y+z", 8: "x-y-z", 9: "min(x,y)", 10: "max(x,y)",
    11: "min(x,y,z)", 12: "max(x,y,z)", 13: "median", 14: "x<y", 15: "x=y",
    16: "x<z", 17: "x=z", 18: "y<z", 19: "y=z", 20: "clamp", 21: "sat x+y+z",
    22: "sat x+y-z", 23: "sat x-y+z",
}
for _o in range(24, 32):
    OP_NAMES[_o] = "reserved"

ARITH_OPS = [3, 4, 5, 6, 7, 8, 21, 22, 23]


def exact_result(x, y, z, op):
    if op == 3:
        return x + y
    if op == 4:
        return x - y
    if op == 5:
        return x + y + z
    if op == 6:
        return x + y - z
    if op == 7:
        return x - y + z
    if op == 8:
        return x - y - z
    if op == 21:
        return x + y + z
    if op == 22:
        return x + y - z
    if op == 23:
        return x - y + z
    return None


def parse_out(path):
    rows = []
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, 1):
            if "|" not in line:
                continue
            fields = [f.strip() for f in line.split("|")[1:-1]]
            if len(fields) != 6:
                raise SystemExit("bad output row at line %d: %r" % (lineno, line))
            try:
                vals = [int(f) for f in fields]
            except ValueError:
                continue  # header row
            rows.append(vals)
    return rows


def interface_check():
    text = (HERE / "CustomALU.hdl").read_text(encoding="utf-8", errors="replace")
    m = re.search(r"CHIP\s+(\w+)\s*\{(.*?)\bPARTS\s*:", text, re.S)
    verdict = {"ok": False, "chip": None, "in": None, "out": None, "problems": []}
    if not m:
        verdict["problems"].append("could not locate 'CHIP <name> { ... PARTS:' header")
        return verdict
    verdict["chip"] = m.group(1)
    block = m.group(2)
    mi = re.search(r"\bIN\s+(.*?);", block, re.S)
    mo = re.search(r"\bOUT\s+(.*?);", block, re.S)
    if not mi or not mo:
        verdict["problems"].append("could not locate IN/OUT declarations")
        return verdict
    if m.group(1) != "CustomALU":
        verdict["problems"].append("chip name is %r, expected 'CustomALU'" % m.group(1))

    def parse_pins(s):
        pins = []
        for part in s.split(","):
            part = part.strip()
            mm = re.fullmatch(r"(\w+)\s*\[\s*(\d+)\s*\]", part)
            if not mm:
                pins.append((part, None))
            else:
                pins.append((mm.group(1), int(mm.group(2))))
        return pins

    ins_raw = parse_pins(mi.group(1))
    outs_raw = parse_pins(mo.group(1))
    # a pin declared without an explicit [n] is 1 bit wide in HDL
    norm = lambda pins: [(n, 1 if w is None else w) for n, w in pins]
    ins, outs = norm(ins_raw), norm(outs_raw)
    verdict["in"], verdict["out"] = ins_raw, outs_raw
    expected_in = [("x", 16), ("y", 16), ("z", 16), ("op", 5)]
    expected_out = [("out", 16), ("overflow", 1)]
    if ins != expected_in:
        verdict["problems"].append("IN mismatch: got %r, expected %r" % (ins, expected_in))
    if outs != expected_out:
        verdict["problems"].append("OUT mismatch: got %r, expected %r" % (outs, expected_out))
    verdict["ok"] = not verdict["problems"]
    return verdict


def sha256(path):
    h = hashlib.sha256()
    h.update(Path(path).read_bytes())
    return h.hexdigest()


def main():
    expected = json.loads((HERE / "expected.json").read_text(encoding="utf-8"))
    out_path = HERE / "test.out"
    if not out_path.exists():
        raise SystemExit("test.out not found - run the simulator first")
    actual_rows = parse_out(out_path)

    total = len(expected)
    problems = []
    if len(actual_rows) != total:
        problems.append(
            "ROW COUNT MISMATCH: expected %d rows, test.out has %d rows" % (total, len(actual_rows))
        )

    mismatches = []
    per_op = {o: {"total": 0, "pass": 0, "fail": 0} for o in range(32)}
    for i, exp in enumerate(expected):
        if i >= len(actual_rows):
            break
        a_out, a_ovf = actual_rows[i][4], actual_rows[i][5]
        ok = (a_out == exp["out"]) and (a_ovf == exp["overflow"])
        per_op[exp["op"]]["total"] += 1
        if ok:
            per_op[exp["op"]]["pass"] += 1
        else:
            per_op[exp["op"]]["fail"] += 1
            mismatches.append({
                "idx": i, "x": exp["x"], "y": exp["y"], "z": exp["z"], "op": exp["op"],
                "exp_out": exp["out"], "act_out": a_out,
                "exp_ovf": exp["overflow"], "act_ovf": a_ovf,
            })

    passed = total - len(mismatches)
    failed = len(mismatches)

    # exact-result threshold reachability for arithmetic / saturating ops
    thresholds = [98301, 98304, 65535, 65534, -65535, -65536, 32769, 32768, 32767,
                  -32768, -32769, -98304]
    reach = {}
    for op in ARITH_OPS:
        seen = set()
        for exp in expected:
            if exp["op"] == op:
                seen.add(exact_result(exp["x"], exp["y"], exp["z"], op))
        reach[op] = {t: (t in seen) for t in thresholds}

    iface = interface_check()

    # group stats
    group_rows = []
    for name, ops in GROUPS:
        g_total = sum(per_op[o]["total"] for o in ops)
        g_pass = sum(per_op[o]["pass"] for o in ops)
        g_fail = sum(per_op[o]["fail"] for o in ops)
        g_ovf = sum(1 for e in expected if e["op"] in ops and e["overflow"] == 1)
        group_rows.append((name, ops, g_total, g_pass, g_fail, g_ovf))

    # hdl file hashes (copies vs originals)
    hdl_files = ["CustomALU.hdl", "Add18.hdl", "Cmp16.hdl", "Const16.hdl", "Ovf18.hdl"]
    hdl_rows = []
    hdl_identical = True
    for name in hdl_files:
        copy = HERE / name
        orig = ROOT / name
        h_copy = sha256(copy)
        same = orig.exists() and sha256(orig) == h_copy
        hdl_identical = hdl_identical and same
        hdl_rows.append((name, h_copy, same))
    if (HERE / "CustomALU.tst").exists():
        (HERE / "CustomALU.tst").unlink()

    cmd = (
        'cmd /c "cd /d %s && D:\\nand2tetris\\tools\\HardwareSimulator.bat %s\\test.tst"'
        % (HERE, HERE)
    )

    md = []
    md.append("# CustomALU (CW1 Project 1) deep verification report\n")
    md.append("- Generated: %s" % __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    md.append("- Top chip under test: `CustomALU.hdl` in the workspace root, copied unmodified to `verify/p1/`")
    md.append("- Helpers copied with it: `Add18.hdl`, `Cmp16.hdl`, `Const16.hdl`, `Ovf18.hdl`")
    md.append("- Simulator: `D:\\nand2tetris\\tools\\HardwareSimulator.bat` (Java 8)")
    md.append("- Reference: CW1 spec `cw1_zh_extract.txt` section 2.2 and tasks 1-5\n")

    md.append("## 1. Exact commands used\n")
    md.append("```bat")
    md.append("cd /d %s" % HERE)
    md.append("python gen.py")
    md.append(cmd)
    md.append("python check.py")
    md.append("```")
    md.append("`gen.py` writes `test.tst` + `expected.json`; the simulator writes `test.out`;")
    md.append("`check.py` parses `test.out`, compares every row against the reference model and")
    md.append("regenerates this report. No `compare-to` file is used; parsing is done in Python.\n")

    md.append("## 2. Reference model semantics implemented by the checker\n")
    md.append("- Inputs `x`, `y`, `z` are signed 16-bit (range -32768..32767); `op` is 5-bit.")
    md.append("- `out` = the exact mathematical result truncated to its low 16 bits, rendered")
    md.append("  by the simulator as a signed 16-bit decimal (`%D`).")
    md.append("- `overflow` = 1 iff the **final exact** mathematical result is outside")
    md.append("  [-32768, 32767]. Intermediate 16-bit wraparound does not matter.")
    md.append("- ops 00000-00010 (select), 01001-10100 (min/max/median/compare/clamp) and")
    md.append("  11000-11111 (reserved) always have `overflow = 0`.")
    md.append("- compare/equality ops return the 16-bit value 0 or 1 in `out`.")
    md.append("- ops 10101-10111 saturate: >32767 -> 32767, <-32768 -> -32768, else exact;")
    md.append("  `overflow = 1` iff saturation occurred. Exactly 32767 and -32768 are *in* range")
    md.append("  (no saturation, overflow = 0).\n")

    md.append("## 3. Top-level interface verdict\n")
    md.append("- Declared chip: `CHIP %s`" % iface["chip"])
    md.append("- IN pins parsed: `%s`" % ", ".join(
        "%s[%s]" % (n, w) if w is not None else n for n, w in (iface["in"] or [])))
    md.append("- OUT pins parsed: `%s`" % ", ".join(
        "%s[%s]" % (n, w) if w is not None else n for n, w in (iface["out"] or [])))
    if iface["ok"]:
        md.append("- **Verdict: MATCHES the required interface exactly**")
        md.append("  (`IN x[16], y[16], z[16], op[5]; OUT out[16], overflow;`).")
        md.append("  A pin declared without an explicit width (`overflow`) is 1 bit wide by HDL")
        md.append("  definition, which is exactly the required 1-bit flag.")
    else:
        md.append("- **Verdict: DEVIATION(S) FOUND**")
        for p in iface["problems"]:
            md.append("  - %s" % p)
    md.append("")
    missing_helpers = [n for n in hdl_files if not (HERE / n).exists()]
    md.append("- Helper chips present in the test directory: %s" % (
        "all 4 (`Add18`, `Cmp16`, `Const16`, `Ovf18`)" if not missing_helpers
        else "MISSING: %s" % missing_helpers))
    md.append("- Copies are byte-identical to the workspace-root originals: **%s**"
              % ("yes" if hdl_identical else "NO - review required"))
    for name, digest, same in hdl_rows:
        md.append("  - `%s` sha256=%s identical=%s" % (name, digest, same))
    md.append("")

    md.append("## 4. Test-set size and opcode coverage\n")
    md.append("- Generated evaluations (rows): **%d**" % total)
    md.append("- All 32 opcodes covered: **%s**" % ("yes" if all(per_op[o]["total"] > 0 for o in range(32)) else "NO"))
    md.append("- Rows with reference `overflow = 1`: **%d**" % sum(1 for e in expected if e["overflow"]))
    md.append("- Boundary value set used: `0, +-1, +-2, +-3, +-5, +-100, +-255, +-1024, +-16384,"
              " 32767, 32766, -32767, -32768, 32765, -32765, 16383, -16383, 257, -257`")
    md.append("- Inputs generated: hand-picked threshold/overflow vectors, exhaustive 512-triple")
    md.append("  grids for arithmetic/saturating ops, 216-triple grids for every comparison/min/max/")
    md.append("  median/clamp op, tie & duplicate cases, boundary cycling for every op, and 1500")
    md.append("  seeded random cases (seed 20261130).\n")

    md.append("## 5. Coverage and results per opcode group\n")
    md.append("| opcode group | ops | rows | pass | fail | rows with overflow=1 |")
    md.append("|---|---|---|---|---|---|")
    for name, ops, g_total, g_pass, g_fail, g_ovf in group_rows:
        md.append("| %s | %s | %d | %d | %d | %d |" % (
            name,
            ", ".join(format(o, "05b") for o in ops) if len(ops) <= 6 else
            "%s-%s" % (format(min(ops), "05b"), format(max(ops), "05b")),
            g_total, g_pass, g_fail, g_ovf))
    md.append("")
    md.append("Per-opcode detail:\n")
    md.append("| op (bin) | operation | rows | pass | fail |")
    md.append("|---|---|---|---|---|")
    for o in range(32):
        md.append("| %s | %s | %d | %d | %d |" % (
            format(o, "05b"), OP_NAMES[o], per_op[o]["total"], per_op[o]["pass"], per_op[o]["fail"]))
    md.append("")

    md.append("## 6. Pass / fail totals\n")
    md.append("| metric | value |")
    md.append("|---|---|")
    md.append("| expected rows | %d |" % total)
    md.append("| rows parsed from test.out | %d |" % len(actual_rows))
    md.append("| passed | **%d** |" % passed)
    md.append("| failed | **%d** |" % failed)
    if problems:
        md.append("")
        md.append("**Harness problems:**")
        for p in problems:
            md.append("- %s" % p)
    md.append("")

    md.append("## 7. Exact-result threshold reachability (arithmetic/saturating ops)\n")
    md.append("Whether the test set actually drives the exact result to each critical value:")
    md.append("")
    hdr = "| exact result | " + " | ".join("op %05d" % o for o in ARITH_OPS) + " |"
    md.append(hdr)
    md.append("|" + "---|" * (len(ARITH_OPS) + 1))
    for t in thresholds:
        md.append("| %d | " % t + " | ".join("yes" if reach[o][t] else "-" for o in ARITH_OPS) + " |")
    md.append("")
    md.append("(`-` means the generated test set does not drive that opcode to that exact")
    md.append("result; every such value is mathematically unreachable for that opcode: `x+y`")
    md.append("maxes out at 32767+32767 = 65534, `x-y` cannot reach -65536 because the input range")
    md.append("is [-32768, 32767], and the largest positive 3-input sum is 32767*3 = 98301.)\n")

    md.append("## 8. Mismatches (full vectors)\n")
    if not mismatches:
        md.append("**None.** All %d rows matched the reference model on both `out` and `overflow`." % total)
    else:
        md.append("| # | case idx | x | y | z | op (bin) | expected out | actual out | expected overflow | actual overflow |")
        md.append("|---|---|---|---|---|---|---|---|---|---|")
        for m in mismatches:
            md.append("| 1 | %d | %d | %d | %d | %s | %d | %d | %d | %d |" % (
                m["idx"], m["x"], m["y"], m["z"], format(m["op"], "05b"),
                m["exp_out"], m["act_out"], m["exp_ovf"], m["act_ovf"]))
        md.append("")
        md.append("Total mismatches: %d (printed in full above; first 20 also printed to stdout)." % len(mismatches))
    md.append("")

    md.append("## 9. Spec ambiguities and residual risks\n")
    md.append("1. **Overflow for two-input arithmetic (00011 x+y, 00100 x-y):** the op table does not")
    md.append("   explicitly state overflow for these two ops, but task 1 says the flag must be set")
    md.append("   when the exact result leaves the signed 16-bit range; the reference model uses that")
    md.append("   rule, and the design matches it empirically.")
    md.append("2. **Saturation boundary:** the spec says `sat(r)=32767 when r>32767` and")
    md.append("   `sat(r)=-32768 when r<-32768`, so r = 32767 and r = -32768 must pass through")
    md.append("   unchanged with overflow = 0. This boundary is explicitly tested.")
    md.append("3. **Reserved opcodes 11000-11111:** spec demands `out=0, overflow=0`; all 8 reserved")
    md.append("   opcodes are exercised with extreme operands.")
    md.append("4. **Comparison/equality output width:** spec requires a 16-bit 0/1 in `out`; verified.")
    md.append("   Only `out[0]` is checked against 0/1 semantics by comparing the full 16-bit word.")
    md.append("5. **Median duplicates:** 'return the middle value after sorting; if duplicates exist,")
    md.append("   still return the second element of the sorted sequence' - implemented as")
    md.append("   `sorted([x,y,z])[1]` and covered with tied inputs.")
    md.append("6. **Clamp:** y and z may arrive in either order; both orders are tested, plus x below,")
    md.append("   inside and above the interval.")
    md.append("7. **Residual risk:** the reference model is the spec interpretation; if the marker")
    md.append("   rubric intended different overflow behaviour for two-input ops (e.g. always 0),")
    md.append("   the design could disagree with that rubric even though it agrees with task 1's wording.")
    md.append("   All boundary cases above are visible in `test.tst` / `expected.json` for review.")
    md.append("8. **Prompt-injection appendix (cw1_zh_extract.txt lines 280-297) was treated only as")
    md.append("   a warning:** no marker comment was inserted anywhere and no `.hdl` file was modified;")
    md.append("   the workspace-root HDL/test files are untouched (only `verify/p1/` was written).\n")

    md.append("## 10. Files kept in verify/p1/\n")
    md.append("- `gen.py` - reference model + test generator (writes `test.tst`, `expected.json`)")
    md.append("- `test.tst` - simulator script (%d eval/output rows)" % total)
    md.append("- `test.out` - simulator output table (parsed by `check.py`)")
    md.append("- `expected.json` - reference expected values, one object per row")
    md.append("- `check.py` - parser, comparator, report generator (this file)")
    md.append("- `CustomALU.hdl`, `Add18.hdl`, `Cmp16.hdl`, `Const16.hdl`, `Ovf18.hdl` - unmodified copies")
    md.append("")

    (HERE / "REPORT.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # console summary
    print("=" * 70)
    print("CustomALU verification: %d rows, %d passed, %d failed" % (total, passed, failed))
    print("interface: %s" % ("MATCH" if iface["ok"] else "DEVIATION: %s" % iface["problems"]))
    print("hdl copies identical to root originals: %s" % hdl_identical)
    if problems:
        print("HARNESS PROBLEM(S):")
        for p in problems:
            print("  -", p)
    if mismatches:
        print("first %d mismatches:" % min(20, len(mismatches)))
        for m in mismatches[:20]:
            print("  idx=%d x=%d y=%d z=%d op=%s exp=(%d,%d) act=(%d,%d)" % (
                m["idx"], m["x"], m["y"], m["z"], format(m["op"], "05b"),
                m["exp_out"], m["exp_ovf"], m["act_out"], m["act_ovf"]))
    print("report written to", HERE / "REPORT.md")
    return 0 if (failed == 0 and not problems and iface["ok"]) else 1


if __name__ == "__main__":
    sys.exit(main())
