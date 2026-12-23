"""Random and directed .tst generators for the StockFlow HDL tests.

Each generated step is a pair (input_pins, clocked).  A step becomes one output
row: the input pins are set, the clock is optionally pulsed (tick + tock), and
then eval/output records every pin.  The matching oracle values come from
refmodel.StockFlowRef.

The .tst files are written into a scratch folder that also holds copies of the
delivered .hdl files (the Hardware Simulator resolves chips relative to the
.tst file).
"""

import random

INPUT_KEYS = [
    "itemID", "unitCost", "quantity", "address",
    "load", "probe", "sequential", "reset", "op", "packSize",
]
INPUT_WIDTHS = {
    "itemID": 16, "unitCost": 16, "quantity": 8, "address": 3,
    "load": 1, "probe": 1, "sequential": 1, "reset": 1, "op": 3,
    "packSize": 8,
}
OUTPUT_KEYS = [
    "outID", "outCost", "outQuantity", "outAddress", "result",
    "quotient", "remainder", "found", "overflow", "divZero",
]
OUTPUT_WIDTHS = {
    "outID": 16, "outCost": 16, "outQuantity": 8, "outAddress": 3,
    "result": 16, "quotient": 16, "remainder": 16,
    "found": 1, "overflow": 1, "divZero": 1,
}

ALL_KEYS = INPUT_KEYS + OUTPUT_KEYS
ALL_WIDTHS = dict(INPUT_WIDTHS)
ALL_WIDTHS.update(OUTPUT_WIDTHS)

OUTPUT_LIST = "output-list " + " ".join(
    "%s%%B1.%d.1" % (key, ALL_WIDTHS[key]) for key in ALL_KEYS
) + ";"


def default_inputs():
    return {key: 0 for key in INPUT_KEYS}


def encode_value(value, width):
    """Render a value as a legal .tst decimal literal.

    The simulator stores test-script values as signed 16-bit shorts, so 16-bit
    pins must be written in the signed range -32768..32767; narrower pins accept
    the plain unsigned value (their range fits in a short).  Both spellings keep
    the intended bit pattern.
    """
    mask = (1 << width) - 1
    value &= mask
    if width == 16 and value >= 0x8000:
        value -= 0x10000
    return str(value)


def step_script(input_pins, clocked):
    sets = ", ".join(
        "set %s %s" % (key, encode_value(input_pins[key], INPUT_WIDTHS[key]))
        for key in INPUT_KEYS
    )
    if clocked:
        return [sets + ", tick, tock, eval, output;"]
    return [sets + ", eval, output;"]


def build_tst(steps, out_name):
    lines = [
        "load StockFlow.hdl,",
        "output-file %s," % out_name,
        OUTPUT_LIST,
    ]
    for input_pins, clocked in steps:
        lines.extend(step_script(input_pins, clocked))
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# value pools
# ---------------------------------------------------------------------------
ID_POOL = [0, 0, 1, 2, 3, 7, 8, 255, 256, 32767, 32768, 65534, 65535]
COST_POOL = [0, 0, 1, 2, 3, 255, 256, 511, 1000, 32767, 32768, 65534, 65535]
QTY_POOL = [0, 0, 1, 2, 3, 4, 7, 127, 128, 200, 254, 255, 255]
PACK_POOL = [0, 1, 2, 3, 4, 5, 7, 8, 16, 64, 100, 128, 200, 254, 255]


def make_inputs(itemID=0, unitCost=0, quantity=0, address=0, load=0,
                probe=0, sequential=0, reset=0, op=0, packSize=0):
    return {
        "itemID": itemID, "unitCost": unitCost, "quantity": quantity,
        "address": address, "load": load, "probe": probe,
        "sequential": sequential, "reset": reset, "op": op,
        "packSize": packSize,
    }


