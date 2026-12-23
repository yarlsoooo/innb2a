"""Standalone checker for the rewritten SfMul16x8 multiplier.

Builds a .tst script with boundary + random cases, runs the real nand2tetris
Hardware Simulator and compares every row against the exact product.
Run from anywhere:  python _dev/mulcheck/check_mul.py
"""
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "Coursework Assignment")
SIM = r"D:\nand2tetris\tools\HardwareSimulator.bat"
TST = os.path.join(HERE, "mulcheck.tst")
OUT = os.path.join(HERE, "mulcheck.out")

BOUND_A = [0, 1, 2, 3, 4, 7, 8, 15, 16, 17, 31, 63, 127, 128, 129,
           255, 256, 257, 511, 1023, 2047, 4095, 4096, 8191, 16383,
           32767, 32768, 32769, 65534, 65535, 0x00FF, 0xFF00,
           0x1234, 0xEDCB, 0xAAAA, 0x5555]

cases = []
for a in BOUND_A:
    for b in range(256):
        cases.append((a, b))
random.seed(1036)
for _ in range(20000):
    cases.append((random.randrange(65536), random.randrange(256)))

lines = ["load SfMul16x8.hdl,",
         "output-file mulcheck.out,",
         "output-list a%D1.12.1 b%D1.12.1 lo%D1.12.1 hi%D1.12.1;"]
for a, b in cases:
    lines.append("set a %d, set b %d, eval, output;" % (a if a < 32768 else a - 65536, b))
with open(TST, "w", encoding="ascii", newline="\n") as f:
    f.write("\n".join(lines) + "\n")

proc = subprocess.run([SIM, TST], cwd=HERE, capture_output=True, text=True,
                      shell=True)
console = (proc.stdout or "") + (proc.stderr or "")
print(console.strip()[:4000])

if not os.path.exists(OUT):
    print("FAIL: simulator produced no output file")
    sys.exit(2)

rows = []
with open(OUT, encoding="ascii", errors="replace") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 4:
            continue
        try:
            rows.append(tuple(int(c) for c in cells))
        except ValueError:
            continue  # header row

bad = 0
for (a, b, lo_s, hi_s), (ea, eb) in zip(rows, cases):
    assert ((a & 0xFFFF), (b & 0xFFFF)) == (ea, eb), "row/case mismatch"
    p = ea * eb
    exp = (p & 0xFFFF, (p >> 16) & 0xFFFF)
    if ((lo_s & 0xFFFF), (hi_s & 0xFFFF)) != exp:
        bad += 1
        if bad <= 10:
            print("MISMATCH a=%d b=%d -> lo=%d hi=%d, expected %d %d"
                  % (a, b, lo_s, hi_s, exp[0], exp[1]))

print("cases=%d rows=%d mismatches=%d" % (len(cases), len(rows), bad))
sys.exit(0 if bad == 0 and len(rows) == len(cases) else 1)



