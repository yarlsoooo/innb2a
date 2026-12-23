"""Reproduce the stock_check sequences while dumping all 8 record slots with
direct probes (op=000, sequential=0) after every clock step, to localise a
state divergence."""
import glob
import os
import random
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RUNDIR = os.path.join(HERE, "run_stock")
SIM = r"D:\nand2tetris\tools\HardwareSimulator.bat"
sys.path.insert(0, HERE)
from stock_check import StockFlow, build_sequence  # noqa: E402

COLUMNS = ["itemID", "unitCost", "quantity", "address", "load", "probe",
           "sequential", "reset", "op", "packSize",
           "outID", "outCost", "outQuantity", "outAddress", "result",
           "quotient", "remainder", "found", "overflow", "divZero"]
KEYS = COLUMNS[:10]


def fmt(inp):
    return ", ".join("set %s %d" % (k, inp[k]) for k in KEYS)


def main():
    nseq = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1036
    rng = random.Random(seed)
    m = StockFlow()
    lines = []          # (text, expected output dict, label)
    for seq in range(nseq):
        cmds, exps = build_sequence(rng, rng.randint(6, 28))
        for (kind, inp), exp in zip(cmds, exps):
            if kind == "clock":
                lines.append((fmt(inp) + ", tick, tock, output;",
                              dict(outID=0, outCost=0, outQuantity=0,
                                   outAddress=0, result=0, quotient=0,
                                   remainder=0, found=0, overflow=0,
                                   divZero=0), "seq%d clock" % seq))
                m.clock(inp["itemID"], inp["unitCost"], inp["quantity"],
                        inp["address"], inp["load"], inp["sequential"],
                        inp["reset"])
                for a in range(8):
                    pin = dict(itemID=0, unitCost=0, quantity=0, address=a,
                               load=0, probe=1, sequential=0, reset=0, op=0,
                               packSize=0)
                    lines.append((fmt(pin) + ", eval, output;",
                                  m.probe(0, a, 0, 0, 0),
                                  "seq%d dump addr%d" % (seq, a)))
            else:
                lines.append((fmt(inp) + ", eval, output;", exp,
                              "seq%d probe" % seq))

    os.makedirs(RUNDIR, exist_ok=True)
    for src in ["StockFlow.hdl"] + [os.path.basename(p) for p in
                                    glob.glob(os.path.join(ROOT, "Sf*.hdl"))]:
        shutil.copyfile(os.path.join(ROOT, src), os.path.join(RUNDIR, src))
    tst = os.path.join(RUNDIR, "sfdebug.tst")
    out = os.path.join(RUNDIR, "sfdebug.out")
    with open(tst, "w", encoding="ascii") as f:
        f.write("load StockFlow.hdl,\noutput-file sfdebug.out,\n")
        f.write("output-list " + " ".join("%s%%D1.12.1" % c for c in COLUMNS) + ";\n")
        for text, _, _ in lines:
            f.write(text + "\n")
    proc = subprocess.run([SIM, tst], capture_output=True, text=True, shell=True)
    txt = (proc.stdout or "") + (proc.stderr or "")
    if any(k in txt for k in ("Exception", "Illegal", "Can't", "widths")):
        print(txt[:4000])
        return 2
    got = []
    with open(out) as f:
        for line in f:
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            try:
                got.append([int(c) for c in cells])
            except ValueError:
                continue
    bad = 0
    for idx, (g, (_, exp, label)) in enumerate(zip(got, lines)):
        want = [exp[c] for c in COLUMNS[10:]]
        if g[10:] != want:
            bad += 1
            print("MISMATCH %s (row %d)" % (label, idx))
            print("  inputs:", dict(zip(KEYS, g[:10])))
            for c, gv, wv in zip(COLUMNS[10:], g[10:], want):
                if gv != wv:
                    print("  %s got=%d want=%d" % (c, gv, wv))
            if bad >= 8:
                break
    print("rows checked: %d, mismatches: %d" % (len(got), bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
