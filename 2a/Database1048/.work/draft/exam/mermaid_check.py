"""Validate the three Mermaid erDiagram blocks: syntax + diagram/DDL consistency."""
import re
import sys

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

PATH = sys.argv[1] if len(sys.argv) > 1 else r'C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work\draft\final\exam.md'
with open(PATH, encoding='utf-8') as f:
    doc = f.read()

tables = {m.lower() for m in re.findall(r'CREATE TABLE\s+([A-Za-z_][A-Za-z0-9_]*)', doc)}

ENTITY_RE = re.compile(r'^\s*([A-Z_][A-Z0-9_]*)\s*\{\s*$')
ATTR_RE = re.compile(r'^\s*([A-Za-z]+)\s+([A-Za-z_][A-Za-z0-9_]*)(?:\s+(PK|FK|UK))?(?:\s+".*")?\s*$')
REL_RE = re.compile(
    r'^\s*([A-Z_][A-Z0-9_]*)\s+([|o}{]{2})--([|o}{]{2})\s+([A-Z_][A-Z0-9_]*)\s*:\s*(.+?)\s*$')
LEGAL = {'||', '|o', 'o|', 'o{', '|{', '{o', '}|', '}o'}

blocks = re.findall(r'```mermaid\n(.*?)```', doc, re.S)
print('mermaid blocks found: %d' % len(blocks))
ok = 0
bad = 0

for n, block in enumerate(blocks, 1):
    lines = [l for l in block.splitlines() if l.strip()]
    print('\n-- block %d --' % n)
    errs = []
    if not lines or lines[0].strip() != 'erDiagram':
        print('FAIL: block does not start with erDiagram')
        bad += 1
        continue
    entities = set()
    rels = []
    attrs = {}
    cur = None
    in_block = False
    for l in lines[1:]:
        m = ENTITY_RE.match(l)
        if m:
            cur = m.group(1)
            entities.add(cur)
            attrs[cur] = []
            in_block = True
            continue
        if l.strip() == '}':
            in_block = False
            cur = None
            continue
        if in_block:
            m = ATTR_RE.match(l)
            if not m:
                errs.append('bad attribute line: %r' % l)
            else:
                attrs[cur].append(m.group(2))
            continue
        m = REL_RE.match(l)
        if not m:
            errs.append('bad relationship line: %r' % l)
            continue
        e1, c1, c2, e2, label = m.groups()
        if not label:
            errs.append('empty label on %s--%s' % (e1, e2))
        if c1 not in LEGAL or c2 not in LEGAL:
            errs.append('illegal cardinality token %r/%r' % (c1, c2))
        entities.add(e1)
        entities.add(e2)
        rels.append((e1, c1, c2, e2, label))

    print('  entities: %s' % ', '.join(sorted(entities)))
    print('  relationships: %d (%s)' % (
        len(rels), ', '.join('%s %s--%s %s' % (a, c1, c2, b) for a, c1, c2, b, _ in rels)))
    missing_tbl = sorted(e for e in entities if e.lower() not in tables)
    if missing_tbl:
        errs.append('entities without a CREATE TABLE: %s' % missing_tbl)
    else:
        print('  OK: every entity has a matching CREATE TABLE')
    no_attr = [e for e in entities if not attrs.get(e)]
    if no_attr:
        print('  NOTE: entities without attribute block: %s' % no_attr)

    if errs:
        bad += 1
        for e in errs:
            print('  FAIL: ' + e)
    else:
        ok += 1
        print('  PASS: block %d is well-formed' % n)

print('\nblocks OK: %d, blocks with problems: %d' % (ok, bad))
print('tables declared in document: %s' % ', '.join(sorted(tables)))
