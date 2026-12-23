"""Adversarial stateful-random verification driver for Project 2 (StockFlow).

Builds one long .tst script (sequences separated by resets), runs the real
nand2tetris Hardware Simulator headless from this directory, then compares every
output row against the independent refsf model.

Usage:
  python gensf.py gen     -> write sfrand.tst + sfrand.expected.json only
  python gensf.py run     -> gen (if needed) + run simulator + compare
  python gensf.py         -> same as run

No underscores in generated file/token names (simulator tokenizer rule).
"""
import json
import os
import random
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refsf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SIM = r"D:\nand2tetris\tools\HardwareSimulator.bat"
TST = os.path.join(HERE, "sfrand.tst")
OUT = os.path.join(HERE, "sfrand.out")
EXPF = os.path.join(HERE, "sfrand.expected.json")

BASE = dict(itemID=0, unitCost=0, quantity=0, address=0, load=0, probe=0,
            sequential=0, reset=0, op=0, packSize=0)

IDS = [0, 1, 2, 3, 5, 7, 9, 42, 100, 255, 256, 1000, 4095, 32767, 32768,
       65534, 65535]
COSTS = [0, 1, 2, 3, 7, 99, 100, 255, 256, 257, 513, 1000, 4096, 16384,
         32767, 32768, 65534, 65535]
QTYS = [0, 1, 2, 3, 5, 7, 10, 15, 16, 31, 63, 100, 127, 128, 200, 254, 255]
PACKS = [0, 0, 1, 2, 3, 5, 7, 16, 100, 255, 256, 255]


class Seq:
    """Builds one reset-to-probe sequence of steps."""

    def __init__(self, rng, name):
        self.rng = rng
        self.name = name
        self.steps = []  # (inputs dict, clock bool)
        self.ops_used = set()

    def _push(self, inp, clock):
        self.steps.append((inp, clock))

    def clk(self, **kw):
        inp = dict(BASE)
        inp.update(kw)
        self._push(inp, True)

    def probe(self, op, **kw):
        inp = dict(BASE)
        inp.update(kw)
        inp["probe"] = 1
        inp["op"] = op
        self.ops_used.add(op)
        self._push(inp, False)

    def reset(self):
        self.clk(reset=1)
        self.ops_used = set()


def rnd_rec(rng, big=False):
    if big:
        return dict(itemID=rng.choice(IDS), unitCost=rng.choice(
            [32767, 32768, 65534, 65535, 16384, 1000, 255]),
            quantity=rng.choice([255, 254, 200, 128, 127, 16, 2, 1, 0]))
    return dict(itemID=rng.choice(IDS), unitCost=rng.choice(COSTS),
                quantity=rng.choice(QTYS))


def probe_mix(seq, rng, count=2, addr=None, seqmode=None, op=None,
              extra=None):
    """Append `count` probe steps, cycling through opcodes to cover all 8."""
    for _ in range(count):
        o = op if op is not None else rng.randrange(8)
        kw = {}
        if addr is not None:
            kw["address"] = addr
        elif rng.random() < 0.7:
            kw["address"] = rng.randrange(8)
        sq = seqmode if seqmode is not None else rng.randrange(2)
        kw["sequential"] = sq
        kw["itemID"] = rng.choice(IDS) if sq else rng.choice(IDS)
        kw["packSize"] = rng.choice(PACKS)
        if extra:
            kw.update(extra)
        seq.probe(o, **kw)


# ----------------------------------------------------------------------------
# sequence builders
# ----------------------------------------------------------------------------
def seq_mixed(rng):
    s = Seq(rng, "mixed")
    s.reset()
    n = rng.randint(50, 160)
    for i in range(n):
        a = rng.random()
        if a < 0.10:
            s.clk(load=1, sequential=0, address=rng.randrange(8), **rnd_rec(rng))
        elif a < 0.30:
            s.clk(load=1, sequential=1, **rnd_rec(rng))
        elif a < 0.34:
            s.reset()
        elif a < 0.40:
            o = rng.randrange(8)
            if o in (0, 1, 2):
                s.clk(load=1, sequential=0, address=rng.randrange(8),
                      probe=1, op=o, **rnd_rec(rng))
            else:
                s.clk(probe=1, op=o, address=rng.randrange(8),
                      sequential=rng.randrange(2), itemID=rng.choice(IDS),
                      packSize=rng.choice(PACKS))
        else:
            s.clk()  # idle clock
        if rng.random() < 0.30:
            probe_mix(s, rng, count=1)
    probe_mix(s, rng, count=8)
    return s


