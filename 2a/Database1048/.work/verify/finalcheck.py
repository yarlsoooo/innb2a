import sqlite3, io, glob, re
out=io.StringIO()
def w(s): out.write(s+"\n")
def run(label, script):
    c=sqlite3.connect(":memory:"); c.execute("PRAGMA foreign_keys = ON")
    try:
        c.executescript(script)
        w(label+" -> OK, tables: "+repr(c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()))
        for t in [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]:
            w("   "+t+" = "+repr(c.execute("SELECT * FROM "+t).fetchall()))
    except Exception as e:
        w(label+" -> ERROR: "+str(e))
run("L7 referential-actions snippet", """
CREATE TABLE P (id INTEGER PRIMARY KEY);
CREATE TABLE C_RESTRICT (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id) ON DELETE RESTRICT);
CREATE TABLE C_CASCADE  (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id) ON DELETE CASCADE);
CREATE TABLE C_SETNULL  (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id) ON DELETE SET NULL);
INSERT INTO P VALUES (1), (2), (3);
INSERT INTO C_RESTRICT VALUES (1, 1);
INSERT INTO C_CASCADE  VALUES (1, 2);
INSERT INTO C_SETNULL  VALUES (1, 3);
""")
c=sqlite3.connect(":memory:"); c.execute("PRAGMA foreign_keys = ON")
c.executescript("""
CREATE TABLE P (id INTEGER PRIMARY KEY);
INSERT INTO P VALUES (4), (7);
CREATE TABLE C (id INTEGER PRIMARY KEY, pid INTEGER DEFAULT 7 REFERENCES P(id) ON DELETE SET DEFAULT);
INSERT INTO C VALUES (1, 4);
DELETE FROM P WHERE id = 4;
""")
w("L7 SET DEFAULT snippet -> C = "+repr(c.execute("SELECT * FROM C").fetchall()))
out.write("\n=== markdown lint ===\n")
for f in sorted(glob.glob(r".work\draft\def-sql\*.md")):
    t=open(f,encoding="utf-8").read()
    fences=t.count("```")
    lines=t.split("\n")
    # table pipe check: lines starting with | should have consistent counts per block
    probs=[]
    block=[]
    for i,ln in enumerate(lines,1):
        if ln.strip().startswith("|"):
            block.append((i,ln.count("|")))
        else:
            if len(block)>1:
                counts={b[1] for b in block}
                if len(counts)>1: probs.append((block[0][0],"pipe counts vary "+str(sorted(counts))))
            block=[]
    # heading order: ensure ## appendices after ### content, and 4 files
    heads=[(i,ln) for i,ln in enumerate(lines,1) if re.match(r'^#{1,4} ',ln)]
    toplevels=[h for h in heads if h[1].startswith("## ")]
    subs=[h for h in heads if h[1].startswith("### ")]
    w(f.split("\\")[-1]+": fences="+str(fences)+(" OK" if fences%2==0 else " ODD!")+" headings: ##="+str(len(toplevels))+" ###="+str(len(subs))+" tableProblems="+repr(probs[:3]))
open(r".work\verify\finalcheck.out.txt","w",encoding="utf-8").write(out.getvalue())
print("done")
