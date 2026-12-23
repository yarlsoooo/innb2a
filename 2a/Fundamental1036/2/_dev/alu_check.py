"""Independent reference-model checker for Project 1 (CustomALU).

Generates a large .tst script, runs it on the real nand2tetris Hardware
Simulator, parses the produced .out file and compares every row against an
independent Python model of the coursework specification.

Because the simulator resolves chips relative to the .tst directory, the ALU
sources are copied into _dev/run_alu/ before each run (this also guarantees we
test exactly the current sources).

Usage:  python _dev/alu_check.py [nrandom]
"""
import os
import random
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RUNDIR = os.path.join(HERE, "run_alu")
SIM = r"D:\nand2tetris\tools\HardwareSimulator.bat"
SOURCES = ["CustomALU.hdl", "Add18.hdl", "Ovf18.hdl", "Cmp16.hdl", "Const16.hdl"]


def s16(v):
    v &= 0xFFFF
    return v - 0x10000 if v & 0x8000 else v


def model(x, y, z, op):
    """Return (out, overflow) exactly as specified in the coursework PDF."""
    if op <= 2:
        return [x, y, z][op], 0
    if op in (3, 4, 5, 6, 7, 8):
        r = {3: x + y, 4: x - y, 5: x + y + z,
             6: x + y - z, 7: x - y + z, 8: x - y - z}[op]
        return s16(r), int(not -32768 <= r <= 32767)
    if op == 9:
        return min(x, y), 0
    if op == 10:
        return max(x, y), 0
    if op == 11:
        return min(x, y, z), 0
    if op == 12:
        return max(x, y, z), 0
    if op == 13:
        return sorted([x, y, z])[1], 0
    if op == 14:
        return int(x < y), 0
    if op == 15:
        return int(x == y), 0
    if op == 16:
        return int(x < z), 0
    if op == 17:
        return int(x == z), 0
    if op == 18:
        return int(y < z), 0
    if op == 19:
        return int(y == z), 0
    if op == 20:
        low, high = min(y, z), max(y, z)
        if x < low:
            return low, 0
        if x > high:
            return high, 0
        return x, 0
    if op in (21, 22, 23):
        r = {21: x + y + z, 22: x + y - z, 23: x - y + z}[op]
        if r > 32767:
            return 32767, 1
        if r < -32768:
            return -32768, 1
        return r, 0
    return 0, 0


def build_cases(nrandom):
    edge = [0, 1, -1, 2, -2, 3, 32767, -32768, 16384, -16384, 12345, -12345]
    cases = []
    for x in edge:
        for y in edge:
            for z in edge:
                for op in range(32):
                    cases.append((x, y, z, op))
    rng = random.Random(1036)
    for _ in range(nrandom):
        x = rng.randint(-32768, 32767)
        y = rng.randint(-32768, 32767)
        z = rng.randint(-32768, 32767)
        for op in range(32):
            cases.append((x, y, z, op))
    return cases


def main():
    nrandom = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    cases = build_cases(nrandom)
    os.makedirs(RUNDIR, exist_ok=True)
    for src in SOURCES:
        shutil.copyfile(os.path.join(ROOT, src), os.path.join(RUNDIR, src))
    tst = os.path.join(RUNDIR, "alurand.tst")
    out = os.path.join(RUNDIR, "alurand.out")
    with open(tst, "w", encoding="ascii") as f:
        f.write("load CustomALU.hdl,\n")
        f.write("output-file alurand.out,\n")
        f.write("output-list x%D1.12.1 y%D1.12.1 z%D1.12.1 op%D1.12.1 "
                "out%D1.12.1 overflow%D1.12.1;\n")
        for (x, y, z, op) in cases:
            f.write("set x %d, set y %d, set z %d, set op %d, eval, output;\n"
                    % (x, y, z, op))
    if os.path.exists(out):
        os.remove(out)
    print("running simulator on %d cases ..." % len(cases), flush=True)
    proc = subprocess.run([SIM, tst], capture_output=True, text=True, shell=True)
    text = (proc.stdout or "") + (proc.stderr or "")
    if any(k in text for k in ("Exception", "Illegal", "Can't", "widths", "not found")):
        print(text[:4000])
        return 2
    bad = 0
    checked = 0
    with open(out, "r", encoding="ascii") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) != 6 or not cells[0].lstrip("-").isdigit():
                continue  # header row
            x, y, z, op, o, ov = (int(c) for c in cells)
            exp, expov = model(x, y, z, op)
            checked += 1
            if (o, ov) != (exp, expov):
                bad += 1
                if bad <= 20:
                    print("MISMATCH x=%d y=%d z=%d op=%d got=(%d,%d) want=(%d,%d)"
                          % (x, y, z, op, o, ov, exp, expov))
    print("rows checked: %d, mismatches: %d" % (checked, bad))
    if checked != len(cases):
        print("WARNING: expected %d rows, parsed %d" % (len(cases), checked))
    return 1 if bad or checked != len(cases) else 0


if __name__ == "__main__":
    sys.exit(main())

