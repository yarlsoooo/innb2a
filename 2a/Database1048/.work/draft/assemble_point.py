import os, re, sys

BASE = r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work\draft\point"
OUT_LOCAL = r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\.work\draft\final\point.md"
OUT_E = r"E:\obsidian\innb2a\SQL\Definition\point.md"

order = ["HEAD.md", "L2.md", "L3.md", "L4.md", "L5.md", "L6.md", "L7.md", "L8.md", "L9.md", "L10.md", "APPENDIX.md"]
parts = []
for name in order:
    p = os.path.join(BASE, name)
    with open(p, encoding="utf-8") as f:
        text = f.read().strip()
    if name == "HEAD.md":
        text = re.sub(r"\n---\s*$", "", text).strip()
    parts.append(text)

doc = "\n\n---\n\n".join(parts) + "\n"

os.makedirs(os.path.dirname(OUT_LOCAL), exist_ok=True)
with open(OUT_LOCAL, "w", encoding="utf-8", newline="\n") as f:
    f.write(doc)

data = doc.encode("utf-8")
print("chars:", len(doc), "bytes:", len(data), "KB:", round(len(data)/1024, 1))

# structural checks
checks = {
    "H1 titles": len(re.findall(r"^# ", doc, re.M)),
    "H2 sections": len(re.findall(r"^## ", doc, re.M)),
    "lectures": len(re.findall(r"^# L\d", doc, re.M)),
    "知识点": len(re.findall(r"^## 知识点", doc, re.M)),
    "套路": len(re.findall(r"^## 套路", doc, re.M)),
    "格式": len(re.findall(r"^## 格式", doc, re.M)),
    "自测": len(re.findall(r"^### 自测", doc, re.M)),
    "解答": len(re.findall(r"^> \*\*解答\*\*", doc, re.M)),
    "callout(!)": len(re.findall(r"> \[!", doc)),
    "JOID typo": len(re.findall(r"JOID", doc)),
    "code fences": len(re.findall(r"^```", doc, re.M)),
}
for k, v in checks.items():
    print(f"{k}: {v}")

# per-lecture section presence
for L in range(2, 11):
    m = re.search(rf"^# L{L}\b.*?(?=^# |\Z)", doc, re.M | re.S)
    body = m.group(0) if m else ""
    print(f"L{L}: 知识点={'## 知识点' in body} 套路={'## 套路' in body} 格式={'## 格式' in body} 自测={'### 自测' in body} bytes={len(body.encode('utf-8'))}")

# appendix A table row count
ma = re.search(r"^## 附录 A.*?(?=^## 附录 B)", doc, re.M | re.S)
if ma:
    rows = [r for r in ma.group(0).splitlines() if r.startswith("| ") and not r.startswith("| # ") and not r.startswith("| ---")]
    print("附录A 表格行数:", len(rows))