# ---------------------------------------------------------------------------
# directed scenario
# ---------------------------------------------------------------------------
def directed_steps():
    """Hand-written sequence covering every operation and the main edge cases."""
    steps = []
    zero = default_inputs()

    def clocked(**kwargs):
        steps.append((make_inputs(**kwargs), True))

    def evaluate(**kwargs):
        steps.append((make_inputs(**kwargs), False))

    # --- reset and an empty store ---
    clocked(reset=1)
    evaluate(probe=1, op=0, address=0)
    evaluate(probe=1, op=1, sequential=1, itemID=0)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=4)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=6)
    evaluate(probe=1, op=7)

    # --- direct load, direct probe, overwrite ---
    clocked(load=1, itemID=1, unitCost=2, quantity=3, address=3)
    evaluate(probe=1, op=0, address=3)
    evaluate(probe=1, op=0, address=0)
    clocked(load=1, itemID=1, unitCost=9, quantity=4, address=3)
    evaluate(probe=1, op=1, address=3)
    evaluate(probe=1, op=2, address=3, packSize=3)
    evaluate(probe=1, op=2, address=3, packSize=0)
    evaluate(probe=1, op=2, address=0, packSize=3)

    # --- sequential load fills in circular order from the pointer ---
    clocked(reset=1)
    clocked(load=1, sequential=1, itemID=10, unitCost=3, quantity=2)
    clocked(load=1, sequential=1, itemID=11, unitCost=4, quantity=0)
    clocked(load=1, sequential=1, itemID=12, unitCost=65535, quantity=255)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=6)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=4)
    # sequential search: lowest matching address wins (duplicate id 12)
    clocked(load=1, sequential=1, itemID=12, unitCost=7, quantity=8)
    evaluate(probe=1, sequential=1, op=0, itemID=12)
    evaluate(probe=1, sequential=1, op=1, itemID=12)
    evaluate(probe=1, sequential=1, op=2, itemID=12, packSize=3)
    evaluate(probe=1, sequential=1, op=0, itemID=99)

    # --- overwrite from a knocked-out pointer: fill all eight slots ---
    clocked(reset=1)
    for index in range(8):
        clocked(load=1, sequential=1, itemID=100 + index,
                unitCost=(index * 7 + 1), quantity=index * 3)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=4)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=6)
    # all eight valid: the pointer record is overwritten
    clocked(load=1, sequential=1, itemID=200, unitCost=1000, quantity=50)
    evaluate(probe=1, sequential=1, op=0, itemID=200)
    evaluate(probe=1, sequential=1, op=0, itemID=100)
    evaluate(probe=1, op=3)
    clocked(load=1, sequential=1, itemID=201, unitCost=2, quantity=3)
    evaluate(probe=1, sequential=1, op=0, itemID=201)

    # --- zero itemID / zero quantity records are legal ---
    clocked(reset=1)
    clocked(load=1, itemID=0, unitCost=1234, quantity=0, address=0)
    clocked(load=1, itemID=0, unitCost=0, quantity=9, address=1)
    evaluate(probe=1, op=0, address=0)
    evaluate(probe=1, sequential=1, op=0, itemID=0)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=6)
    evaluate(probe=1, op=2, address=0, packSize=5)

    # --- multiplication overflow (op=001) ---
    clocked(reset=1)
    clocked(load=1, itemID=5, unitCost=65535, quantity=255, address=2)
    evaluate(probe=1, op=1, address=2)
    evaluate(probe=1, op=1, address=1)
    clocked(load=1, itemID=6, unitCost=256, quantity=256, address=3)
    evaluate(probe=1, op=1, address=3)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=4)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=6)

    # --- exact total value and weighted average with large numbers ---
    clocked(reset=1)
    clocked(load=1, itemID=1, unitCost=65535, quantity=255, address=0)
    clocked(load=1, itemID=2, unitCost=65535, quantity=255, address=1)
    clocked(load=1, itemID=3, unitCost=1, quantity=1, address=2)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=4)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=6)
    clocked(load=1, itemID=4, unitCost=30000, quantity=250, address=3)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=6)

    # --- packaging: packSize zero with and without a selected record ---
    clocked(reset=1)
    clocked(load=1, itemID=7, unitCost=1, quantity=255, address=5)
    evaluate(probe=1, op=2, address=5, packSize=0)
    evaluate(probe=1, op=2, address=5, packSize=1)
    evaluate(probe=1, op=2, address=5, packSize=255)
    evaluate(probe=1, op=2, address=0, packSize=0)

    # --- probe gating and reserved op ---
    evaluate(load=0, probe=0, op=0, address=5)
    evaluate(load=0, probe=0, op=7, address=5)
    evaluate(load=0, probe=1, op=7, address=5)
    evaluate(load=1, probe=0, op=7, itemID=55, unitCost=6, quantity=7, address=6)
    evaluate(probe=1, op=0, address=6)
    evaluate(probe=1, op=0, address=7)

    # --- direct load must not move the sequential pointer ---
    clocked(reset=1)
    clocked(load=1, sequential=1, itemID=1, unitCost=1, quantity=1)
    clocked(load=1, sequential=1, itemID=2, unitCost=2, quantity=2)
    clocked(load=1, sequential=0, itemID=3, unitCost=3, quantity=3, address=5)
    clocked(load=1, sequential=1, itemID=4, unitCost=4, quantity=4)
    evaluate(probe=1, sequential=1, op=0, itemID=4)
    evaluate(probe=1, op=3)

    # --- ID search priority: several records share the same itemID ---
    # The lowest matching address must win even when it was written last and the
    # duplicate sits at the next address.
    clocked(reset=1)
    clocked(load=1, itemID=7, unitCost=10, quantity=1, address=1)
    clocked(load=1, itemID=7, unitCost=20, quantity=2, address=3)
    clocked(load=1, itemID=7, unitCost=30, quantity=3, address=0)
    evaluate(probe=1, sequential=1, op=0, itemID=7)
    evaluate(probe=1, sequential=1, op=1, itemID=7)
    evaluate(probe=1, sequential=1, op=2, itemID=7, packSize=2)
    evaluate(probe=1, sequential=0, op=0, address=3, itemID=7)
    clocked(load=1, itemID=7, unitCost=40, quantity=4, address=5)
    evaluate(probe=1, sequential=1, op=0, itemID=7)
    # four matches: addresses 0, 1, 3 and 5
    evaluate(probe=1, sequential=1, op=1, itemID=7)

    # matches only at the two highest addresses
    clocked(reset=1)
    clocked(load=1, itemID=9, unitCost=90, quantity=9, address=7)
    clocked(load=1, itemID=9, unitCost=91, quantity=8, address=6)
    evaluate(probe=1, sequential=1, op=0, itemID=9)
    evaluate(probe=1, sequential=1, op=2, itemID=9, packSize=5)
    # matches at address 0 and address 7
    clocked(reset=1)
    clocked(load=1, itemID=5, unitCost=50, quantity=5, address=7)
    clocked(load=1, itemID=5, unitCost=51, quantity=6, address=0)
    evaluate(probe=1, sequential=1, op=0, itemID=5)
    evaluate(probe=1, sequential=1, op=1, itemID=5)

    # stale data in invalid slots must never be selected after a reset
    clocked(reset=1)
    clocked(load=1, itemID=3, unitCost=111, quantity=11, address=0)
    clocked(load=1, itemID=3, unitCost=222, quantity=22, address=1)
    clocked(reset=1)
    clocked(load=1, itemID=3, unitCost=333, quantity=33, address=4)
    evaluate(probe=1, sequential=1, op=0, itemID=3)
    evaluate(probe=1, sequential=1, op=1, itemID=3)
    evaluate(probe=1, op=3)

    # duplicate id, packing calculation on the lowest matching address
    clocked(reset=1)
    clocked(load=1, itemID=1, unitCost=42770, quantity=3, address=0)
    clocked(load=1, itemID=1, unitCost=0, quantity=116, address=1)
    evaluate(probe=1, sequential=1, op=2, itemID=1, address=4, packSize=3)
    evaluate(probe=1, sequential=1, op=0, itemID=1, address=4)
    # four matches at 2, 3, 6, 7
    clocked(load=1, itemID=8, unitCost=1, quantity=1, address=2)
    clocked(load=1, itemID=8, unitCost=2, quantity=2, address=3)
    clocked(load=1, itemID=8, unitCost=3, quantity=3, address=6)
    clocked(load=1, itemID=8, unitCost=4, quantity=4, address=7)
    evaluate(probe=1, sequential=1, op=1, itemID=8)
    evaluate(probe=1, sequential=1, op=2, itemID=8, packSize=1)

    # --- maximum values: eight full records of 65535 * 255 ---
    # exact total value 133,691,400 (needs the full 27-bit numerator) and
    # weighted average 65535 with remainder 0.
    clocked(reset=1)
    for _ in range(8):
        clocked(load=1, sequential=1, itemID=8, unitCost=65535, quantity=255)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=4)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=6)
    evaluate(probe=1, sequential=1, op=0, itemID=8)
    # the pointer wrapped to 0 after the eighth sequential write
    clocked(load=1, sequential=1, itemID=9, unitCost=1, quantity=1)
    evaluate(probe=1, sequential=1, op=0, itemID=9)
    evaluate(probe=1, sequential=1, op=0, itemID=8)
    evaluate(probe=1, op=3)
    evaluate(probe=1, op=6)

    # --- weighted average rounding: large numerator, non-zero remainder ---
    clocked(reset=1)
    clocked(load=1, itemID=1, unitCost=65535, quantity=254, address=0)
    clocked(load=1, itemID=2, unitCost=1, quantity=1, address=1)
    evaluate(probe=1, op=5)
    evaluate(probe=1, op=6)
    evaluate(probe=1, op=1, address=0)
    evaluate(probe=1, op=2, address=0, packSize=7)
    return steps


