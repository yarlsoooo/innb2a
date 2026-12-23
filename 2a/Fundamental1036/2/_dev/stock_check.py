"""Lead's independent reference-model checker for Project 2 (StockFlow).

Builds a stateful Python model of the coursework specification, generates
random sequences of reset / direct-load / sequential-load / probe operations,
runs them on the real nand2tetris Hardware Simulator and compares every
observed output row with the model.

Usage:  python _dev/stock_check.py [nseq] [seed]
"""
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

COLUMNS = ["itemID", "unitCost", "quantity", "address", "load", "probe",
           "sequential", "reset", "op", "packSize",
           "outID", "outCost", "outQuantity", "outAddress", "result",
           "quotient", "remainder", "found", "overflow", "divZero"]


def s16(v):
    v &= 0xFFFF
    return v - 0x10000 if v & 0x8000 else v


def u16(v):
    return v & 0xFFFF


ZERO_OUT = dict(outID=0, outCost=0, outQuantity=0, outAddress=0, result=0,
                quotient=0, remainder=0, found=0, overflow=0, divZero=0)


class StockFlow:
    def __init__(self):
        self.id = [0] * 8
        self.cost = [0] * 8
        self.qty = [0] * 8
        self.valid = [0] * 8
        self.ptr = 0

    # ---- clock edge -----------------------------------------------------
    def clock(self, itemID, unitCost, quantity, address, load,
              sequential, reset):
        itemID, unitCost, quantity = u16(itemID), u16(unitCost), quantity & 0xFF
        if reset:
            self.valid = [0] * 8
            self.ptr = 0
            return
        if not load:
            return
        if sequential:
            target = None
            for k in range(8):
                a = (self.ptr + k) % 8
                if not self.valid[a]:
                    target = a
                    break
            if target is None:
                target = self.ptr
            self.id[target] = itemID
            self.cost[target] = unitCost
            self.qty[target] = quantity
            self.valid[target] = 1
            self.ptr = (target + 1) % 8
        else:
            a = address & 7
            self.id[a] = itemID
            self.cost[a] = unitCost
            self.qty[a] = quantity
            self.valid[a] = 1

    # ---- combinational probe -------------------------------------------
    def probe(self, itemID, address, sequential, op, packSize):
        itemID = u16(itemID)
        if op <= 2:                       # record level: 000, 001, 010
            if sequential:
                sel = None
                for i in range(8):
                    if self.valid[i] and self.id[i] == itemID:
                        sel = i
                        break
            else:
                sel = address & 7
            if sel is None or not self.valid[sel]:
                return dict(ZERO_OUT)
            r = dict(ZERO_OUT)
            r["found"] = 1
            r["outID"] = s16(self.id[sel])
            r["outCost"] = s16(self.cost[sel])
            r["outQuantity"] = self.qty[sel]
            r["outAddress"] = sel
            if op == 1:                   # unitCost * quantity
                prod = self.cost[sel] * self.qty[sel]
                r["result"] = s16(prod)
                r["overflow"] = int(prod > 65535)
            elif op == 2:                 # packaging division
                if (packSize & 0xFF) == 0:
                    r["divZero"] = 1
                else:
                    q, rem = divmod(self.qty[sel], packSize & 0xFF)
                    r["quotient"] = s16(q)
                    r["remainder"] = s16(rem)
                    r["result"] = s16(q + (1 if rem else 0))
            return r
        # global operations 011..110 (111 is reserved -> all zero)
        r = dict(ZERO_OUT)
        valid = [i for i in range(8) if self.valid[i]]
        if op == 3:
            r["result"] = len(valid)
        elif op == 4:
            r["result"] = sum(self.qty[i] for i in valid)
        elif op == 5:
            total = sum(self.cost[i] * self.qty[i] for i in valid)
            r["result"] = s16(total)
            r["overflow"] = int(total > 65535)
        elif op == 6:
            num = sum(self.cost[i] * self.qty[i] for i in valid)
            den = sum(self.qty[i] for i in valid)
            if den == 0:
                r["divZero"] = 1
            else:
                q, rem = divmod(num, den)
                r["quotient"] = s16(q)
                r["remainder"] = s16(rem)
                r["result"] = s16(q)
        return r


def rnd16(rng):
    choice = rng.random()
    if choice < 0.25:
        return rng.choice([0, 1, -1, 2, -2, 255, 256, 32767, -32768,
                           65535 - 65536, 1234, -1234])
    return rng.randint(-32768, 32767)


def rnd_qty(rng):
    if rng.random() < 0.4:
        return rng.choice([0, 1, 2, 3, 7, 127, 128, 254, 255])
    return rng.randint(0, 255)


