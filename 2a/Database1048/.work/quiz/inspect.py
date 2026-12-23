import io
import sqlite3
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
db = r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\lab\quiz\quiz.db"
con = sqlite3.connect(db)
cur = con.cursor()

print("=== sqlite_master ===")
rows = cur.execute(
    "SELECT type, name, tbl_name, sql FROM sqlite_master ORDER BY type, name"
).fetchall()
for t, n, tb, sql in rows:
    print(f"\n-- {t}: {n} (tbl={tb})")
    if sql:
        print(sql)

print("\n=== per-table: columns / FK / row counts / sample ===")
tables = [n for t, n, tb, s in rows if t == "table" and not n.startswith("sqlite_")]
for t in tables:
    print(f"\n########## {t} ##########")
    info = cur.execute(f'PRAGMA table_info("{t}")').fetchall()
    print("columns:", [(c[1], c[2], "PK" if c[5] else "", "NOTNULL" if c[3] else "") for c in info])
    fks = cur.execute(f'PRAGMA foreign_key_list("{t}")').fetchall()
    print("FKs:", [(k[2], k[3], k[4], "on_update=" + str(k[5]), "on_delete=" + str(k[6])) for k in fks])
    idx = cur.execute(f'PRAGMA index_list("{t}")').fetchall()
    for i in idx:
        cols = cur.execute(f'PRAGMA index_info("{i[1]}")').fetchall()
        print("index:", i[1], "unique=" + str(i[2]), [c[2] for c in cols])
    n = cur.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
    print("rows:", n)
    if n:
        cols = [c[1] for c in info]
        shown = cur.execute(f'SELECT * FROM "{t}" LIMIT 3').fetchall()
        for r in shown:
            print("  ", dict(zip(cols, r)))
