"""Second built-in-first pass: store the 8-bit stock quantity in the built-in
16-bit Register instead of the hand-made SfReg8 helper.

* one SfZext8 zero-extends the quantity input once;
* the eight slot registers become built-in Register chips;
* the read path needs no per-slot zero extension any more;
* SfMul16x8 takes the 16-bit quantity bus but only uses its low 8 bits
  (quantity is defined as 8-bit by the coursework), so no truncation helper is
  needed per slot;
* SfReg8.hdl is deleted.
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
        raise SystemExit("%s: expected %d, got %d" % (name, expected, n))
    return new


sf = read("StockFlow.hdl")

# 1. one zero-extension of the quantity input, before the storage section
sf = sub(
    sf,
    r"    // ---------------------------------------------------------------------\n"
    r"    // Section 4: record storage \(8 slots\)\n",
    "    // The quantity input is 8-bit but the slots use the built-in 16-bit\n"
    "    // Register, so it is zero extended once here (no hand-made register).\n"
    "    SfZext8(in=quantity, out=quantity16);\n\n"
    "    // ---------------------------------------------------------------------\n"
    "    // Section 4: record storage (8 slots)\n",
    1, "StockFlow: quantity zero extension")

# 2. hand-made 8-bit register -> built-in 16-bit Register
sf = sub(sf, r"SfReg8\(in=quantity, load=load([0-7]), out=qty\1\);",
         r"Register(in=quantity16, load=load\1, out=qty\1);",
         8, "StockFlow: quantity registers")

# 3. drop the per-slot zero extenders (no longer needed)
sf = sub(sf, r"    SfZext8\(in=qty([0-7]), out=qtyZ\1\);\n", "",
         8, "StockFlow: drop per-slot zero extenders")

# 4. rename the remaining qtyZ<n> references to qty<n>
sf = sub(sf, r"qtyZ([0-7])", r"qty\1", 16, "StockFlow: rename qtyZ refs")

write("StockFlow.hdl", sf)

# 5. multiplier: accept the 16-bit register bus, use only the low 8 bits
mul = read("SfMul16x8.hdl")
mul = sub(mul, r"    IN a\[16\], b\[8\];", "    IN a[16], b[16];", 1,
          "SfMul16x8: pin width")
mul = mul.replace(
    "// Exact unsigned 16-bit x 8-bit multiplier (the selected item value,\n"
    "// unitCost * quantity).  The 24-bit product is returned as (lo, hi);\n"
    "// overflow is simply hi != 0.  Horner form, most significant multiplier\n"
    "// bit first:  P <- 2*P + b[j]*a  for j = 7..0.",
    "// Exact unsigned 16-bit x 8-bit multiplier (the selected item value,\n"
    "// unitCost * quantity).  The multiplier bus b is 16 bits wide only because\n"
    "// the quantity is stored in the built-in 16-bit Register; quantity is an\n"
    "// 8-bit value, so only b[7..0] are used.  The 24-bit product is returned as\n"
    "// (lo, hi); overflow is simply hi != 0.  Horner form, most significant\n"
    "// multiplier bit first:  P <- 2*P + b[j]*a  for j = 7..0.")
write("SfMul16x8.hdl", mul)

path = os.path.join(ROOT, "SfReg8.hdl")
if os.path.exists(path):
    os.remove(path)
    print("removed SfReg8.hdl")

print("remaining .hdl files:")
for name in sorted(os.listdir(ROOT)):
    if name.endswith(".hdl"):
        print("  " + name)
