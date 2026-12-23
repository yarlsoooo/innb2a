"""Fix: 1-bit -> 16-bit zero extension must select 0 / 0x0001, not 0 / 0xFFFF.
Adds a one16 constant built from the built-in Inc16 and uses it in the eight
valid-bit zero extenders of StockFlow."""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, "StockFlow.hdl")
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

text, n = re.subn(r"Mux16\(a=false, b=true, sel=valid([0-7]), out=validBit\1\);",
                  r"Mux16(a=false, b=one16, sel=valid\1, out=validBit\1);",
                  text)
assert n == 8, n

# insert the one16 constant right before the first zero extender
text = text.replace(
    "    Mux16(a=false, b=one16, sel=valid0, out=validBit0);",
    "    // Zero-extend the valid bits to the value 1: one16 = 0x0001 is built\n"
    "    // from the built-in Inc16 applied to the constant 0.\n"
    "    Inc16(in=false, out=one16);\n"
    "    Mux16(a=false, b=one16, sel=valid0, out=validBit0);",
    1)

with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
print("patched StockFlow.hdl (%d extenders)" % n)
