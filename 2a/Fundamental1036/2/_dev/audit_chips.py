import re, os, sys, json

BUILTINS = {
    'Nand','Not','And','Or','Xor','Mux','DMux','Not16','And16','Or16','Xor16',
    'Mux16','Mux4Way16','Mux8Way16','DMux4Way','DMux8Way','HalfAdder','FullAdder',
    'Add16','Inc16','ALU','DFF','Bit','Register','RAM8','RAM64','RAM512','RAM4K',
    'RAM16K','PC','Screen','Keyboard','Mux4Way','Mux8Way','DMux4Way16','DMux8Way16',
}

def read_text(p):
    b = open(p,'rb').read()
    for enc in ('utf-8-sig','utf-8','gbk'):
        try:
            return b.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return b.decode('utf-8','replace'), 'replace'

def parse(p):
    txt, enc = read_text(p)
    # strip block comments and line comments
    txt2 = re.sub(r'/\*.*?\*/', '', txt, flags=re.S)
    txt2 = re.sub(r'//[^\n]*', '', txt2)
    parts = re.findall(r'(?m)^\s*([A-Za-z][A-Za-z0-9]*)\s*\(', txt2)
    custom = sorted({p for p in parts if p not in BUILTINS})
    return txt, enc, parts, custom

def audit(folder, tops):
    files = {}
    for f in os.listdir(folder):
        if f.lower().endswith('.hdl'):
            name = f[:-4]
            files[name] = f
    deps = {}
    info = {}
    for name, f in files.items():
        txt, enc, parts, custom = parse(os.path.join(folder,f))
        deps[name] = custom
        info[name] = (enc, len(txt), os.path.getsize(os.path.join(folder,f)))
    reach = set()
    stack = list(tops)
    while stack:
        c = stack.pop()
        if c in reach: continue
        reach.add(c)
        stack.extend(deps.get(c, []))
    return files, deps, reach, info

if __name__ == '__main__':
    folder = sys.argv[1] if len(sys.argv)>1 else 'Coursework Assignment'
    tops = sys.argv[2:] or ['CustomALU','StockFlow']
    files, deps, reach, info = audit(folder, tops)
    print(f'folder: {os.path.abspath(folder)}')
    print(f'files ({len(files)}):')
    for n in sorted(files): print(f'  {n:16} enc={info[n][0]:12} chars={info[n][1]:6} bytes={info[n][2]}')
    print('\ndeps:')
    for n in sorted(deps): print(f'  {n:16} -> {", ".join(deps[n]) or "-"}')
    print(f'\nreachable ({len(reach)}): {", ".join(sorted(reach))}')
    missing = sorted(reach - set(files))
    dead = sorted(set(files) - reach)
    print(f'missing files: {missing}')
    print(f'UNREACHABLE (dead) files: {dead}')
