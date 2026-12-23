"""Coverage report for the StockFlow random test sequences (no simulator run)."""
import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stock_check import build_sequence  # noqa: E402

stats = dict(rows=0, found=0, seq_search=0, overflow=0, divzero=0,
             quotient_neg=0, remainder_nonzero=0, no_record=0,
             global_ops=0, reserved=0)
for seed in (1036, 777, 4242, 99):
    rng = random.Random(seed)
    for _ in range(250):
        cmds, exps = build_sequence(rng, rng.randint(6, 28))
        for (kind, inp), exp in zip(cmds, exps):
            stats["rows"] += 1
            if kind != "probe":
                continue
            if exp["found"]:
                stats["found"] += 1
                if inp["sequential"]:
                    stats["seq_search"] += 1
            else:
                stats["no_record"] += 1
            if exp["overflow"]:
                stats["overflow"] += 1
            if exp["divZero"]:
                stats["divzero"] += 1
            if exp["quotient"] < 0:
                stats["quotient_neg"] += 1
            if exp["remainder"]:
                stats["remainder_nonzero"] += 1
            if inp["op"] >= 3:
                stats["global_ops"] += 1
            if inp["op"] == 7:
                stats["reserved"] += 1
print(stats)
