#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate test.tst + expected.json for CustomALU (CW1 Project 1) verification.

Reference model implements the CW1 spec (cw1_zh_extract.txt section 2.2 and tasks 1-5)
exactly:
  * signed 16-bit inputs x, y, z
  * out = low 16 bits of the exact mathematical result (simulator %D == signed 16-bit)
  * overflow = 1 iff the FINAL exact mathematical result is outside [-32768, 32767]
    (for op 00000-00010 and 01001-10100 and 11000-11111 overflow is 0;
     comparison / equality results are the 16-bit values 0/1)
  * saturating ops 10101-10111 clamp to 32767 / -32768 and set overflow iff clamped.

Test set:
  * all 32 opcodes
  * boundary value set (0, +-1, +-2, +-3, +-5, +-100, +-255, +-1024, +-16384,
    32767, 32766, -32767, -32768, 32765, -32765, 16383, -16383, 257, -257)
  * hand-picked threshold cases (exact results 32767, 32768, 32769, -32768,
    -32769, 65535, -65535, 65534, -65536, 98304, -98304) for every arithmetic and
    saturating op, median/min/max/clamp ties and duplicates, all reserved ops
  * grid sweeps over small value pools for each opcode family
  * seeded random cases (deterministic seed)

Output: test.tst and expected.json in the same directory as this script.
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Boundary value set required by the task.
BND = [0, 1, -1, 2, -2, 3, -3, 5, -5,
       100, -100, 255, -255, 1024, -1024, 16384, -16384,
       32767, 32766, -32767, -32768, 32765, -32765, 16383, -16383, 257, -257]

# Small pools used for exhaustive grid sweeps (fit the ~10k eval budget).
POOL_ARITH = [-32768, -32767, -16384, -1, 0, 1, 16384, 32767]          # 8^3 = 512
POOL_LOGIC = [-32768, -2, -1, 0, 1, 32767]                             # 6^3 = 216

# value of a 16-bit word interpreted as signed
def s16(v):
    v &= 0xFFFF
    return v - 0x10000 if v >= 0x8000 else v


def wrap16(v):
    return s16(v)


def ref(x, y, z, op):
    """Reference model: returns (out, overflow) exactly as the spec requires."""
    ovf = 0
    if op == 0:
        out = x
    elif op == 1:
        out = y
    elif op == 2:
        out = z
    elif op == 3:                      # x + y
        r = x + y
        out = wrap16(r)
        ovf = 0 if -32768 <= r <= 32767 else 1
    elif op == 4:                      # x - y
        r = x - y
        out = wrap16(r)
        ovf = 0 if -32768 <= r <= 32767 else 1
    elif op == 5:                      # x + y + z
        r = x + y + z
        out = wrap16(r)
        ovf = 0 if -32768 <= r <= 32767 else 1
    elif op == 6:                      # x + y - z
        r = x + y - z
        out = wrap16(r)
        ovf = 0 if -32768 <= r <= 32767 else 1
    elif op == 7:                      # x - y + z
        r = x - y + z
        out = wrap16(r)
        ovf = 0 if -32768 <= r <= 32767 else 1
    elif op == 8:                      # x - y - z
        r = x - y - z
        out = wrap16(r)
        ovf = 0 if -32768 <= r <= 32767 else 1
    elif op == 9:
        out = min(x, y)
    elif op == 10:
        out = max(x, y)
    elif op == 11:
        out = min(x, y, z)
    elif op == 12:
        out = max(x, y, z)
    elif op == 13:                     # median: middle value after signed sort
        out = sorted([x, y, z])[1]
    elif op == 14:
        out = 1 if x < y else 0
    elif op == 15:
        out = 1 if x == y else 0
    elif op == 16:
        out = 1 if x < z else 0
    elif op == 17:
        out = 1 if x == z else 0
    elif op == 18:
        out = 1 if y < z else 0
    elif op == 19:
        out = 1 if y == z else 0
    elif op == 20:                     # dynamic clamp x into [min(y,z), max(y,z)]
        lo, hi = min(y, z), max(y, z)
        if x < lo:
            out = lo
        elif x > hi:
            out = hi
        else:
            out = x
    elif op == 21:                     # saturating x + y + z
        r = x + y + z
        if r > 32767:
            out, ovf = 32767, 1
        elif r < -32768:
            out, ovf = -32768, 1
        else:
            out = r
    elif op == 22:                     # saturating x + y - z
        r = x + y - z
        if r > 32767:
            out, ovf = 32767, 1
        elif r < -32768:
            out, ovf = -32768, 1
        else:
            out = r
    elif op == 23:                     # saturating x - y + z
        r = x - y + z
        if r > 32767:
            out, ovf = 32767, 1
        elif r < -32768:
            out, ovf = -32768, 1
        else:
            out = r
    else:                              # 11000..11111 reserved
        out, ovf = 0, 0
    return s16(out), ovf