def build_sequence(rng, nsteps):
    """Return (commands, expected rows), interleaved so expectations match the
    model state at the moment each row is printed."""
    m = StockFlow()
    cmds = []
    exps = []

    def clock_cmd(reset=0, load=0, sequential=0, address=0,
                  itemID=0, unitCost=0, quantity=0):
        inp = dict(itemID=itemID, unitCost=unitCost, quantity=quantity,
                   address=address, load=load, probe=0,
                   sequential=sequential, reset=reset, op=0, packSize=0)
        cmds.append(("clock", inp))
        exps.append(dict(ZERO_OUT))     # probe = 0 -> every output is 0
        m.clock(itemID, unitCost, quantity, address, load, sequential, reset)

    clock_cmd(reset=1)
    for _ in range(nsteps):
        r = rng.random()
        if r < 0.28:                                   # direct load
            clock_cmd(load=1, sequential=0, address=rng.randrange(8),
                      itemID=rnd16(rng), unitCost=rnd16(rng),
                      quantity=rnd_qty(rng))
        elif r < 0.56:                                 # sequential load
            clock_cmd(load=1, sequential=1, address=rng.randrange(8),
                      itemID=rnd16(rng), unitCost=rnd16(rng),
                      quantity=rnd_qty(rng))
        elif r < 0.64:                                 # reset
            clock_cmd(reset=1)
        else:                                          # probe batch
            valid = [i for i in range(8) if m.valid[i]]
            for _ in range(rng.randint(1, 8)):
                op = rng.randrange(8)
                seq = rng.randrange(2)
                if seq and valid and rng.random() < 0.7:
                    probe_id = s16(m.id[rng.choice(valid)])
                elif valid and rng.random() < 0.4:
                    probe_id = s16(m.id[rng.choice(valid)])
                else:
                    probe_id = rnd16(rng)
                pack = rng.choice([0, 1, 2, 3, 4, 7, 8, 255]) \
                    if rng.random() < 0.5 else rng.randint(0, 255)
                inp = dict(itemID=probe_id, unitCost=0,
                           quantity=0, address=rng.randrange(8), load=0,
                           probe=1, sequential=seq, reset=0, op=op,
                           packSize=pack)
                cmds.append(("probe", inp))
                exps.append(m.probe(probe_id, inp["address"], seq, op, pack))
    return cmds, exps


def fmt_set(inp):
    keys = ["itemID", "unitCost", "quantity", "address", "load", "probe",
            "sequential", "reset", "op", "packSize"]
    return ", ".join("set %s %d" % (k, inp[k]) for k in keys)


def main():
    nseq = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1036
    rng = random.Random(seed)

    os.makedirs(RUNDIR, exist_ok=True)
    sources = ["StockFlow.hdl"] + \
        [os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "Sf*.hdl"))]
    for src in sources:
        shutil.copyfile(os.path.join(ROOT, src), os.path.join(RUNDIR, src))

    tst = os.path.join(RUNDIR, "sfrand.tst")
    out = os.path.join(RUNDIR, "sfrand.out")
    rows = []                       # list of expected dicts, in output order
    with open(tst, "w", encoding="ascii") as f:
        f.write("load StockFlow.hdl,\n")
        f.write("output-file sfrand.out,\n")
        f.write("output-list " + " ".join("%s%%D1.12.1" % c for c in COLUMNS) + ";\n")
        for seq in range(nseq):
            cmds, exps = build_sequence(rng, rng.randint(6, 28))
            for (kind, inp), exp in zip(cmds, exps):
                rows.append(exp)
                if kind == "clock":
                    f.write(fmt_set(inp) + ", tick, tock, output;\n")
                else:
                    f.write(fmt_set(inp) + ", eval, output;\n")
    if os.path.exists(out):
        os.remove(out)
    print("running %d sequences, %d output rows ..." % (nseq, len(rows)),
          flush=True)
    proc = subprocess.run([SIM, tst], capture_output=True, text=True, shell=True)
    text = (proc.stdout or "") + (proc.stderr or "")
    if any(k in text for k in ("Exception", "Illegal", "Can't", "widths", "not found")):
        print(text[:6000])
        return 2

    got = []
    with open(out, "r", encoding="ascii") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            try:
                got.append([int(c) for c in cells])
            except ValueError:
                continue                # header row
    bad = 0
    if len(got) != len(rows):
        print("row count mismatch: got %d want %d" % (len(got), len(rows)))
    for idx, (g, w) in enumerate(zip(got, rows)):
        want = [w[c] for c in COLUMNS[10:]]
        if g[10:] != want:
            bad += 1
            if bad <= 25:
                print("MISMATCH row %d: inputs %s" % (idx, g[:10]))
                for c, gv, wv in zip(COLUMNS[10:], g[10:], want):
                    if gv != wv:
                        print("    %s got=%d want=%d" % (c, gv, wv))
    print("rows checked: %d, mismatches: %d" % (len(got), bad))
    return 1 if bad or len(got) != len(rows) else 0


if __name__ == "__main__":
    sys.exit(main())

