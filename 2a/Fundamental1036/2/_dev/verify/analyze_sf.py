"""Tabulate mismatches from an existing sfrand run by opcode and output field."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import refsf

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    exp = json.load(open(os.path.join(HERE, "sfrand.expected.json")))
    rows = exp["rows"]
    # recover per-row op from the generated .tst
    ops = []
    for line in open(os.path.join(HERE, "sfrand.tst"), encoding="ascii"):
        m = re.search(r"set op (-?\d+)", line)
        if m and line.startswith("set itemID"):
            ops.append(int(m.group(1)) & 7)
    got = []
    for line in open(os.path.join(HERE, "sfrand.out"), encoding="ascii",
                     errors="replace"):
        line = line.strip()
        if not line.startswith("|"):
            continue
        p = [x.strip() for x in line.strip("|").split("|")]
        if len(p) < len(refsf.KEYS):
            continue
        p = p[-len(refsf.KEYS):]
        try:
            got.append({k: int(v) for k, v in zip(refsf.KEYS, p)})
        except ValueError:
            pass
    print("expected rows", len(rows), "got rows", len(got), "ops", len(ops))
    byop = {}
    byfield = {}
    n = min(len(rows), len(got))
    badrows = []
    for i in range(n):
        e = {k: refsf.norm(rows[i][k], refsf.WIDTH[k]) for k in refsf.KEYS}
        g = {k: refsf.norm(got[i][k], refsf.WIDTH[k]) for k in refsf.KEYS}
        if e != g:
            badrows.append(i)
            op = ops[i]
            byop[op] = byop.get(op, 0) + 1
            for k in refsf.KEYS:
                if e[k] != g[k]:
                    byfield[k] = byfield.get(k, 0) + 1
    print("bad rows:", len(badrows))
    print("by op:", sorted(byop.items()))
    print("by field:", sorted(byfield.items(), key=lambda kv: -kv[1]))
    print("first bad rows:", badrows[:40])
    # show a compact table of first 15 bad rows
    for i in badrows[:15]:
        e = {k: refsf.norm(rows[i][k], refsf.WIDTH[k]) for k in refsf.KEYS}
        g = {k: refsf.norm(got[i][k], refsf.WIDTH[k]) for k in refsf.KEYS}
        d = {k: (e[k], g[k]) for k in refsf.KEYS if e[k] != g[k]}
        print("row %4d op %d  %s" % (i, ops[i], d))


if __name__ == "__main__":
    main()