def gen_cases():
    """Build the ordered, de-duplicated case list."""
    cases = []
    seen = set()

    def add(x, y, z, op):
        assert -32768 <= x <= 32767 and -32768 <= y <= 32767 and -32768 <= z <= 32767, (x, y, z)
        assert 0 <= op <= 31, op
        key = (x, y, z, op)
        if key not in seen:
            seen.add(key)
            cases.append(key)

    # ---- 1. hand-picked directed cases -------------------------------------
    # overflow thresholds for every two-input / three-input arithmetic op
    directed = [
        # x + y
        (32767, 0, 0, 3), (32767, 1, 0, 3), (32766, 1, 0, 3), (16384, 16383, 0, 3),
        (16384, 16384, 0, 3), (-32768, 0, 0, 3), (-32768, -1, 0, 3),
        (-32767, -1, 0, 3), (-16384, -16384, 0, 3), (-16384, -16383, 0, 3),
        (32767, 32767, 0, 3), (-32768, -32768, 0, 3), (0, 0, 0, 3),
        (32767, -32768, 0, 3), (32767, 2, 0, 3), (16384, 16385, 0, 3),
        # x - y
        (32767, 0, 0, 4), (32767, -1, 0, 4), (32766, -1, 0, 4),
        (16384, -16384, 0, 4), (16384, -16383, 0, 4), (-32768, 0, 0, 4),
        (-32768, 1, 0, 4), (-32767, 1, 0, 4), (-16384, 16384, 0, 4),
        (0, -32768, 0, 4), (0, 32767, 0, 4), (32767, 32767, 0, 4),
        (-32768, -32768, 0, 4), (32767, -32768, 0, 4),
        # x + y + z
        (32767, 0, 0, 5), (16384, 16384, 0, 5), (16383, 16384, 0, 5),
        (32767, 1, 0, 5), (-32768, 0, 0, 5), (-16384, -16384, 0, 5),
        (-32768, -1, 0, 5), (-32767, -1, 0, 5), (0, 0, 0, 5),
        (-32768, -32768, -32768, 5), (32767, 32767, 32767, 5),
        (32767, 32767, 1, 5), (32767, 1, 1, 5),
        # x + y - z
        (32767, 0, 0, 6), (16384, 16384, 0, 6), (16384, 16384, 1, 6),
        (16384, 16384, -1, 6), (32767, 1, 0, 6), (-32768, 0, 0, 6),
        (-16384, -16384, 0, 6), (-16384, -16384, 1, 6), (-16384, -16384, -1, 6),
        (-32768, -1, 0, 6), (0, 0, 32767, 6), (0, 0, -32768, 6),
        (32767, 32767, -32768, 6), (-32768, -32768, 32767, 6),
        (16383, 16384, 0, 6), (-16383, -16384, 0, 6),
        # x - y + z
        (32767, 0, 0, 7), (16384, -16384, 0, 7), (16384, -16384, 1, 7),
        (16384, -16384, -1, 7), (32767, -1, 0, 7), (-32768, 0, 0, 7),
        (-16384, 16384, 0, 7), (-16384, 16384, 1, 7), (-16384, 16384, -1, 7),
        (-32768, 1, 0, 7), (0, 0, 32767, 7), (0, 0, -32768, 7),
        (32767, -32768, 32767, 7), (16384, -16383, 0, 7),
        # x - y - z
        (32767, 0, 0, 8), (16384, 0, -16384, 8), (16384, 0, -16383, 8),
        (16384, 0, -16384, 8),
        (32767, 1, 0, 8), (-32768, 0, 0, 8), (-16384, 0, 16384, 8),
        (-16384, 0, 16385, 8), (-32768, 1, 0, 8), (0, -32768, 0, 8),
        (0, -32768, 1, 8), (0, 32767, 0, 8), (0, 32767, 1, 8),
        (32767, 32767, -32768, 8),
        # saturating variants (same threshold triples)
        (32767, 1, 0, 21), (-32768, -1, 0, 21), (32767, 32767, 32767, 21),
        (-32768, -32768, -32768, 21),
        (16384, 16384, -1, 22), (-16384, -16384, 1, 22),
        (32767, 32767, -32768, 22), (-32768, -32768, 32767, 22),
        (16384, -16384, 1, 23), (-16384, 16384, -1, 23),
        (32767, -32768, 32767, 23), (-32768, 32767, -32768, 23),
    ]
    for c in directed:
        add(*c)

    # ---- 2. selection ops: every boundary value in every position ----------
    for op, pos in ((0, 0), (1, 1), (2, 2)):
        for v in BND:
            for fill in (0, 1, -1):
                x = v if pos == 0 else fill
                y = v if pos == 1 else fill
                z = v if pos == 2 else fill
                add(x, y, z, op)

    # ---- 3. arithmetic ops 3..8: exhaustive grid over POOL_ARITH ------------
    for op in range(3, 9):
        for x in POOL_ARITH:
            for y in POOL_ARITH:
                for z in POOL_ARITH:
                    add(x, y, z, op)

    # ---- 4. saturating ops 21..23: exhaustive grid over POOL_ARITH ----------
    for op in range(21, 24):
        for x in POOL_ARITH:
            for y in POOL_ARITH:
                for z in POOL_ARITH:
                    add(x, y, z, op)

    # ---- 5. comparison / min / max / median / clamp: grid over POOL_LOGIC ---
    for op in range(9, 21):
        for x in POOL_LOGIC:
            for y in POOL_LOGIC:
                for z in POOL_LOGIC:
                    add(x, y, z, op)

    # ties / duplicates / equality / boundary stress for the logic family
    tie_vals = [-32768, -32767, -2, -1, 0, 1, 2, 32766, 32767]
    for op in range(9, 21):
        for v in tie_vals:
            add(v, v, v, op)
        for a in tie_vals:
            for b in (0, 1, -1):
                add(a, a, b, op)
                add(a, b, a, op)
                add(b, a, a, op)
                add(a, b, b, op)
                add(b, a, b, op)
        # clamp with reversed interval endpoints and x inside/outside
        for x in tie_vals:
            add(x, 32767, -32768, op)
            add(x, -32768, 32767, op)
            add(x, 100, -100, op)
            add(x, -100, 100, op)

    # ---- 6. base boundary cycling for every opcode --------------------------
    for op in range(32):
        for k in range(15):
            x = BND[k % len(BND)]
            y = BND[(k * 5 + 7) % len(BND)]
            z = BND[(k * 11 + 13) % len(BND)]
            add(x, y, z, op)

    # ---- 7. reserved opcodes: explicit extremes -----------------------------
    for op in range(24, 32):
        for x, y, z in ((0, 0, 0), (32767, -32768, 1), (-32768, 32767, -1),
                        (32767, 32767, 32767), (-32768, -32768, -32768)):
            add(x, y, z, op)

    # ---- 8. seeded random cases --------------------------------------------
    rnd = random.Random(20261130)
    for _ in range(1500):
        op = rnd.randrange(32)
        vals = []
        for _k in range(3):
            if rnd.random() < 0.6:
                vals.append(rnd.choice(BND))
            else:
                vals.append(rnd.randrange(-32768, 32768))
        add(vals[0], vals[1], vals[2], op)

    return cases


