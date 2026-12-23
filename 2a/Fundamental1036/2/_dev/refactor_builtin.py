"""Refactor the workspace HDL to prefer built-in chips over self-made helpers.

Built-in replacements applied:
  * hand-made equality comparators        -> built-in ALU (zr flag)
  * hand-made signed comparators          -> built-in ALU (ng flag) + sign rule
  * hand-made 3-to-8 decoder              -> built-in DMux8Way (in = true)
  * hand-made MSB extractor               -> built-in ALU (ng flag)
  * hand-made 16-bit zero / non-zero test -> built-in ALU (zr flag)
  * hand-made 16-bit masks                -> built-in Mux16 (a = false)
  * hand-made 8-bit / 3-bit masks         -> gating moved to Mux16 / SfMux3
  * hand-made 1-bit-to-16-bit zero extend -> built-in Mux16 (a=false, b=true)
  * hand-made 16-bit add with carry       -> built-in ALU (out, ng) + gates
  * one16 / min16 constants               -> built-in Inc16 / Not16
Removed helper files:
  Eq16, Less16, Msb16,
  SfDecode3, SfEq16, SfMask3, SfMask8, SfMask16, SfMsb16, SfNeq0, SfZero16,
  SfZext1
New helper file: Cmp16 (one built-in ALU + sign gate, replaces Less16+Eq16).
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(name):
    with open(os.path.join(ROOT, name), "r", encoding="utf-8") as f:
        return f.read()


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def sub(text, pattern, repl, expected, name):
    new, n = re.subn(pattern, repl, text)
    if n != expected:
        raise SystemExit("%s: expected %d replacement(s), got %d" % (name, expected, n))
    return new


# ---------------------------------------------------------------------------
# 1. New / rewritten helper chips
# ---------------------------------------------------------------------------
write("Cmp16.hdl", """// ============================================================================
// Cmp16.hdl - 16-bit comparison: signed "less" and equality
//
// Built-in first: the Hack ALU already computes a difference and reports the
// zero / negative flags of its result, so the equality test needs no gates at
// all and the signed "<" only needs the classic sign rule:
//
//   ALU(x=b, y=a, zx=0, nx=0, zy=0, ny=1, f=1, no=1)  ->  out = a - b
//       zr = 1  <=>  a == b
//       ng = 1  <=>  (a - b) < 0
//
//   if sign(a) != sign(b) then a < b <=> sign(a) = 1
//   else                      then a < b <=> sign(a - b) = 1
// (when the signs are equal a - b cannot overflow, so its sign is reliable)
//
//   a, b : 16-bit signed operands
//   less : 1 if a < b
//   eq   : 1 if a == b
// ============================================================================

CHIP Cmp16 {
    IN a[16], b[16];
    OUT less, eq;

    PARTS:
    // out = a - b: zy=0 keeps b, ny=1 gives ~a, f=1 adds, no=1 complements the
    // result, so out = ~(b + ~a) = a - b.
    ALU(x=b, y=a, zx=false, nx=false, zy=false, ny=true, f=true, no=true,
        zr=eq, ng=differenceNegative);

    // signed comparison: if the signs differ the negative operand is smaller,
    // otherwise the sign of the difference decides.
    Xor(a=a[15], b=b[15], out=signsDiffer);
    Mux(a=differenceNegative, b=a[15], sel=signsDiffer, out=less);
}
""")

write("Const16.hdl", """// ============================================================================
// Const16.hdl - the 0x7FFF (32767) constant used by the saturating modes
//
// No built-in chip can produce an arbitrary 16-bit constant (the ALU only
// gives 0, 1, -1 and functions of its inputs), so this is the one place where
// the bits have to be assembled by hand.  A chip output pin may be driven bit
// by bit; bits that are not driven read as 0, so only the fifteen 1 bits need
// a gate.
// ============================================================================

