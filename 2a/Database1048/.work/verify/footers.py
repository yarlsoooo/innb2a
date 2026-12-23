import re, glob, os
files = sorted(glob.glob(r".work\txt\LSDBI_00[789]*.txt")) + sorted(glob.glob(r".work\txt\LSDBI_010*.txt"))
out=open(r".work\verify\footers.txt","w",encoding="utf-8")
for f in files:
    t = open(f, encoding='utf-8').read()
    pages = t.split('\f')
    out.write('='*70+'\n'+os.path.basename(f)+'\n')
    nums=[]
    for i,p in enumerate(pages,1):
        lines=[l.rstrip() for l in p.splitlines() if l.strip()]
        if not lines: out.write(f'  PDF {i}: EMPTY\n'); continue
        # find lines that are just a number (right aligned)
        foot=[l.strip() for l in lines if re.fullmatch(r'\d{1,3}', l.strip())]
        # also find number at very end of final line
        last=lines[-1]
        m=re.search(r'(\d{1,3})\s*$', last)
        out.write(f'  PDF {i}: standalone={foot} lastline={last!r}\n')
        if foot: nums.append((i,int(foot[-1])))
    out.write(f'  MAP: {nums}\n')
out.close()
