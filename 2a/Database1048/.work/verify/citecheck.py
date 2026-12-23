import re, glob, os, collections
maxp={'L7':35,'L8':20,'L9':35,'L10':42}
for f in sorted(glob.glob(r".work\draft\def-sql\*.md")):
    t=open(f,encoding="utf-8").read()
    cites=re.findall(r'L(7|8|9|10) p(\d+)', t)
    bad=[c for c in cites if int(c[1])>maxp['L'+c[0]]]
    cnt=collections.Counter('L'+a+' p'+b for a,b in cites)
    print(os.path.basename(f), 'citations=',len(cites),'BAD=',bad)
    print('   ', sorted(cnt.items(), key=lambda x:int(re.search(r'p(\d+)',x[0]).group(1))))
    for pat in ['任务卡','TODO','待补','xxx','XXX']:
        if pat in t: print('   !! contains', pat)
