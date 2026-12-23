"""Structural self-check of the assembled exam.md."""
import re
import sys

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

PATH = sys.argv[1] if len(sys.argv) > 1 else r'C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work\draft\final\exam.md'

with open(PATH, encoding='utf-8') as f:
    lines = f.read().splitlines()

errors = []
warnings = []

# 1. heading level <= 4
deep = [(i + 1, l) for i, l in enumerate(lines) if re.match(r'^#{5,}', l)]
if deep:
    errors.append('heading deeper than ####: %s' % deep[:3])

# 2. no Obsidian callouts
callouts = [(i + 1, l) for i, l in enumerate(lines) if re.match(r'^>\s*\[!', l)]
if callouts:
    errors.append('callout found: %s' % callouts[:3])

# 3. no leftover placeholders
ph = [l for l in lines if '<<<' in l or 'XXX' in l]
if ph:
    errors.append('placeholder left: %s' % ph[:3])

# 4. duplicate headings inside the same H1 section
h1_positions = [i for i, l in enumerate(lines) if re.match(r'^#\s+', l)]


def section_of(i):
    lo = 0
    for p in h1_positions:
        if p <= i:
            lo = p
    return lo


heads = [(i, len(m.group(1)), m.group(2).strip()) for i, l in enumerate(lines)
         for m in [re.match(r'^(#{1,4})\s+(.*)$', l)] if m]
seen = {}
for i, lvl, txt in heads:
    if lvl == 1:
        continue
    seen.setdefault((section_of(i), txt), []).append(i + 1)
dups = {k[1]: v for k, v in seen.items() if len(v) > 1}
if dups:
    errors.append('duplicate headings inside one volume section: %s' % dups)

# 5. question units (heading + block until next heading of same/higher level)
MARKERS = ['**Question.**', '**Answer.**', '**得分点**', '**中文批注**',
           '**常见错误答案**', '**验证', '**来源**']

qheads = []
for i, l in enumerate(lines):
    m = re.match(r'^(#{2,3})\s+(Q\d.*)$', l)
    if m:
        qheads.append((i, len(m.group(1)), m.group(2).strip()))

units = []   # (start, level, text, end)
for i, lvl, txt in qheads:
    end = len(lines)
    for j in range(i + 1, len(lines)):
        m = re.match(r'^(#{1,4})\s+', lines[j])
        if m and len(m.group(1)) <= lvl:
            end = j
            break
    units.append((i, lvl, txt, end))

units = [(i, lvl, txt, end, '\n'.join(lines[i:end])) for i, lvl, txt, end in units]


def ancestor_has_question(idx, lvl):
    for k in range(idx - 1, -1, -1):
        m = re.match(r'^(#{2,3})\s+Q\d', lines[k])
        if not m:
            continue
        if len(m.group(1)) < lvl:
            end = next((j for j in range(k + 1, idx)
                        if re.match(r'^(#{1,4})\s+', lines[j])
                        and len(re.match(r'^(#{1,4})', lines[j]).group(1)) <= len(m.group(1))), idx)
            return '**Question.**' in '\n'.join(lines[k:end])
    return False


missing = []
for i, lvl, txt, end, body in units:
    miss = [m for m in MARKERS if m not in body]
    if miss == ['**Question.**'] and ancestor_has_question(i, lvl):
        miss = []
    if miss:
        missing.append((txt, miss))
if missing:
    errors.append('question sections missing segments: %s' % missing[:8])

# 6. marks tag on every question heading
no_marks = [txt for _, _, txt, _, _ in units if '［' not in txt]
if no_marks:
    warnings.append('question heading without marks tag: %s' % no_marks[:5])

# 7. leaf question units (no child question heading inside their block)
leaves = []
for k, (i, lvl, txt, end, body) in enumerate(units):
    child = any(i2 > i and i2 < end and lvl2 > lvl for i2, lvl2, _, _, _ in units)
    if not child:
        leaves.append((i, lvl, txt, body))
err_rows = len([l for l in lines if re.match(r'^\|\s*考生若写成\s*\|', l)])
if err_rows != len(leaves):
    errors.append('error tables %d != leaf question units %d' % (err_rows, len(leaves)))

# 8. wikilinks balanced
opens = sum(l.count('[[') for l in lines)
closes = sum(l.count(']]') for l in lines)
if opens != closes:
    errors.append('wikilinks unbalanced: [[ %d vs ]] %d' % (opens, closes))

# 9. code fences balanced
fences = [l for l in lines if l.strip().startswith('```')]
if len(fences) % 2:
    errors.append('code fences not balanced: %d' % len(fences))

# 10. mermaid blocks
mer = re.findall(r'```mermaid\n(.*?)```', '\n'.join(lines), re.S)
if len(mer) != 3:
    warnings.append('expected 3 mermaid blocks, found %d' % len(mer))

# 11. verification segment must show real output, real test result, or an
#     explicit "no code" statement
no_verify = []
for _, _, txt, body in leaves:
    if not any(k in body for k in ('→', 'PASS', '原文', '核对', '无代码', '解析')):
        no_verify.append(txt)
if no_verify:
    warnings.append('verification without evidence: %s' % no_verify)

print('lines: %d' % len(lines))
print('headings: %d (h1=%d, h2=%d, h3=%d, h4=%d)' % (
    len(heads),
    sum(1 for _, l, _ in heads if l == 1),
    sum(1 for _, l, _ in heads if l == 2),
    sum(1 for _, l, _ in heads if l == 3),
    sum(1 for _, l, _ in heads if l == 4)))
print('question units: %d (leaf: %d)' % (len(units), len(leaves)))
print('error tables: %d' % err_rows)
print('mermaid blocks: %d' % len(mer))
print('fenced code blocks: %d' % (len(fences) // 2))
print('wikilinks: %d' % (opens // 2))
print()
print('ERRORS: %d' % len(errors))
for e in errors:
    print('  - ' + e)
print('WARNINGS: %d' % len(warnings))
for w in warnings:
    print('  - ' + w)