CHIP Const16 {
    OUT max[16];

    PARTS:
    Or(a=true, b=false, out=max[0]);
    Or(a=true, b=false, out=max[1]);
    Or(a=true, b=false, out=max[2]);
    Or(a=true, b=false, out=max[3]);
    Or(a=true, b=false, out=max[4]);
    Or(a=true, b=false, out=max[5]);
    Or(a=true, b=false, out=max[6]);
    Or(a=true, b=false, out=max[7]);
    Or(a=true, b=false, out=max[8]);
    Or(a=true, b=false, out=max[9]);
    Or(a=true, b=false, out=max[10]);
    Or(a=true, b=false, out=max[11]);
    Or(a=true, b=false, out=max[12]);
    Or(a=true, b=false, out=max[13]);
    Or(a=true, b=false, out=max[14]);
    And(a=false, b=false, out=max[15]);
}
""")

write("Ovf18.hdl", """// ============================================================================
// Ovf18.hdl - exact-overflow detector for an 18-bit exact sum
//
// A 16-bit signed result can represent every value in [-32768, 32767].  In
// 18-bit two's complement that interval is exactly the set of values whose
// upper three bits (bit 17, bit 16, bit 15) are all equal (000 or 111).
// Therefore:
//
//   ovf = NOT (bit17 == bit16 == bit15)
//
// Splitting the flag into a sign gives the two saturation directions:
//
//   pos (result >  32767) : bit17 = 0 and (bit16 or bit15) = 1
//   neg (result < -32768) : bit17 = 1 and not (bit16 and bit15) = 1
//
// Built-in first: bit 15 of the exact sum is taken with the ALU's ng flag
// (ng is exactly the sign bit of its output), so no hand-made bit extractor
// chip is needed.
//
// Inputs  : s[16], sExt1 (bit 16), sExt2 (bit 17) - the exact 18-bit result
// Outputs : ovf, pos, neg
// ============================================================================

