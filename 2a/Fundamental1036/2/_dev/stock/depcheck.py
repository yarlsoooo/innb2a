import os, re
BUILTIN = set("Nand Not And Or Xor Mux DMux DMux4Way DMux8Way Not16 And16 Or16 Mux16 Mux4Way16 Mux8Way16 Or8Way HalfAdder FullAdder Add16 Inc16 DFF Bit Register ARegister DRegister RAM8 RAM64 RAM512 RAM4K RAM16K ALU PC ROM32K Screen Keyboard".split())
files = {}
for name in os.listdir("."):
    if name.startswith("Sf") and name.endswith(".hdl") or name == "StockFlow.hdl":
        files[name[:-4]] = open(name, encoding="utf-8").read()
missing = set()
used = set()
for chip, text in files.items():
    body = text.split("PARTS:", 1)[1] if "PARTS:" in text else ""
    body = re.sub(r"//.*", "", body)
    for m in re.finditer(r"([A-Za-z][A-Za-z0-9]*)\s*\(", body):
        name = m.group(1)
        if name not in BUILTIN and name != chip:
            used.add(name)
            if name not in files:
                missing.add(name)
print("helper chips defined:", len(files) - 1)
print("external (non-defined, non-builtin) dependencies:", sorted(missing))
print("all referenced user chips:", sorted(used))
