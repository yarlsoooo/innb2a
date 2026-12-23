"""Adversarial verification driver for Project 1 (CustomALU).

Generates .tst stimulus, runs the real nand2tetris Hardware Simulator headless
on files placed in this directory (simulator resolves chip .hdl relative to the
.tst directory), parses the produced .out and compares every row against the
independent reference model in refalu.py.

No delimiter-underscore names (simulator tokenizer rejects '_').
"""
import os
import random
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refalu

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SIM = r"D:\nand2tetris\tools\HardwareSimulator.bat"


def copy_hdls():
    """The simulator resolves chip .hdl files relative to the .tst directory.
    Refresh this directory from the deliverables in the root, deleting stale
    copies first (so a helper that was removed from the submission is not
    silently resolved from an old copy)."""
    for fn in os.listdir(HERE):
        if fn.lower().endswith(".hdl"):
            os.remove(os.path.join(HERE, fn))
    for fn in os.listdir(ROOT):
        if fn.lower().endswith(".hdl"):
            shutil.copy2(os.path.join(ROOT, fn), os.path.join(HERE, fn))

OPS = list(range(32))
HDR = ("|      x       |      y       |      z       |      op      |"
       "     out      |   overflow   |")

E9 = [0, 1, -1, 2, -2, 32767, -32768, 16384, -16384]
E13 = [0, 1, -1, 32767, -32768, 32766, -32767, 16384, -16384,
       16383, -16385, 21845, -21846]
ARITH3 = [5, 6, 7, 8, 21, 22, 23]
ARITH2 = [3, 4]


def build_suites():
    suites = {}

    # A: exhaustive over 9 edge values, every opcode
    A = []
    for x in E9:
        for y in E9:
            for z in E9:
                for op in OPS:
                    A.append((x, y, z, op))
    suites["alua"] = A

    # B: thousands of random triples, every opcode
    rng = random.Random(20261124)
    B = []
    pools = [
        lambda: rng.randint(-32768, 32767),
        lambda: rng.choice([-32768, -32767, -1, 0, 1, 32766, 32767]),
        lambda: rng.randint(-300, 300),
        lambda: rng.choice([16384, -16384, 16385, -16385, 21845, -21846]),
        lambda: rng.randint(30000, 32767),
        lambda: rng.randint(-32768, -30000),
    ]
    for _ in range(1600):
        x = rng.choice(pools)()
        y = rng.choice(pools)()
        z = rng.choice(pools)()
        # correlated triples that stress exact 3-input overflow cancellation
        if rng.random() < 0.3:
            v = rng.choice([-x, x, -x + rng.randint(-2, 2)])
            y = max(-32768, min(32767, v))
        for op in OPS:
            B.append((x, y, z, op))
    suites["alub"] = B

    # C: exhaustive near-boundary triples, arithmetic + saturating ops only
    C = []
    for x in E13:
        for y in E13:
            for z in E13:
                for op in ARITH3 + ARITH2:
                    C.append((x, y, z, op))
    # plus two-input add/sub directed pairs incl. exact overflow boundaries
    dir2 = [
        (32767, 1), (32767, 0), (32767, -1), (-32768, -1), (-32768, 0),
        (-32768, 32767), (32767, -32768), (-1, -32768), (0, -32768),
        (16384, 16383), (16384, 16384), (-16384, -16385), (12345, 21000),
        (-12345, -21000), (32767, 32767), (-32768, -32768),
    ]
    for (x, y) in dir2:
        for z in (0, 1, -1, 32767, -32768):
            for op in OPS:
                C.append((x, y, z, op))
    suites["aluc"] = C

    # D: exact 3-input overflow-cancellation corner cases (Task 2 emphasis)
    D = []
    corners = [
        (32767, 1, -1), (-32768, -1, 1), (32767, 32767, -32768),
        (-32768, -32768, 32767), (32767, 32767, -32767),
        (-32768, -32768, -32768), (-1, -1, -1), (1, 1, 1),
        (-32768, 32767, 1), (32767, -32768, -1), (16384, 16384, -16384),
        (-16384, -16384, 16384), (32767, 1, 32767), (-32768, -1, -32768),
        (30000, 30000, -30000), (-30000, -30000, 30000),
        (32767, -32768, 32767), (-32768, 32767, -32768),
    ]
    for (x, y, z) in corners:
        for op in OPS:
            D.append((x, y, z, op))
    suites["alud"] = D
    return suites