CHIP Ovf18 {
    IN s[16], sExt1, sExt2;
    OUT ovf, pos, neg;

    PARTS:
    // bit 15 of the exact sum = the ALU's negative flag for out = s (out is
    // not needed, so that pin is left unconnected).
    ALU(x=s, y=false, zx=false, nx=false, zy=true, ny=false, f=true, no=false,
        ng=sMsb);

    // positive overflow: bit17 = 0, and the next bit(s) are not a 0 sign fill
    Not(in=sExt2, out=notSExt2);
    Or(a=sExt1, b=sMsb, out=upperOr);
    And(a=notSExt2, b=upperOr, out=posFlag);

    // negative overflow: bit17 = 1, but bits 16/15 are not an all-ones fill
    And(a=sExt1, b=sMsb, out=upperAnd);
    Not(in=upperAnd, out=notUpperAnd);
    And(a=sExt2, b=notUpperAnd, out=negFlag);

    // exact overflow = result outside the signed 16-bit range
    Or(a=posFlag, b=negFlag, out=ovf);

    // an output pin cannot be read back, so copy the flags out explicitly
    Or(a=posFlag, b=false, out=pos);
    Or(a=negFlag, b=false, out=neg);
}
""")

write("SfAdd16C.hdl", """// StockFlow helper: SfAdd16C
// 16-bit adder that also reports the carry-out of bit 15.
//
// Built-in first: the sum and its sign bit come from the built-in ALU (ng is
// exactly bit 15 of out), and the carry itself follows from the classic
// carry-out identity
//     carry = (a15 & b15) | ((a15 ^ b15) & ~sum15)
// which needs no extra adder.
CHIP SfAdd16C {
    IN a[16], b[16];
    OUT s[16], carry;

    PARTS:
    // out = a + b, ng = bit 15 of the sum
    ALU(x=a, y=b, zx=false, nx=false, zy=false, ny=false, f=true, no=false,
        out=s, ng=sumMsb);

    And(a=a[15], b=b[15], out=bothOne);
    Xor(a=a[15], b=b[15], out=differ);
    Not(in=sumMsb, out=notSumMsb);
    And(a=differ, b=notSumMsb, out=carryIfDiffer);
    Or(a=bothOne, b=carryIfDiffer, out=carry);
}
""")

write("SfDivStep.hdl", """// StockFlow helper: SfDivStep
// One restoring-division step.  Shifts the partial remainder r left by one,
// brings in the next numerator bit nbit, and if the shifted value is at least
// the divisor d, subtracts d (nd is the 16-bit two's complement of d) and sets
// the corresponding quotient bit.  The working values stay below 2*2040, so
// the difference fits in a signed 16-bit bus and bit 15 is never borrowed.
//
// Built-in first: shifted - d and its sign bit are produced by the built-in
// ALU (out = shifted + nd, ng = sign of the difference), so no bit extractor
// chip is needed.
CHIP SfDivStep {
    IN r[16], q[16], nbit, d[16], nd[16];
    OUT r2[16], q2[16];

    PARTS:
    Add16(a=r, b=r, out=rShift);
    Inc16(in=rShift, out=rShiftPlusBit);
    Mux16(a=rShift, b=rShiftPlusBit, sel=nbit, out=shifted);
    // out = shifted - d, ng = sign of the difference
    ALU(x=shifted, y=nd, zx=false, nx=false, zy=false, ny=false, f=true, no=false,
        out=shiftedMinusD, ng=minusDMsb);
    Not(in=minusDMsb, out=geD);
    Mux16(a=shifted, b=shiftedMinusD, sel=geD, out=r2);
    Add16(a=q, b=q, out=qShift);
    Inc16(in=qShift, out=qShiftPlusBit);
    Mux16(a=qShift, b=qShiftPlusBit, sel=geD, out=q2);
}
""")

# ---------------------------------------------------------------------------
# 2. CustomALU: Cmp16 instead of Less16/Eq16, constants from built-ins
# ---------------------------------------------------------------------------
alu = read("CustomALU.hdl")
alu = sub(alu, r"Less16\(", "Cmp16(", 7, "CustomALU: Less16 -> Cmp16")
alu = sub(alu, r"Eq16\(", "Cmp16(", 3, "CustomALU: Eq16 -> Cmp16")

# Const16 now only supplies max; min and one come from built-in Not16 / Inc16.
alu = sub(
    alu,
    r"    Const16\(max=max16, min=min16, one=one16\);",
    "    // max16 = 0x7FFF (self-made bit assembly), min16 = -max16-1 and\n"
    "    // one16 = 0+1 are produced with built-in Not16 / Inc16.\n"
    "    Const16(max=max16);\n"
    "    Not16(in=max16, out=min16);\n"
    "    Inc16(in=false, out=one16);",
    1, "CustomALU: constants")

alu = sub(alu, r"Signed comparison is done by Less16\.",
          "Signed comparison and equality are done by Cmp16, which is a single\n"
          "//    built-in ALU plus the sign rule (the ALU already reports zr and ng).",
          1, "CustomALU: header comment")
write("CustomALU.hdl", alu)

# ---------------------------------------------------------------------------
# 3. StockFlow: built-in decoder / comparators / masks / zero tests
# ---------------------------------------------------------------------------
sf = read("StockFlow.hdl")

sf = sub(
    sf,
    r"    SfDecode3\(addr=writeAddr,\n"
    r"              d0=dec0, d1=dec1, d2=dec2, d3=dec3,\n"
    r"              d4=dec4, d5=dec5, d6=dec6, d7=dec7\);",
    "    // Built-in DMux8Way with in=true is exactly a 3-to-8 one-hot decoder.\n"
    "    DMux8Way(in=true, sel=writeAddr,\n"
    "             a=dec0, b=dec1, c=dec2, d=dec3,\n"
    "             e=dec4, f=dec5, g=dec6, h=dec7);",
    1, "StockFlow: decoder")

sf = sub(
    sf,
    r"    SfEq16\(a=id([0-7]), b=itemID, out=idEqual\1\);",
    r"    ALU(x=id\1, y=itemID, zx=false, nx=false, zy=false, ny=true,\n"
    r"        f=true, no=true, zr=idEqual\1);",
    8, "StockFlow: id equality")

# 16-bit masks -> built-in Mux16 (a=false zeroes the bus when m=0)
sf = sub(sf, r"SfMask16\(in=(\w+), m=(\w+), out=(\w+)\);",
         r"Mux16(a=false, b=\1, sel=\2, out=\3);",
         len(re.findall(r"SfMask16\(", sf)), "StockFlow: 16-bit masks")

# 1-bit -> 16-bit zero extension -> built-in Mux16
sf = sub(sf, r"SfZext1\(in=valid([0-7]), out=validBit\1\);",
         r"Mux16(a=false, b=true, sel=valid\1, out=validBit\1);",
         8, "StockFlow: zext1")

# non-zero tests -> ALU zr + Not
sf = sub(sf, r"SfNeq0\(in=selectedProductHi, out=selectedProductOverflow\);",
         "ALU(x=selectedProductHi, y=false, zx=false, nx=false, zy=true,\n"
         "        ny=false, f=true, no=false, zr=selectedProductHiIsZero);\n"
         "    Not(in=selectedProductHiIsZero, out=selectedProductOverflow);",
         1, "StockFlow: product overflow test")
sf = sub(sf, r"SfNeq0\(in=totalValueHi, out=totalValueOverflow\);",
         "ALU(x=totalValueHi, y=false, zx=false, nx=false, zy=true,\n"
         "        ny=false, f=true, no=false, zr=totalValueHiIsZero);\n"
         "    Not(in=totalValueHiIsZero, out=totalValueOverflow);",
         1, "StockFlow: total value overflow test")
sf = sub(sf, r"SfNeq0\(in=dividerRemainder, out=dividerRemainderNonZero\);",
         "ALU(x=dividerRemainder, y=false, zx=false, nx=false, zy=true,\n"
         "        ny=false, f=true, no=false, zr=dividerRemainderIsZero);\n"
         "    Not(in=dividerRemainderIsZero, out=dividerRemainderNonZero);",
         1, "StockFlow: remainder test")

# 16-bit zero tests -> ALU zr
sf = sub(sf, r"SfZero16\(in=packSize16, out=packSizeIsZero\);",
         "ALU(x=packSize16, y=false, zx=false, nx=false, zy=true,\n"
         "        ny=false, f=true, no=false, zr=packSizeIsZero);",
         1, "StockFlow: packSize zero test")
sf = sub(sf, r"SfZero16\(in=totalQuantity, out=totalQuantityIsZero\);",
         "ALU(x=totalQuantity, y=false, zx=false, nx=false, zy=true,\n"
         "        ny=false, f=true, no=false, zr=totalQuantityIsZero);",
         1, "StockFlow: total quantity zero test")

# 8-bit / 3-bit masks: gate the 16-bit bus first, then take the low 8 bits;
# the 3-bit mask is a plain selection, done with the existing SfMux3 helper.
sf = sub(sf, r"    SfLow8\(in=readQuantity16, out=readQuantity\);\n", "", 1,
         "StockFlow: drop intermediate readQuantity")
sf = sub(sf, r"    SfMask8\(in=readQuantity, m=recordDataGate, out=outQuantity\);\n"
             r"    SfMask3\(in=readAddr, m=recordDataGate, out=outAddress\);",
         "    Mux16(a=false, b=readQuantity16, sel=recordDataGate,\n"
         "          out=readQuantityGated);\n"
         "    SfLow8(in=readQuantityGated, out=outQuantity);\n"
         "    SfMux3(a=false, b=readAddr, sel=recordDataGate, out=outAddress);",
         1, "StockFlow: quantity/address output gating")

# keep comments truthful
sf = sf.replace("SfEq16", "the built-in ALU equality test")
write("StockFlow.hdl", sf)

# ---------------------------------------------------------------------------
# 4. Remove helpers that the built-in chips now replace
# ---------------------------------------------------------------------------
for obsolete in ["Eq16.hdl", "Less16.hdl", "Msb16.hdl",
                 "SfDecode3.hdl", "SfEq16.hdl", "SfMask3.hdl", "SfMask8.hdl",
                 "SfMask16.hdl", "SfMsb16.hdl", "SfNeq0.hdl", "SfZero16.hdl",
                 "SfZext1.hdl"]:
    path = os.path.join(ROOT, obsolete)
    if os.path.exists(path):
        os.remove(path)
        print("removed %s" % obsolete)

print("\nremaining .hdl files:")
for name in sorted(os.listdir(ROOT)):
    if name.endswith(".hdl"):
        print("  " + name)