# ---------------------------------------------------------------------------
# randomized scenarios
# ---------------------------------------------------------------------------
def random_steps(seed, n_steps, profile="mixed"):
    rng = random.Random(seed)
    steps = []
    known_ids = []

    def clocked(**kwargs):
        steps.append((make_inputs(**kwargs), True))

    def evaluate(**kwargs):
        steps.append((make_inputs(**kwargs), False))

    def pick_id():
        if profile == "search" and known_ids and rng.random() < 0.6:
            return rng.choice(known_ids)
        if profile == "edge":
            return rng.choice(ID_POOL)
        if rng.random() < 0.35 and known_ids:
            return rng.choice(known_ids)
        return rng.randrange(0, 1 << 16)

    def pick_cost():
        if profile == "edge":
            return rng.choice(COST_POOL)
        if profile == "weighted":
            return rng.choice([32767, 32768, 65535, 65534, 30000, 20000,
                               rng.randrange(0, 1 << 16)])
        return rng.randrange(0, 1 << 16)

    def pick_qty():
        if profile == "edge":
            return rng.choice(QTY_POOL)
        if profile == "weighted":
            return rng.choice([1, 2, 3, 127, 128, 200, 255,
                               rng.randrange(0, 256)])
        return rng.randrange(0, 256)

    def pick_pack():
        if profile == "edge":
            return rng.choice(PACK_POOL)
        return rng.randrange(0, 256)

    # every scenario begins from a clean store
    clocked(reset=1)
    known_ids = []

    for _ in range(n_steps):
        dice = rng.random()
        if dice < 0.08:
            clocked(reset=1)
            known_ids = []
        elif dice < 0.30:
            item = pick_id()
            clocked(load=1, itemID=item, unitCost=pick_cost(),
                    quantity=pick_qty(), address=rng.randrange(8))
            known_ids.append(item)
        elif dice < 0.46:
            item = pick_id()
            clocked(load=1, sequential=1, itemID=item, unitCost=pick_cost(),
                    quantity=pick_qty())
            known_ids.append(item)
        else:
            op = rng.randrange(8)
            sequential = rng.randrange(2)
            if op <= 2:
                if sequential:
                    item = pick_id()
                else:
                    item = 0
                evaluate(probe=1, op=op, sequential=sequential,
                         itemID=item, address=rng.randrange(8),
                         packSize=pick_pack())
            else:
                evaluate(probe=1, op=op, packSize=pick_pack(),
                         address=rng.randrange(8),
                         sequential=rng.randrange(2),
                         itemID=pick_id())
    return steps


