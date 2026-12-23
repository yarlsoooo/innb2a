import io
import re
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
p = r"E:\obsidian\innb2a\SQL\moc.md"
t = open(p, encoding="utf-8").read()
print("size bytes:", len(t.encode("utf-8")), "| lines:", t.count("\n") + 1)
print("H1:", re.findall(r"^# (.+)$", t, re.M))
print("question headings:", len(re.findall(r"^#{2,3} Q\d+ ", t, re.M)))
print("Question marks:", t.count("**Question.**"))
print("Answer blocks (should be 0):", t.count("**Answer.**"))
print("links:", re.findall(r"\[\[([^\[\]]+?)\]\]", t))
print("has table:", "| 表 | 主键 |" in t)
print("ends:", repr(t.strip().splitlines()[-1][:60]))
