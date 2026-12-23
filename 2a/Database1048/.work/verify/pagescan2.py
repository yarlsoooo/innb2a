import re, glob, os
out=open(r".work\verify\pagescan.out.txt","w",encoding="utf-8")
for f in sorted(glob.glob(r".work\txt\LSDBI_00[789]*.txt")) + sorted(glob.glob(r".work\txt\LSDBI_010*.txt")):
    t = open(f, encoding="utf-8").read()
    pages = t.split("\f")
    out.write("="*70+"\n")
    out.write(os.path.basename(f)+" pages_split="+str(len(pages))+"\n")
    for i,p in enumerate(pages,1):
        lines=[l.rstrip() for l in p.splitlines() if l.strip()]
        if not lines:
            out.write(f"  PDF {i:>3}: <empty>\n"); continue
        tail = " | ".join(x.strip()[:70] for x in lines[-2:])
        out.write(f"  PDF {i:>3}: head={lines[0].strip()[:55]!r} tail={tail!r}\n")
out.close()
