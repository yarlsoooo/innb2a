"""Helper: map keywords to lecture slide footer pages."""
import re
import sys


def slides(path):
    txt = open(path, encoding='utf-8').read()
    blocks = txt.split('\f')
    out = []
    for i, b in enumerate(blocks):
        lines = [l.rstrip() for l in b.splitlines()]
        page = None
        for l in reversed(lines):
            s = l.strip()
            if s and re.fullmatch(r'\d{1,3}', s):
                page = int(s)
                break
        out.append((i, page, b))
    return out


def main():
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass
    path = sys.argv[1]
    kws = [k.lower() for k in sys.argv[2:]]
    limit = 14
    for i, page, b in slides(path):
        if any(k in b.lower() for k in kws):
            body = [l.strip() for l in b.splitlines() if l.strip()]
            print(f'===== block {i} | footer p{page} =====')
            for l in body[:limit]:
                print('  ' + l)
            print()


main()
