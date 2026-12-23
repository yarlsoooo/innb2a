import re, sys, glob, os
for f in sorted(glob.glob(r'.work\txt\LSDBI_00[789]*.txt')) + sorted(glob.glob(r'.work\txt\LSDBI_010*.txt')):
    t = open(f, encoding='utf-8').read()
    pages = t.split('\f')
    print('='*80)
    print(os.path.basename(f), 'pages_split=', len(pages))
    for i,p in enumerate(pages,1):
        lines=[l.rstrip() for l in p.splitlines() if l.strip()]
        if not lines:
            print(f'  PDFpage {i:>3}: <empty>'); continue
        # footer candidates: last 3 lines
        tail = lines[-3:]
        print(f'  PDFpage {i:>3}: first="{lines[0][:60]}" | tail={tail}')
