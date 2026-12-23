"""Interpret an existing StockFlow .tst script with the independent refsf model
and compare against the provided .cmp/.out expected file.

Used both to cross-check refsf against the authoritative supplied sample and to
spot any semantic ambiguity (e.g. outAddress during ID search).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refsf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

INPUTS = ["itemID", "unitCost", "quantity", "address", "load", "probe",
          "sequential", "reset", "op", "packSize"]


def parse_tst(path):
    cmds = []
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(("load ", "output-file", "compare-to",
                                "output-list")):
                continue
            line = line.rstrip(";")
            for c in line.split(","):
                c = c.strip()
                if not c:
                    continue
                toks = c.split()
                cmds.append(toks)
    return cmds


def parse_expected(path):
    rows = []
    with open(path, "r", encoding="ascii", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("|"):
                continue
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) < len(refsf.KEYS):
                continue
            parts = parts[-len(refsf.KEYS):]  # .cmp may prepend input columns
            try:
                rows.append({k: int(v) for k, v in zip(refsf.KEYS, parts)})
            except ValueError:
                continue  # header
    return rows


def norm_row(row):
    return {k: refsf.norm(row[k], refsf.WIDTH[k]) for k in refsf.KEYS}


def main():
    tst = os.path.join(ROOT, "StockFlow.tst")
    exp_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "StockFlow.cmp")
    cmds = parse_tst(tst)
    expected = parse_expected(exp_path)
    m = refsf.StockFlow()
    inp = dict({k: 0 for k in INPUTS})
    got = []
    for toks in cmds:
        if toks[0] == "set":
            inp[toks[1]] = int(toks[2], 0)
        elif toks[0] == "tick":
            pass
        elif toks[0] == "tock":
            m.clock(inp)
        elif toks[0] == "eval":
            pass
        elif toks[0] == "output":
            got.append(m.outputs(inp))
        else:
            raise SystemExit("unknown command %r" % (toks,))
    print("script rows: %d, expected rows: %d" % (len(got), len(expected)))
    bad = 0
    for i, (g, e) in enumerate(zip(got, expected)):
        gn, en = norm_row(g), norm_row(e)
        if gn != en:
            bad += 1
            diffs = {k: (en[k], gn[k]) for k in refsf.KEYS if en[k] != gn[k]}
            print("row %d mismatch: expected-vs-model %s" % (i, diffs))
    print("total mismatches vs supplied .cmp: %d" % bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
