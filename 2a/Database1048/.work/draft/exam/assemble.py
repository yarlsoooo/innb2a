"""Assemble exam.md from shards + the preserved 2024-25 Q2(1) sample section."""
import os
import re

BASE = r'C:\Users\SLR\Desktop\slr\innb\2a\Database1048'
EXAM_SRC = r'E:\obsidian\innb2a\SQL\Definition\exam.md'
DRAFT = os.path.join(BASE, '.work', 'draft', 'exam')
OUT_DIR = os.path.join(BASE, '.work', 'draft', 'final')
OUT = os.path.join(OUT_DIR, 'exam.md')


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def trim_block(lines):
    while lines and (not lines[-1].strip() or lines[-1].strip() == '---'):
        lines.pop()
    while lines and not lines[0].strip():
        lines.pop(0)
    return '\n'.join(lines)


text = read(EXAM_SRC)
lines = text.splitlines()
i_build = next(i for i, l in enumerate(lines) if l.startswith('## 建库脚本'))
i_secb = next(i for i, l in enumerate(lines) if l.startswith('# 2024-25 · Section B'))
i_final = next(i for i, l in enumerate(lines) if l.startswith('## 体例定稿'))

build_block = trim_block(lines[i_build:i_secb])
q21_block = trim_block(lines[i_secb:i_final])

# relabel the 2024-25 build script heading
build_block = build_block.replace(
    '## 建库脚本（可复现，已实测）',
    '## 建库脚本（2024-25 卷：Seller / Product / Sale）', 1)

head = read(os.path.join(DRAFT, 'HEAD.md')).strip() + '\n'
p2425 = read(os.path.join(DRAFT, 'P2425.md')).replace('<<<EXISTING_BUILD_2425>>>', build_block)
p2425 = p2425.replace('<<<EXISTING_Q2_1>>>', q21_block)
p2324 = read(os.path.join(DRAFT, 'P2324.md'))
p2022 = read(os.path.join(DRAFT, 'P2022.md'))
web = read(os.path.join(DRAFT, 'WEB.md'))

doc = head + '\n---\n\n' + p2425.strip() + '\n\n' + p2324.strip() + '\n\n' + p2022.strip() + '\n' + web.strip() + '\n'

# sanity: no placeholders left
assert '<<<' not in doc, 'placeholder left in document'

# collapse 3+ blank lines to 2
doc = re.sub(r'\n{3,}', '\n\n', doc)
# make sure the file ends with exactly one newline
doc = doc.rstrip('\n') + '\n'

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write(doc)

print('wrote %s' % OUT)
print('lines: %d, bytes: %d' % (len(doc.splitlines()), len(doc.encode('utf-8'))))
print('Q2(1) sample preserved: %s' % ('### Q2(1)(a) ［1 mark］' in doc))
