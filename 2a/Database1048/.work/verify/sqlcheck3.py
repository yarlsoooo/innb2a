# -*- coding: utf-8 -*-
"""Round-3: verify claims added while drafting def-sql L7-L10."""
import sqlite3, io

OUT = io.StringIO()
def w(s=""): OUT.write(s + "\n")
def sec(t): w("\n"+"="*72); w("## "+t); w("="*72)
def q(conn,label,sql):
    w("\n>>> ["+label+"]"); w("SQL: "+" ".join(sql.split()))
    try: w("OUT: "+repr(conn.execute(sql).fetchall()))
    except Exception as e: w("ERROR: "+type(e).__name__+": "+str(e))

w("SQLite version: "+sqlite3.sqlite_version)

sec("NULL aggregate / NOT IN / three-valued logic")
c = sqlite3.connect(":memory:")
c.executescript("CREATE TABLE Demo (x INTEGER); INSERT INTO Demo VALUES (1),(NULL),(2);")
q(c,"COUNT(*) COUNT(x) SUM(x) AVG(x)","SELECT COUNT(*) AS rows_all, COUNT(x) AS non_null, SUM(x) AS s, AVG(x) AS a FROM Demo")
q(c,"NOT IN (1) without NULL","SELECT * FROM Demo WHERE x NOT IN (1)")
q(c,"NULL = NULL unaliased","SELECT NULL = NULL, NULL IS NULL")

sec("HAVING/aggregate misuse in WHERE + DISTINCT COUNT variants")
c = sqlite3.connect(":memory:")
c.executescript("CREATE TABLE Grade (sID INTEGER, mCode TEXT, grade INTEGER); INSERT INTO Grade VALUES (1,'A',10),(1,'B',20),(2,'A',30);")
q(c,"aggregate in WHERE","SELECT mCode FROM Grade WHERE AVG(grade) >= 20")
q(c,"DISTINCT COUNT(mCode)","SELECT DISTINCT COUNT(mCode) FROM Grade")
q(c,"COUNT(DISTINCT mCode)","SELECT COUNT(DISTINCT mCode) FROM Grade")
q(c,"ORDER BY alias","SELECT mCode AS m, AVG(grade) AS a FROM Grade GROUP BY mCode ORDER BY a DESC")

sec("integer division + LIKE case sensitivity")
c = sqlite3.connect(":memory:")
q(c,"7/2","SELECT 7/2")
q(c,"7.0/2","SELECT 7.0/2")
q(c,"'John S' LIKE 'j%'","SELECT 'John S' LIKE 'j%'")
q(c,"'John S' = 'john s'","SELECT 'John S' = 'john s'")
q(c,"division by zero","SELECT 7/0")

sec("DEFAULT vs explicit NULL")
c = sqlite3.connect(":memory:")
c.executescript("CREATE TABLE D (id INTEGER PRIMARY KEY, y INTEGER DEFAULT 1); INSERT INTO D (id) VALUES (1); INSERT INTO D (id, y) VALUES (2, NULL);")
q(c,"omitted vs explicit NULL", "SELECT * FROM D")

sec("SELECT Student.sID FROM Student, Grade (qualified ambiguous resolved)")
c = sqlite3.connect(":memory:")
c.executescript("CREATE TABLE Student (sID INTEGER PRIMARY KEY, firstName TEXT); CREATE TABLE Grade (sID INTEGER, mCode TEXT);")
q(c,"qualified ambiguous", "SELECT Student.sID FROM Student, Grade")

sec("L7: FK references non-unique column -> error message")
c = sqlite3.connect(":memory:")
c.execute("PRAGMA foreign_keys = ON")
c.executescript("CREATE TABLE P (id INTEGER, tag TEXT); CREATE TABLE C (pid INTEGER REFERENCES P(id));")
q(c,"insert child referencing non-unique column", "INSERT INTO C VALUES (1)")
q(c,"insert parent", "INSERT INTO P VALUES (1,'a')")

sec("L10: ON DELETE SET NULL on nullable child")
c = sqlite3.connect(":memory:")
c.execute("PRAGMA foreign_keys = ON")
c.executescript("""
CREATE TABLE P (id INTEGER PRIMARY KEY);
CREATE TABLE C (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id) ON DELETE SET NULL);
INSERT INTO P VALUES (1); INSERT INTO C VALUES (1,1);
""")
c.execute("DELETE FROM P WHERE id=1")
q(c,"child after SET NULL","SELECT * FROM C")

sec("L8: multiple row insert count")
c = sqlite3.connect(":memory:")
c.executescript("""CREATE TABLE Student (sID INTEGER PRIMARY KEY, sName VARCHAR(50) NOT NULL, sAddress VARCHAR(255), sYear INTEGER DEFAULT 1);
INSERT INTO Student (sID, sName, sAddress, sYear) VALUES (1,'John S','1 Sun St',1);
INSERT INTO Student (sName, sAddress, sYear) VALUES ('Joe B','2 Bay St',2),('Jane D','3 Elm Rd',3);""")
q(c,"after multi-row insert","SELECT * FROM Student")

open(r".work\verify\sqlcheck3.out.txt","w",encoding="utf-8").write(OUT.getvalue())
print("WROTE .work/verify/sqlcheck3.out.txt")