def seq_fill(rng):
    s = Seq(rng, "fill")
    s.reset()
    # a few direct loads, then sequential loads: first-invalid rule, then
    # full-store overwrite-at-pointer
    for _ in range(rng.randint(0, 4)):
        s.clk(load=1, sequential=0, address=rng.randrange(8), **rnd_rec(rng))
    s.reset()  # clean start for pointer determinism
    for _ in range(rng.randint(0, 5)):
        s.clk(load=1, sequential=0, address=rng.randrange(8), **rnd_rec(rng))
    nseq = rng.randint(0, 12)
    for _ in range(nseq):
        rec = rnd_rec(rng)
        s.clk(load=1, sequential=1, **rec)
        probe_mix(s, rng, count=1)
        if rng.random() < 0.4:
            # probe every address after a store to check contents/validity
            for a in range(8):
                s.probe(0, address=a, sequential=0)
    else:
        pass
    for a in range(8):
        s.probe(0, address=a, sequential=0)
    probe_mix(s, rng, count=8)
    return s


def seq_overwrite(rng):
    s = Seq(rng, "overwrite")
    s.reset()
    ids = [100 + i for i in range(8)]
    for i in range(8):
        s.clk(load=1, sequential=1, itemID=ids[i],
              unitCost=rng.choice(COSTS), quantity=rng.choice(QTYS))
    # store is now full, ptr should be 0
    for k in range(rng.randint(1, 6)):
        newid = 200 + k
        s.clk(load=1, sequential=1, itemID=newid,
              unitCost=rng.choice(COSTS), quantity=rng.choice(QTYS))
        for a in range(8):
            s.probe(0, address=a, sequential=0)
        s.probe(0, sequential=1, itemID=newid)
        s.probe(0, sequential=1, itemID=rng.choice(IDS))
    probe_mix(s, rng, count=8)
    return s


def seq_dup(rng):
    s = Seq(rng, "dup")
    s.reset()
    target = rng.choice([7, 42, 1000, 65535])
    addrs = rng.sample(range(8), rng.randint(2, 4))
    for i, a in enumerate(addrs):
        s.clk(load=1, sequential=0, address=a, itemID=target,
              unitCost=rng.choice(COSTS), quantity=rng.choice(QTYS))
    # lowest address must win for every record-level op
    s.probe(0, sequential=1, itemID=target)
    s.probe(1, sequential=1, itemID=target)
    s.probe(2, sequential=1, itemID=target, packSize=rng.choice(PACKS))
    for a in addrs:
        s.probe(0, sequential=0, address=a)
    for a in addrs[:1]:
        s.probe(1, sequential=0, address=a)
        s.probe(2, sequential=0, address=a, packSize=rng.choice(PACKS))
    s.probe(0, sequential=1, itemID=target)
    # absent id
    s.probe(0, sequential=1, itemID=(target + 1) & 0xFFFF)
    s.probe(1, sequential=1, itemID=(target + 1) & 0xFFFF)
    s.probe(2, sequential=1, itemID=(target + 1) & 0xFFFF,
            packSize=rng.choice(PACKS))
    probe_mix(s, rng, count=8)
    return s


def seq_big(rng):
    s = Seq(rng, "big")
    s.reset()
    for _ in range(rng.randint(2, 8)):
        a = rng.randrange(8)
        s.clk(load=1, sequential=0, address=a,
              itemID=rng.choice(IDS),
              unitCost=rng.choice([65535, 65534, 32768, 32767, 16384, 257,
                                   513, 1000]),
              quantity=rng.choice([255, 254, 200, 128, 127, 2, 1, 0]))
    for a in range(8):
        for op in (0, 1, 2):
            s.probe(op, address=a, sequential=0,
                    packSize=rng.choice([0, 1, 2, 3, 5, 255]))
    for _ in range(3):
        s.probe(5, address=rng.randrange(8), sequential=rng.randrange(2),
                itemID=rng.choice(IDS))
        s.probe(6, address=rng.randrange(8), sequential=rng.randrange(2),
                itemID=rng.choice(IDS))
    s.probe(3)
    s.probe(4)
    probe_mix(s, rng, count=8)
    return s


