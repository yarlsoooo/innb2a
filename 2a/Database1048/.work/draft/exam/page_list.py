"""Print slide index / footer page / first line for a lecture text, to verify page refs."""
import re
import sys

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

path = sys.argv[1]
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 0
hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 6
blocks = open(path, encoding='utf-8').read().split('\f')
for idx, b in enumerate(blocks):
    lines = [l.strip() for l in b.splitlines() if l.strip()]
    page = None
    for l in reversed(lines):
        if re.fullmatch(r'\d{1,3}', l):
            page = int(l)
            break
    if page is None or not (lo <= page <= hi):
        continue
    first = lines[0] if lines else ''
    second = lines[1] if len(lines) > 1 else ''
    print('block %2d | footer p%-3s | %s || %s' % (idx, page, first[:60], second[:50]))