def filled_store_probe_steps(seed, n_probes):
    """Fill all eight slots, then run many probes without changing state."""
    rng = random.Random(seed)
    steps = []
    steps.append((make_inputs(reset=1), True))
    for index in range(8):
        steps.append((make_inputs(load=1, sequential=1,
                                  itemID=rng.choice(ID_POOL),
                                  unitCost=rng.choice(COST_POOL),
                                  quantity=rng.choice(QTY_POOL)), True))
    # a few overwrites keep the pointer and duplicate IDs interesting
    for _ in range(4):
        steps.append((make_inputs(load=1, sequential=1,
                                  itemID=rng.choice(ID_POOL),
                                  unitCost=rng.choice(COST_POOL),
                                  quantity=rng.choice(QTY_POOL)), True))
    for _ in range(n_probes):
        op = rng.randrange(8)
        steps.append((make_inputs(probe=1, op=op,
                                  sequential=rng.randrange(2),
                                  itemID=rng.choice(ID_POOL + [0, 1]),
                                  address=rng.randrange(8),
                                  packSize=rng.choice(PACK_POOL)), False))
    return steps


def partial_store_steps(seed, n_probes):
    """Partly filled store: direct probes of valid and invalid addresses."""
    rng = random.Random(seed)
    steps = [(make_inputs(reset=1), True)]
    for index in range(rng.randrange(1, 8)):
        steps.append((make_inputs(load=1, itemID=rng.choice(ID_POOL),
                                  unitCost=rng.choice(COST_POOL),
                                  quantity=rng.choice(QTY_POOL),
                                  address=index), True))
    for _ in range(n_probes):
        op = rng.randrange(8)
        steps.append((make_inputs(probe=1, op=op, address=rng.randrange(8),
                                  sequential=rng.randrange(2),
                                  itemID=rng.choice(ID_POOL),
                                  packSize=rng.choice(PACK_POOL)), False))
    return steps