def seq_empty(rng):
    s = Seq(rng, "empty")
    s.reset()
    for op in range(8):
        s.probe(op, address=rng.randrange(8), sequential=rng.randrange(2),
                itemID=rng.choice(IDS), packSize=rng.choice(PACKS))
    # probe=0 rows must be all zero
    s.clk()
    # single record then all ops
    s.clk(load=1, sequential=0, address=rng.randrange(8), **rnd_rec(rng))
    for op in range(8):
        s.probe(op, address=rng.randrange(8), sequential=rng.randrange(2),
                itemID=rng.choice(IDS), packSize=rng.choice(PACKS))
    return s


def seq_zeroval(rng):
    """Valid records whose data fields are all zero (legal, must not look
    empty); also D=0 weighted average case."""
    s = Seq(rng, "zeroval")
    s.reset()
    # zero-data records written through the sequential path: validity must be
    # tracked independently of the data bits
    for _ in range(rng.randint(1, 4)):
        s.clk(load=1, sequential=1, itemID=0, unitCost=0, quantity=0)
    for a in range(8):
        s.probe(0, address=a, sequential=0)
    for a in rng.sample(range(8), rng.randint(1, 8)):
        s.clk(load=1, sequential=0, address=a, itemID=0, unitCost=0,
              quantity=0)
    for a in range(8):
        s.probe(0, address=a, sequential=0)
    s.probe(3)
    s.probe(4)
    s.probe(5)
    s.probe(6)
    # a mix where some qty>0 so D>0 but N has zero-cost records
    s.reset()
    n = rng.randint(2, 8)
    for i in range(n):
        s.clk(load=1, sequential=0, address=i,
              itemID=rng.choice(IDS), unitCost=rng.choice([0, 0, 65535]),
              quantity=rng.choice([0, 0, 255, 1]))
    for op in (0, 3, 4, 5, 6):
        s.probe(op)
    return s


def seq_ptrdirect(rng):
    s = Seq(rng, "ptrdirect")
    s.reset()
    for _ in range(rng.randint(1, 5)):
        s.clk(load=1, sequential=1, **rnd_rec(rng))
    for a in rng.sample(range(8), rng.randint(1, 4)):
        s.clk(load=1, sequential=0, address=a, **rnd_rec(rng))
    # next sequential load must use first invalid from pointer
    s.clk(load=1, sequential=1, **rnd_rec(rng))
    for a in range(8):
        s.probe(0, address=a, sequential=0)
    probe_mix(s, rng, count=8)
    return s


def seq_directed(rng):
    """Hand-derived spec edge cases: exact overflow boundaries, division and
    weighted-average extremes, reserved op with state preservation."""
    s = Seq(rng, "directed")
    s.reset()
    # empty-store global probes: 011/100/101 -> 0/0/0; 110 -> D=0 divZero
    for op in (3, 4, 5):
        s.probe(op)
    s.probe(6)
    # exact total value boundaries: 65535 (no overflow) vs 65536 (overflow)
    s.clk(load=1, sequential=0, address=0, itemID=1, unitCost=65535,
          quantity=1)
    s.probe(5)
    s.probe(6)
    s.clk(load=1, sequential=1, itemID=2, unitCost=32768, quantity=2)
    s.probe(5, )
    s.probe(4)
    s.probe(6)
    s.probe(3)
    # single-record product overflow and max-cost weighted average
    s.reset()
    s.clk(load=1, sequential=0, address=7, itemID=9, unitCost=65535,
          quantity=255)
    s.probe(0, address=7)
    s.probe(1, address=7)
    s.probe(2, address=7, packSize=1)
    s.probe(2, address=7, packSize=2)
    s.probe(2, address=7, packSize=255)
    s.probe(5)
    s.probe(6)
    # packaging: qty 254 / 255 -> quotient 0, remainder 254, result 1
    s.clk(load=1, sequential=0, address=0, itemID=3, unitCost=1,
          quantity=254)
    s.probe(2, address=0, packSize=255)
    # qty=0 with packSize>0 is NOT divZero; result 0
    s.clk(load=1, sequential=0, address=1, itemID=4, unitCost=1, quantity=0)
    s.probe(2, address=1, packSize=7)
    s.probe(2, address=1, packSize=0)
    # packSize=0 on an invalid record: every output including divZero is 0
    s.probe(2, address=6, packSize=0)
    # op 111 reserved must not disturb state, and must be all-zero
    s.probe(7, address=0)
    s.probe(7, sequential=1, itemID=3)
    s.probe(0, address=0)
    s.probe(0, address=1)
    # exact empty-store weighted average D=0 -> divZero=1
    s.reset()
    s.probe(6)
    s.probe(3)
    # all-valid, all-qty-zero store: 110 divZero=1, 101 overflow=0
    for a in range(3):
        s.clk(load=1, sequential=0, address=a, itemID=100 + a,
              unitCost=65535, quantity=0)
    s.probe(6)
    s.probe(5)
    s.probe(4)
    s.probe(3)
    return s