def main():
    cases = gen_cases()
    expected = []
    lines = [
        "// Auto-generated CustomALU conformance test (CW1 Project 1).",
        "// Reference model: exact signed result, overflow iff final exact result out of 16-bit range.",
        "load CustomALU.hdl,",
        "output-file test.out,",
        "output-list x%D1.12.1 y%D1.12.1 z%D1.12.1 op%D1.12.1 out%D1.12.1 overflow%D1.12.1;",
        "",
    ]
    for x, y, z, op in cases:
        out, ovf = ref(x, y, z, op)
        expected.append({"x": x, "y": y, "z": z, "op": op, "out": out, "overflow": ovf})
        lines.append("set x %d, set y %d, set z %d, set op %d, eval, output;" % (x, y, z, op))
    lines.append("")
    (HERE / "test.tst").write_text("\n".join(lines), encoding="utf-8")
    (HERE / "expected.json").write_text(json.dumps(expected, indent=0), encoding="utf-8")

    per_op = {}
    for x, y, z, op in cases:
        per_op[op] = per_op.get(op, 0) + 1
    print("generated %d cases" % len(cases))
    print("per-op counts: " + ", ".join("%02d:%d" % (o, per_op.get(o, 0)) for o in range(32)))
    ovf_cnt = sum(1 for e in expected if e["overflow"])
    print("expected overflow=1 rows: %d" % ovf_cnt)
    missing = [o for o in range(32) if per_op.get(o, 0) == 0]
    if missing:
        print("WARNING: opcodes without coverage: %s" % missing)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
