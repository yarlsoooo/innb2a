"""Generate the highly repetitive StockFlow helper chips.

The generated .hdl files are the committed deliverables; this script only exists
so the repeated partial-product/division steps stay free of copy-paste typos.  Re-run from
the workspace root:

    python _dev/stock/gen_hdl.py
"""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def write(name, text):
    path = os.path.join(ROOT, name + ".hdl")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", path)


def gen_mul16x8():
    """P = sum_j b[j]*(a<<j), schoolbook partial products (Lecture 6)."""
    lines = []
    lines.append("// StockFlow helper: SfMul16x8")
    lines.append("// Exact unsigned 16-bit x 8-bit multiplier (the selected item value,")
    lines.append("// unitCost * quantity).  The multiplier bus b is 16 bits wide only because")
    lines.append("// the quantity is stored in the built-in 16-bit Register; quantity is an")
    lines.append("// 8-bit value, so only b[7..0] are used.")
    lines.append("//")
    lines.append("// Algorithm (Lecture 6, schoolbook binary multiplication): the product is the")
    lines.append("// sum of eight partial products.  Partial product j is the multiplicand a")
    lines.append("// shifted left by j and selected by multiplier bit b[j]:")
    lines.append("//")
    lines.append("//     P = b[0]*(a<<0) + b[1]*(a<<1) + ... + b[7]*(a<<7)")
    lines.append("//")
    lines.append("// A left shift by one is a doubling (Lecture 6), so the shifted rows x1..x7")
    lines.append("// are built by seven doublings of the 24-bit row.  The rows selected by b[j]")
    lines.append("// are then added together.  The 24-bit product is returned as (lo, hi); the")
    lines.append("// high bus only needs bits 16..23 because 65535 * 255 < 2^24, so overflow is")
    lines.append("// simply hi != 0.")
    lines.append("CHIP SfMul16x8 {")
    lines.append("    IN a[16], b[16];")
    lines.append("    OUT lo[16], hi[16];")
    lines.append("    PARTS:")
    lines.append("    // Rows xj = a << j (24-bit: low half xjlo, high half xjhi), j = 1..7.")
    lines.append("    // Doubling is simply adding the value to itself, so each row is one")
    lines.append("    // 32-bit addition (carry from the low half goes on into the high half).")
    lines.append("    SfAdd32(alo=a, ahi=false, blo=a, bhi=false, slo=x1lo, shi=x1hi);")
    for j in range(2, 8):
        p = j - 1
        lines.append("    SfAdd32(alo=x%dlo, ahi=x%dhi, blo=x%dlo, bhi=x%dhi, slo=x%dlo, shi=x%dhi);"
                     % (p, p, p, p, j, j))
    lines.append("")
    lines.append("    // Partial product j = (b[j] ? a<<j : 0).  Row 0 is a itself and has a")
    lines.append("    // zero high half.")
    lines.append("    Mux16(a=false, b=a, sel=b[0], out=t0lo);")
    for j in range(1, 8):
        lines.append("    Mux16(a=false, b=x%dlo, sel=b[%d], out=t%dlo);" % (j, j, j))
        lines.append("    Mux16(a=false, b=x%dhi, sel=b[%d], out=t%dhi);" % (j, j, j))
    lines.append("")
    lines.append("    // Sum the eight partial products as 24-bit values (low half + carry into")
    lines.append("    // the high half).  The additions stay below 2^24, so the high half never")
    lines.append("    // overflows.")
    for j in range(1, 8):
        a_lo = "t0lo" if j == 1 else "p%dlo" % (j - 1)
        a_hi = "false" if j == 1 else "p%dhi" % (j - 1)
        lines.append("    SfAdd32(alo=%s, ahi=%s, blo=t%dlo, bhi=t%dhi, slo=p%dlo, shi=p%dhi);"
                     % (a_lo, a_hi, j, j, j, j))
    lines.append("")
    lines.append("    // An internal node cannot drive an OUT pin directly, so copy the final")
    lines.append("    // 24-bit sum onto the output buses.")
    lines.append("    And16(a=p7lo, b=true, out=lo);")
    lines.append("    And16(a=p7hi, b=true, out=hi);")
    lines.append("}")
    lines.append("")
    write("SfMul16x8", "\n".join(lines))


def gen_div27x16():
    """27-step restoring division of a 27-bit numerator by a 16-bit divisor."""
    lines = []
    lines.append("// StockFlow helper: SfDiv27x16")
    lines.append("// Unsigned restoring division of a 27-bit numerator N = (nhi:nlo) by a")
    lines.append("// 16-bit divisor d.  One SfDivStep per numerator bit, most significant")
    lines.append("// first; after 27 steps q = N / d and r = N mod d (r < d).")
    lines.append("// Used for both the packaging calculation (N = quantity, d = packSize)")
    lines.append("// and the weighted average (N = exact total value, d = total quantity).")
    lines.append("CHIP SfDiv27x16 {")
    lines.append("    IN nlo[16], nhi[16], d[16];")
    lines.append("    OUT q[16], r[16];")
    lines.append("    PARTS:")
    lines.append("    Not16(in=d, out=notD);")
    lines.append("    Inc16(in=notD, out=nd);")
    prev_r = "false"
    prev_q = "false"
    for step, j in enumerate(range(26, -1, -1)):
        if j >= 16:
            bit = "nhi[%d]" % (j - 16)
        else:
            bit = "nlo[%d]" % j
        cur = step + 1
        if j == 0:
            out_r, out_q = "r", "q"
        else:
            out_r, out_q = "r%d" % cur, "q%d" % cur
        lines.append("    // numerator bit %d" % j)
        lines.append("    SfDivStep(r=%s, q=%s, nbit=%s, d=d, nd=nd, r2=%s, q2=%s);"
                     % (prev_r, prev_q, bit, out_r, out_q))
        prev_r, prev_q = out_r, out_q
    lines.append("}")
    lines.append("")
    write("SfDiv27x16", "\n".join(lines))


if __name__ == "__main__":
    gen_mul16x8()
    gen_div27x16()