def seq_maxfill(rng):
    """All eight slots hold maximal cost/quantity: exercises 32-bit exact
    accumulation and the 27-bit divider numerator."""
    s = Seq(rng, "maxfill")
    s.reset()
    for i in range(8):
        s.clk(load=1, sequential=1, itemID=1000 + i, unitCost=65535,
              quantity=255)
    for op in (3, 4, 5, 6):
        s.probe(op)
    for a in range(8):
        s.probe(0, address=a)
        s.probe(1, address=a)
        s.probe(2, address=a, packSize=rng.choice([0, 1, 2, 255]))
    # fresh store with costs that make N/D exact vs inexact
    s.reset()
    for i in range(8):
        s.clk(load=1, sequential=1, itemID=2000 + i,
              unitCost=rng.choice([65535, 32768, 21845, 13107, 1]),
              quantity=rng.choice([1, 3, 5, 255]))
    for op in (3, 4, 5, 6):
        s.probe(op)
    return s


def seq_ptrcases(rng):
    """Deterministic sequential-write pointer rules from Task 2."""
    s = Seq(rng, "ptrcases")
    # (a) pointer reset to 0 by reset
    s.reset()
    for _ in range(2):
        s.clk(load=1, sequential=1, itemID=10, unitCost=1, quantity=1)
    s.reset()
    s.clk(load=1, sequential=1, itemID=11, unitCost=1, quantity=1)
    s.probe(0, address=0)  # must be id 11 (wrote addr 0 after reset)
    # (b) direct load does not move the pointer
    s.reset()
    s.clk(load=1, sequential=0, address=4, itemID=20, unitCost=1, quantity=1)
    s.clk(load=1, sequential=1, itemID=21, unitCost=1, quantity=1)
    s.probe(0, address=0)  # first invalid from pointer 0 -> addr 0
    s.probe(0, address=4)
    # (c) first invalid scanning circularly past the pointer
    s.reset()
    s.clk(load=1, sequential=1, itemID=30, unitCost=1, quantity=1)  # addr0
    s.clk(load=1, sequential=1, itemID=31, unitCost=1, quantity=1)  # addr1
    s.clk(load=1, sequential=1, itemID=32, unitCost=1, quantity=1)  # addr2
    s.clk(load=1, sequential=0, address=1, itemID=33, unitCost=2,
          quantity=2)  # overwrite addr1, ptr stays 3
    s.clk(load=1, sequential=1, itemID=34, unitCost=1, quantity=1)  # -> addr3
    for a in range(5):
        s.probe(0, address=a)
    # (d) fill exactly 8 then overwrite at pointer
    s.reset()
    for i in range(8):
        s.clk(load=1, sequential=1, itemID=40 + i, unitCost=1, quantity=1)
    s.probe(3)
    s.clk(load=1, sequential=1, itemID=99, unitCost=1, quantity=1)  # ptr 0
    s.probe(0, address=0)
    s.probe(0, address=1)
    # (e) lowest-address duplicate search across filled store
    s.reset()
    s.clk(load=1, sequential=0, address=5, itemID=77, unitCost=5,
          quantity=5)
    s.clk(load=1, sequential=0, address=2, itemID=77, unitCost=2,
          quantity=2)
    s.clk(load=1, sequential=0, address=0, itemID=77, unitCost=9,
          quantity=9)
    s.probe(0, sequential=1, itemID=77)
    s.probe(1, sequential=1, itemID=77)
    s.probe(2, sequential=1, itemID=77, packSize=3)
    return s