def write_tst(name, cases):
    tst = os.path.join(HERE, name + ".tst")
    out = name + ".out"
    with open(tst, "w", encoding="ascii", newline="\n") as f:
        f.write("load CustomALU.hdl,\n")
        f.write("output-file %s,\n" % out)
        f.write("output-list x%D1.12.1 y%D1.12.1 z%D1.12.1 op%D1.12.1 "
                "out%D1.12.1 overflow%D1.12.1;\n")
        for (x, y, z, op) in cases:
            assert -32768 <= x <= 32767 and -32768 <= y <= 32767 and \
                -32768 <= z <= 32767, "bad signed16 stimulus"
            assert 0 <= op <= 31
            f.write("set x %d, set y %d, set z %d, set op %d, eval, output;\n"
                    % (x, y, z, op))
    return tst, os.path.join(HERE, out)


def run_sim(tst):
    log = os.path.join(HERE, "simlog.txt")
    with open(log, "w", encoding="utf-8", errors="replace") as lf:
        r = subprocess.run([os.environ.get("COMSPEC", "cmd.exe"), "/c", SIM, tst],
                           cwd=HERE, stdout=lf, stderr=subprocess.STDOUT)
    with open(log, "r", encoding="utf-8", errors="replace") as lf:
        txt = lf.read()
    return r.returncode, txt


def parse_out(path, ncases):
    rows = []
    with open(path, "r", encoding="ascii", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("|"):
                continue
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) != 6:
                continue
            try:
                vals = [int(p) for p in parts]
            except ValueError:
                continue  # header row
            if line.replace(" ", "") == HDR.replace(" ", ""):
                continue
            rows.append(tuple(vals))
    return rows


def main():
    suites = build_suites()
    copy_hdls()
    which = sys.argv[1:] or list(suites)
    total_cases = 0
    total_bad = 0
    report = []
    for name in which:
        cases = suites[name]
        t0 = time.time()
        tst, outp = write_tst(name, cases)
        if os.path.exists(outp):
            os.remove(outp)
        rc, txt = run_sim(tst)
        dt = time.time() - t0
        if not os.path.exists(outp):
            print("%s: FAILED TO RUN rc=%d\n%s" % (name, rc, txt[-3000:]))
            total_bad += len(cases)
            report.append((name, len(cases), len(cases), "SIM ERROR"))
            continue
        rows = parse_out(outp, len(cases))
        bad = 0
        examples = []
        if len(rows) != len(cases):
            print("%s: row count mismatch: got %d expected %d"
                  % (name, len(rows), len(cases)))
        n = min(len(rows), len(cases))
        badops = {}
        for i in range(n):
            x, y, z, op = cases[i]
            got = (rows[i][4], rows[i][5])
            exp = refalu.alu_expected(x, y, z, op)
            if got != exp:
                bad += 1
                badops[op] = badops.get(op, 0) + 1
                if len(examples) < 25:
                    examples.append((i, x, y, z, op, exp, got))
        total_cases += n
        total_bad += bad
        print("%s: %d cases, %d mismatches, %.1fs  status=%s"
              % (name, n, bad, dt, "OK" if bad == 0 else "MISMATCH"))
        if bad:
            print("  mismatch ops:", sorted(badops.items()))
            for (i, x, y, z, op, exp, got) in examples:
                print("  case#%d x=%d y=%d z=%d op=%d (%s) expected out=%s ov=%s "
                      "got out=%s ov=%s"
                      % (i, x, y, z, op, format(op, "05b"), exp[0], exp[1],
                         got[0], got[1]))
        report.append((name, n, bad, "%.1fs" % dt))
    print("\nTOTAL: %d cases, %d mismatches" % (total_cases, total_bad))
    return total_bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
