"""Independent reference model for Project 1 (CustomALU), derived only from
_dev/spec.txt sections 2.2, Task 1..Task 5.  No builder code consulted.

Signed 16-bit semantics.  Exact mathematical results are computed in Python
unbounded ints, then reduced to 16 bits (two's complement) for `out`.
"""

MIN16 = -32768
MAX16 = 32767


def s16(v):
    """Interpret low 16 bits of v as a signed 16-bit value."""
    v &= 0xFFFF
    return v - 0x10000 if v & 0x8000 else v


def low16(v):
    """Low 16 bits of exact result, interpreted as signed 16-bit output."""
    return s16(v)


def in_range16(v):
    return MIN16 <= v <= MAX16


# ----------------------------------------------------------------------------
# two-input arithmetic overflow (Task 1): flag iff the exact result is outside
# signed 16-bit range.
# ----------------------------------------------------------------------------
def alu_op_2input_add(x, y):
    r = x + y
    return low16(r), 0 if in_range16(r) else 1


def alu_op_2input_sub(x, y):
    r = x - y
    return low16(r), 0 if in_range16(r) else 1


# ----------------------------------------------------------------------------
# three-input exact arithmetic (Task 2) and saturating (Task 5)
# ----------------------------------------------------------------------------
def _three_exact(op, x, y, z):
    # Task 2 ops 5..8 and the matching Task 5 saturating ops 21..23 share the
    # same exact expressions: x+y+z, x+y-z, x-y+z, x-y-z.
    if op in (0b00101, 0b10101):  # 5/21  x+y+z
        return x + y + z
    if op in (0b00110, 0b10110):  # 6/22  x+y-z
        return x + y - z
    if op in (0b00111, 0b10111):  # 7/23  x-y+z
        return x - y + z
    if op == 0b01000:  # 8  x-y-z
        return x - y - z
    raise ValueError(op)


def alu_three_input(op, x, y, z):
    """Task 2: out = low 16 bits of exact result; overflow iff exact result
    unrepresentable (intermediate overflow irrelevant)."""
    r = _three_exact(op, x, y, z)
    return low16(r), 0 if in_range16(r) else 1


def saturate(r):
    if r > MAX16:
        return MAX16
    if r < MIN16:
        return MIN16
    return r


def alu_saturating(op, x, y, z):
    """Task 5: sat(r); overflow = 1 exactly when saturated."""
    r = _three_exact(op, x, y, z)
    s = saturate(r)
    return s, 0 if s == r else 1


# ----------------------------------------------------------------------------
# Task 3 comparisons / min / max (signed, 16-bit 0/1 result, overflow 0)
# ----------------------------------------------------------------------------
def alu_compare(op, x, y, z):
    if op == 0b01110:  # 14  x < y
        v = 1 if x < y else 0
    elif op == 0b01111:  # 15  x == y
        v = 1 if x == y else 0
    elif op == 0b10000:  # 16  x < z
        v = 1 if x < z else 0
    elif op == 0b10001:  # 17  x == z
        v = 1 if x == z else 0
    elif op == 0b10010:  # 18  y < z
        v = 1 if y < z else 0
    elif op == 0b10011:  # 19  y == z
        v = 1 if y == z else 0
    elif op == 0b01001:  # 9   min(x,y)
        v = min(x, y)
    elif op == 0b01010:  # 10  max(x,y)
        v = max(x, y)
    elif op == 0b01011:  # 11  min(x,y,z)
        v = min(x, y, z)
    elif op == 0b01100:  # 12  max(x,y,z)
        v = max(x, y, z)
    else:
        raise ValueError(op)
    return v & 0xFFFF if v >= 0 else s16(v), 0


# ----------------------------------------------------------------------------
# Task 4 median and dynamic clamp (overflow = 0)
# ----------------------------------------------------------------------------
def alu_median(x, y, z):
    return sorted([x, y, z])[1], 0


def alu_clamp(x, y, z):
    low = min(y, z)
    high = max(y, z)
    if x < low:
        v = low
    elif x > high:
        v = high
    else:
        v = x
    return v, 0


# ----------------------------------------------------------------------------
# Full chip model
# ----------------------------------------------------------------------------
def alu_expected(x, y, z, op):
    x, y, z = s16(x), s16(y), s16(z)
    op &= 0x1F
    if op == 0b00000:  # 0 select x
        return x, 0
    if op == 0b00001:  # 1 select y
        return y, 0
    if op == 0b00010:  # 2 select z
        return z, 0
    if op == 0b00011:  # 3 x+y
        return alu_op_2input_add(x, y)
    if op == 0b00100:  # 4 x-y
        return alu_op_2input_sub(x, y)
    if op in (0b00101, 0b00110, 0b00111, 0b01000):  # 5,6,7,8
        return alu_three_input(op, x, y, z)
    if op in (0b01001, 0b01010, 0b01011, 0b01100, 0b01110, 0b01111,
              0b10000, 0b10001, 0b10010, 0b10011):  # 9,10,11,12,14..19
        return alu_compare(op, x, y, z)
    if op == 0b01101:  # 13 median
        return alu_median(x, y, z)
    if op == 0b10100:  # 20 clamp
        return alu_clamp(x, y, z)
    if op in (0b10101, 0b10110, 0b10111):  # 21,22,23 saturating
        return alu_saturating(op, x, y, z)
    # 11000-11111 reserved
    return 0, 0


if __name__ == "__main__":
    # quick sanity spot checks straight from the spec narrative
    assert alu_expected(1, 2, 3, 4) == (-1, 0)
    assert alu_expected(1, 2, 3, 5) == (6, 0)
    assert alu_expected(32767, 1, 0, 5) == (-32768, 1)
    assert alu_expected(32767, 1, -1, 5) == (32767, 0)  # intermediate overflows
    # intermediate 16-bit sum overflows but exact final result is representable
    assert alu_expected(32767, 1, -1, 5) == (32767, 0)
    assert alu_expected(-32768, -1, 1, 5) == (-32768, 0)
    assert alu_expected(1, 2, 3, 22) == (0, 0)  # 1+2-3
    assert alu_expected(0, 3, 5, 13) == (3, 0)
    assert alu_expected(-5, 3, 5, 20) == (3, 0)
    assert alu_expected(9, 3, 5, 20) == (5, 0)
    assert alu_expected(4, 3, 5, 20) == (4, 0)
    assert alu_expected(4, 5, 3, 20) == (4, 0)  # unordered endpoints
    assert alu_expected(0, 0, 0, 31) == (0, 0)
    print("refalu self-check OK")