def seq_stale(rng):
    """Validity must gate everything: stale data in invalid slots must never be
    observable, id=0 is a legal identifier, and load=0 must never write."""
    s = Seq(rng, "stale")
    s.reset()
    # leave stale data in a slot, then invalidate it with reset
    s.clk(load=1, sequential=0, address=0, itemID=9, unitCost=555,
          quantity=55)
    s.reset()
    # valid record with id=0 at address 3; stale invalid slot 0 still has data
    s.clk(load=1, sequential=0, address=3, itemID=0, unitCost=0, quantity=0)
    s.probe(0, address=0)          # invalid -> found=0, all record fields 0
    s.probe(1, address=0)
    s.probe(2, address=0, packSize=0)
    s.probe(0, address=3)          # valid id=0 record
    s.probe(0, sequential=1, itemID=0)   # search must find id 0 at addr 3
    s.probe(1, sequential=1, itemID=0)
    s.probe(2, sequential=1, itemID=0, packSize=rng.choice([1, 2, 255]))
    s.probe(3)
    s.probe(6)
    # load=0 with different data must not write anything
    s.clk(load=0, sequential=1, itemID=123, unitCost=456, quantity=78,
          address=6)
    s.clk(load=0, sequential=0, itemID=321, unitCost=654, quantity=87,
          address=6)
    s.probe(0, address=3)
    s.probe(0, address=6)
    s.probe(3)
    s.probe(0, sequential=1, itemID=123)
    # duplicate id where the lower address is invalid: search finds higher one
    s.reset()
    s.clk(load=1, sequential=0, address=1, itemID=55, unitCost=1, quantity=1)
    s.reset()
    s.clk(load=1, sequential=0, address=4, itemID=55, unitCost=2, quantity=2)
    s.probe(0, sequential=1, itemID=55)
    s.probe(0, address=1)
    s.probe(0, address=4)
    return s


BUILDERS = [seq_mixed, seq_fill, seq_overwrite, seq_dup, seq_big,
            seq_empty, seq_zeroval, seq_ptrdirect, seq_directed,
            seq_maxfill, seq_ptrcases, seq_stale]


def build_all(seed=20261124):
    rng = random.Random(seed)
    seqs = []
    plan = []
    for b in BUILDERS:
        plan += [b]
    plan += [seq_mixed] * 18 + [seq_fill] * 8 + [seq_overwrite] * 5
    plan += [seq_dup] * 5 + [seq_big] * 6 + [seq_empty] * 3
    plan += [seq_zeroval] * 4 + [seq_ptrdirect] * 5
    plan += [seq_directed] * 2 + [seq_maxfill] * 2 + [seq_ptrcases] * 2
    plan += [seq_stale] * 3
    for b in plan:
        seqs.append(b(rng))
    return seqs


# ----------------------------------------------------------------------------
# write / run / compare
# ----------------------------------------------------------------------------
def enc(v, bits):
    """Encode an n-bit raw bus value as the decimal the nand2tetris simulator
    accepts in a `set` statement.

    Empirically checked on this simulator (HardwareSimulator.bat):
      * 16-bit pins accept only -32768..32767, so values >= 0x8000 must be
        written as negative (two's complement).
      * 8-bit and 3-bit pins accept 0..255 / 0..7 directly; negative values on
        a 3-bit bus are silently mis-decoded (`set op -4` acts like op 0), so
        positive raw values are used there.
      * 1-bit pins get 0/1 only (`set reset -1` is ineffective).
    """
    v &= (1 << bits) - 1
    if bits == 16 and v >= 0x8000:
        return v - 0x10000
    return v


BUSW = dict(itemID=16, unitCost=16, quantity=8, address=3, load=1, probe=1,
            sequential=1, reset=1, op=3, packSize=8)


def write_tst(seqs):
    rows = []  # expected outputs per output command
    m = refsf.StockFlow()
    steps_meta = []  # (seq index, step index within seq, inputs, clock)
    with open(TST, "w", encoding="ascii", newline="\n") as f:
        f.write("load StockFlow.hdl,\n")
        f.write("output-file sfrand.out,\n")
        f.write("output-list " + " ".join(
            k + "%D1.12.1" for k in refsf.KEYS) + ";\n")
        for si, seq in enumerate(seqs):
            m = refsf.StockFlow()
            for stepi, (inp, clock) in enumerate(seq.steps):
                sets = ", ".join(
                    "set %s %d" % (k, enc(inp[k], BUSW[k]))
                    for k in
                    ["itemID", "unitCost", "quantity", "address",
                     "load", "probe", "sequential", "reset",
                     "op", "packSize"])
                if clock:
                    m.clock(inp)
                    f.write(sets + ", tick, tock, eval, output;\n")
                else:
                    f.write(sets + ", eval, output;\n")
                rows.append(m.outputs(inp))
                steps_meta.append((si, stepi, inp, clock))
    with open(EXPF, "w", encoding="utf-8") as f:
        json.dump({"rows": rows, "seqs": [s.name for s in seqs],
                   "nsteps": [len(s.steps) for s in seqs]}, f)
    return rows, steps_meta


