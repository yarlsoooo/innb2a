"""Standalone checker for the rewritten SfAdd32 (32-bit ripple-carry adder).

Boundary pairs + random pairs, run on the real nand2tetris Hardware Simulator,
compare (slo, shi) with (a+b) mod 2^32.
"""
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SIM = r"D:\nand2tetris\tools\HardwareSimulator.bat"
TST = os.path.join(HERE, "addcheck.tst")
OUT = os.path.join(HERE, "addcheck.out")

BOUND = [0x00000000, 0x00000001, 0x00000002, 0x00000003,
         0x00007FFF, 0x00008000, 0x0000FFFF, 0x00010000,
         0x00010001, 0x7FFFFFFF, 0x80000000, 0x80000001,
         0xFFFF0000, 0xFFFFFFFF, 0xFFFFFFFE, 0x12345678,
         0x9ABCDEF0, 0x55555555, 0xAAAAAAAA]

cases = [(a, b) for a in BOUND for b in BOUND]
random.seed(1036)
for _ in range(20000):
    cases.append((random.randrange(1 << 32), random.randrange(1 << 32)))


def signed16(v):
    v &= 0xFFFF
    return v - 0x10000 if v & 0x8000 else v


def split(v):
    return v & 0xFFFF, (v >> 16) & 0xFFFF


lines = ["load SfAdd32.hdl,",
         "output-file addcheck.out,",
         "output-list alo%D1.12.1 ahi%D1.12.1 blo%D1.12.1 bhi%D1.12.1 "
         "slo%D1.12.1 shi%D1.12.1;"]
for a, b in cases:
    alo, ahi = split(a)
    blo, bhi = split(b)
    lines.append("set alo %d, set ahi %d, set blo %d, set bhi %d, eval, output;"
                 % (signed16(alo), signed16(ahi), signed16(blo), signed16(bhi)))
with open(TST, "w", encoding="ascii", newline="\n") as f:
    f.write("\n".join(lines) + "\n")

if os.path.exists(OUT):
    os.remove(OUT)
proc = subprocess.run([SIM, TST], cwd=HERE, capture_output=True, text=True,
                      shell=True)
console = (proc.stdout or "") + (proc.stderr or "")
print(console.strip()[:2000])
if not os.path.exists(OUT):
    print("FAIL: no output file")
    sys.exit(2)

rows = []
with open(OUT, encoding="ascii", errors="replace") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 6:
            continue
        try:
            rows.append(tuple(int(c) for c in cells))
        except ValueError:
            continue

bad = 0
for (alo_s, ahi_s, blo_s, bhi_s, slo_s, shi_s), (a, b) in zip(rows, cases):
    alo, ahi = alo_s & 0xFFFF, ahi_s & 0xFFFF
    blo, bhi = blo_s & 0xFFFF, bhi_s & 0xFFFF
    got = ((shi_s & 0xFFFF) << 16) | (slo_s & 0xFFFF)
    want = (a + b) & 0xFFFFFFFF
    if (alo, ahi, blo, bhi) != (a & 0xFFFF, (a >> 16) & 0xFFFF,
                                b & 0xFFFF, (b >> 16) & 0xFFFF):
        print("input mismatch at case", a, b)
        bad += 1
        break
    if got != want:
        bad += 1
        if bad <= 10:
            print("MISMATCH a=%08X b=%08X got=%08X want=%08X"
                  % (a, b, got, want))

print("cases=%d rows=%d mismatches=%d" % (len(cases), len(rows), bad))
sys.exit(0 if bad == 0 and len(rows) == len(cases) else 1)
