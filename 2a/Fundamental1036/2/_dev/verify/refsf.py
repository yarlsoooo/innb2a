"""Independent reference model for Project 2 (StockFlow), derived only from
_dev/spec.txt section 3 (Tasks 1..6).  No builder code consulted.

State: 8 records {id(16b), cost(16b unsigned), qty(8b unsigned), valid(1b)}
plus a 3-bit sequential-write pointer.

Clock edge (tick+tock):
  reset=1            -> all invalid, pointer = 0
  load=1, seq=0      -> record[address] = inputs, valid=1, pointer unchanged
  load=1, seq=1      -> w = first invalid location scanning circularly from
                        pointer; if all valid, w = pointer; write there;
                        pointer = (w+1) mod 8
  otherwise          -> no change
"""


class StockFlow:
    def __init__(self):
        self.rec = [{"id": 0, "cost": 0, "qty": 0, "valid": 0} for _ in range(8)]
        self.ptr = 0

    # -- state update on a clock edge -------------------------------------
    def clock(self, inp):
        if inp["reset"]:
            for r in self.rec:
                r["valid"] = 0
            self.ptr = 0
            return
        if inp["load"]:
            if not inp["sequential"]:
                a = inp["address"] & 7
                self.rec[a] = {
                    "id": inp["itemID"] & 0xFFFF,
                    "cost": inp["unitCost"] & 0xFFFF,
                    "qty": inp["quantity"] & 0xFF,
                    "valid": 1,
                }
            else:
                w = None
                for i in range(8):
                    cand = (self.ptr + i) % 8
                    if not self.rec[cand]["valid"]:
                        w = cand
                        break
                if w is None:
                    w = self.ptr
                self.rec[w] = {
                    "id": inp["itemID"] & 0xFFFF,
                    "cost": inp["unitCost"] & 0xFFFF,
                    "qty": inp["quantity"] & 0xFF,
                    "valid": 1,
                }
                self.ptr = (w + 1) % 8

    # -- record selection for record-level ops 000/001/010 ----------------
    def select(self, inp):
        """Returns (record, address) or (None, None)."""
        if inp["sequential"]:
            target = inp["itemID"] & 0xFFFF
            for a in range(8):  # lowest address wins on duplicate IDs
                r = self.rec[a]
                if r["valid"] and r["id"] == target:
                    return r, a
            return None, None
        a = inp["address"] & 7
        r = self.rec[a]
        return (r, a) if r["valid"] else (None, None)

    # -- combinational outputs for current inputs/state -------------------
    def outputs(self, inp):
        z = {
            "outID": 0, "outCost": 0, "outQuantity": 0, "outAddress": 0,
            "result": 0, "quotient": 0, "remainder": 0,
            "found": 0, "overflow": 0, "divZero": 0,
        }
        if not inp["probe"]:
            return z
        op = inp["op"] & 7
        if op == 7:  # reserved
            return z

        if op in (0, 1, 2):  # record-level
            r, a = self.select(inp)
            if r is None:
                return z
            out = dict(z)
            out["found"] = 1
            out["outID"] = r["id"]
            out["outCost"] = r["cost"]
            out["outQuantity"] = r["qty"]
            out["outAddress"] = a
            if op == 1:
                prod = r["cost"] * r["qty"]
                out["result"] = prod & 0xFFFF
                out["overflow"] = 1 if prod > 65535 else 0
            elif op == 2:
                ps = inp["packSize"] & 0xFF
                if ps == 0:
                    # all arithmetic outputs 0, divZero=1, overflow=0
                    out["divZero"] = 1
                else:
                    q, rem = divmod(r["qty"], ps)
                    out["quotient"] = q & 0xFFFF       # zero-extended
                    out["remainder"] = rem & 0xFFFF    # zero-extended
                    out["result"] = q if rem == 0 else q + 1
            # op == 0: no arithmetic outputs
            return out

        # global ops 011..110
        valid = [r for r in self.rec if r["valid"]]
        if op == 3:  # valid record count
            z["result"] = len(valid)
        elif op == 4:  # total stock quantity
            z["result"] = sum(r["qty"] for r in valid) & 0xFFFF
        elif op == 5:  # total stock value, exact overflow
            tot = sum(r["cost"] * r["qty"] for r in valid)
            z["result"] = tot & 0xFFFF
            z["overflow"] = 1 if tot > 65535 else 0
        elif op == 6:  # exact weighted average unit cost
            N = sum(r["cost"] * r["qty"] for r in valid)
            D = sum(r["qty"] for r in valid)
            if D == 0:
                z["divZero"] = 1
            else:
                z["quotient"] = (N // D) & 0xFFFF
                z["remainder"] = (N % D) & 0xFFFF
                z["result"] = (N // D) & 0xFFFF
        return z


KEYS = ["outID", "outCost", "outQuantity", "outAddress", "result",
        "quotient", "remainder", "found", "overflow", "divZero"]

# widths (bits) for normalising printed values
WIDTH = {"outID": 16, "outCost": 16, "outQuantity": 8, "outAddress": 3,
         "result": 16, "quotient": 16, "remainder": 16, "found": 1,
         "overflow": 1, "divZero": 1}


def norm(v, bits):
    v &= (1 << bits) - 1
    if bits == 16 and v & 0x8000:
        v -= 0x10000
    return v


if __name__ == "__main__":
    m = StockFlow()
    base = dict(itemID=0, unitCost=0, quantity=0, address=0, load=0,
                probe=0, sequential=0, reset=0, op=0, packSize=0)

    def step(**kw):
        inp = dict(base)
        inp.update(kw)
        return inp

    # reset then direct load 3 records
    m.clock(step(reset=1))
    m.clock(step(load=1, address=2, itemID=10, unitCost=100, quantity=5))
    m.clock(step(load=1, address=5, itemID=20, unitCost=300, quantity=0))
    o = m.outputs(step(probe=1, op=0, address=2))
    assert (o["found"], o["outID"], o["outCost"], o["outQuantity"],
            o["outAddress"]) == (1, 10, 100, 5, 2), o
    o = m.outputs(step(probe=1, op=0, address=5))
    assert o["found"] == 1 and o["outQuantity"] == 0, o
    # invalid location
    o = m.outputs(step(probe=1, op=0, address=0))
    assert all(o[k] == 0 for k in KEYS), o
    # op 001: 100*5 = 500
    o = m.outputs(step(probe=1, op=1, address=2))
    assert o["result"] == 500 and o["overflow"] == 0, o
    # op 002: qty 5 / packSize 2 -> q=2 r=1 result=3
    o = m.outputs(step(probe=1, op=2, address=2, packSize=2))
    assert (o["quotient"], o["remainder"], o["result"], o["divZero"]) == (2, 1, 3, 0), o
    # div by zero
    o = m.outputs(step(probe=1, op=2, address=2, packSize=0))
    assert (o["quotient"], o["remainder"], o["result"], o["divZero"], o["overflow"]) == (0, 0, 0, 1, 0), o
    # global count=2, qty total=5
    o = m.outputs(step(probe=1, op=3))
    assert o["result"] == 2 and o["found"] == 0 and o["outID"] == 0, o
    o = m.outputs(step(probe=1, op=4))
    assert o["result"] == 5, o
    # total value 500
    o = m.outputs(step(probe=1, op=5))
    assert o["result"] == 500 and o["overflow"] == 0, o
    # weighted avg: N=500, D=5 -> 100 r 0
    o = m.outputs(step(probe=1, op=6))
    assert (o["quotient"], o["remainder"], o["result"], o["divZero"]) == (100, 0, 100, 0), o
    # D=0 -> divZero
    m.clock(step(reset=1))
    m.clock(step(load=1, address=0, itemID=1, unitCost=7, quantity=0))
    o = m.outputs(step(probe=1, op=6))
    assert o["divZero"] == 1 and o["result"] == 0, o
    # ID search lowest address
    m.clock(step(reset=1))
    m.clock(step(load=1, sequential=1, itemID=5, unitCost=1, quantity=1))  # addr0
    m.clock(step(load=1, sequential=1, itemID=5, unitCost=2, quantity=2))  # addr1
    o = m.outputs(step(probe=1, op=0, sequential=1, itemID=5))
    assert (o["found"], o["outAddress"], o["outCost"]) == (1, 0, 1), o
    # sequential load into first invalid: ptr after 2 writes = 2, reset ptr->0
    m.ptr = 0
    m.clock(step(load=1, sequential=1, itemID=9, unitCost=3, quantity=3))
    assert m.rec[2]["valid"] == 1 and m.rec[2]["id"] == 9, m.rec
    # fill all 8 then overwrite at pointer
    m.clock(step(reset=1))
    for i in range(8):
        m.clock(step(load=1, sequential=1, itemID=100 + i, unitCost=i, quantity=1))
    assert m.ptr == 0 and all(r["valid"] for r in m.rec)
    m.clock(step(load=1, sequential=1, itemID=77, unitCost=9, quantity=9))
    assert m.rec[0]["id"] == 77 and m.ptr == 1, (m.rec[0], m.ptr)
    # reserved op 111 all zero
    o = m.outputs(step(probe=1, op=7))
    assert all(o[k] == 0 for k in KEYS), o
    print("refsf self-check OK")