def copy_hdls():
    # Remove stale copies so a helper dropped from the submission cannot be
    # silently resolved from an old file in this directory.
    for fn in os.listdir(HERE):
        if fn.lower().endswith(".hdl"):
            os.remove(os.path.join(HERE, fn))
    n = 0
    for fn in os.listdir(ROOT):
        if fn.lower().endswith(".hdl"):
            shutil.copy2(os.path.join(ROOT, fn), os.path.join(HERE, fn))
            n += 1
    return n


def run_sim():
    log = os.path.join(HERE, "sf_simlog.txt")
    with open(log, "w", encoding="utf-8", errors="replace") as lf:
        subprocess.run([os.environ.get("COMSPEC", "cmd.exe"), "/c", SIM, TST],
                       cwd=HERE, stdout=lf, stderr=subprocess.STDOUT)
    with open(log, "r", encoding="utf-8", errors="replace") as lf:
        return lf.read()


def parse_out(path):
    rows = []
    with open(path, "r", encoding="ascii", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("|"):
                continue
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) < len(refsf.KEYS):
                continue
            parts = parts[-len(refsf.KEYS):]
            try:
                rows.append({k: int(v) for k, v in zip(refsf.KEYS, parts)})
            except ValueError:
                continue
    return rows


def print_repro(steps_meta, seqs, row):
    si, stepi, _, _ = steps_meta[row]
    seq = seqs[si]
    # last reset step before failure
    start = 0
    for j in range(stepi, -1, -1):
        if seq.steps[j][0]["reset"]:
            start = j
            break
    print("  reproducer: sequence '%s' (seq #%d), output row %d, step %d:"
          % (seq.name, si, row, stepi))
    print("  steps from last reset:")
    for j in range(start, min(stepi + 1, start + 40)):
        inp, clock = seq.steps[j]
        act = "CLOCK" if clock else "probe"
        vals = " ".join("%s=%d" % (k, inp[k]) for k in
                        ["itemID", "unitCost", "quantity", "address", "load",
                         "probe", "sequential", "reset", "op", "packSize"])
        print("    %s %s" % (act, vals))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run"
    seqs = build_all()
    rows, meta = write_tst(seqs)
    nsteps = sum(len(s.steps) for s in seqs)
    print("suite: %d sequences, %d steps, %d output rows written to %s"
          % (len(seqs), nsteps, len(rows), TST))
    if mode == "gen":
        return 0
    if not os.path.exists(os.path.join(ROOT, "StockFlow.hdl")):
        print("StockFlow.hdl missing in root")
        return 2
    copy_hdls()
    if os.path.exists(OUT):
        os.remove(OUT)
    log = run_sim()
    if not os.path.exists(OUT):
        print("SIMULATOR FAILED (no .out produced). Log tail:")
        print(log[-4000:])
        return 2
    got = parse_out(OUT)
    print("rows read from simulator: %d" % len(got))
    bad = 0
    examples = []
    for i in range(min(len(got), len(rows))):
        e = {k: refsf.norm(rows[i][k], refsf.WIDTH[k]) for k in refsf.KEYS}
        g = {k: refsf.norm(got[i][k], refsf.WIDTH[k]) for k in refsf.KEYS}
        if e != g:
            bad += 1
            if len(examples) < 15:
                examples.append((i, e, g))
    print("\nRESULT: %d/%d rows mismatch (simulator vs independent model)"
          % (bad, min(len(got), len(rows))))
    for (i, e, g) in examples:
        diffs = {k: (e[k], g[k]) for k in refsf.KEYS if e[k] != g[k]}
        print("row %d: expected-vs-got %s" % (i, diffs))
        print_repro(meta, seqs, i)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