def arithmetic_grid_steps():
    """Dense grid over the multiplication and division input spaces."""
    steps = [(make_inputs(reset=1), True)]
    costs = [0, 1, 2, 3, 255, 256, 511, 1000, 32767, 32768, 65534, 65535]
    quantities = [0, 1, 2, 3, 127, 128, 200, 254, 255]
    # op=001: unitCost * quantity over boundary values
    for cost in costs:
        for qty in quantities:
            steps.append((make_inputs(load=1, itemID=77, unitCost=cost,
                                      quantity=qty, address=0), True))
            steps.append((make_inputs(probe=1, op=1, address=0), False))
    # op=010: quantity / packSize over boundary values (including packSize=0)
    packs = [0, 1, 2, 3, 4, 5, 7, 8, 16, 63, 64, 100, 127, 128, 200, 254, 255]
    for qty in [0, 1, 2, 3, 7, 8, 100, 127, 128, 200, 254, 255]:
        for pack in packs:
            steps.append((make_inputs(load=1, itemID=78, unitCost=0,
                                      quantity=qty, address=1), True))
            steps.append((make_inputs(probe=1, op=2, address=1,
                                      packSize=pack), False))
    return steps


def all_cases():
    """Return [(case_name, steps)] for the whole test suite.

    Case names must be alphanumeric: the test-script lexer rejects '_' in the
    output-file name.
    """
    return [
        ("directed", directed_steps()),
        ("arithgrid", arithmetic_grid_steps()),
        ("randommixed", random_steps(20261124, 700, "mixed")),
        ("randomedge", random_steps(1234567, 700, "edge")),
        ("randomsearch", random_steps(987654, 600, "search")),
        ("randomweighted", random_steps(555123, 600, "weighted")),
        ("randombig", random_steps(424242, 1000, "mixed")),
        ("randomsearch2", random_steps(777777, 1000, "search")),
        ("randomedge2", random_steps(918273, 1000, "edge")),
        ("filledprobe", filled_store_probe_steps(31415, 900)),
        ("partialprobe", partial_store_steps(27182, 600)),
    ]
