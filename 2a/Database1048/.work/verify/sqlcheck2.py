# -*- coding: utf-8 -*-
"""Supplementary checks for appendix entries of def-sql L7-L10."""
import sqlite3, io

OUT = io.StringIO()
def w(s=""):
    OUT.write(s + "\n")
def sec(t):
    w("\n" + "=" * 74); w("## " + t); w("=" * 74)
def rows(conn, label, sql):
    w("\n>>> [" + label + "]"); w("SQL: " + " ".join(sql.split()))
    w("OUT: " + repr(conn.execute(sql).fetchall()))
def err(conn, label, sql):
    w("\n>>> [" + label + "]"); w("SQL: " + " ".join(sql.split()))
    try:
        conn.execute(sql); w("OUT: <no error>")
    except Exception as e:
        w("ERROR: " + type(e).__name__ + ": " + str(e))

w("SQLite version: " + sqlite3.sqlite_version)

sec("L7 appendix: ALTER TABLE")
c = sqlite3.connect(":memory:")
c.executescript("CREATE TABLE Student (sID INTEGER PRIMARY KEY, sName VARCHAR(50) NOT NULL);")
c.execute("ALTER TABLE Student ADD COLUMN sAddress VARCHAR(255)")
c.execute("ALTER TABLE Student RENAME COLUMN sName TO name")
rows(c, "after ADD COLUMN + RENAME COLUMN", "SELECT * FROM Student")
rows(c, "schema", "SELECT sql FROM sqlite_master WHERE name='Student'")
c.execute("ALTER TABLE Student DROP COLUMN sAddress")
rows(c, "after DROP COLUMN", "SELECT * FROM Student")
rows(c, "schema", "SELECT sql FROM sqlite_master WHERE name='Student'")

sec("L7 appendix: CHECK + DEFAULT + UNIQUE combined")
c = sqlite3.connect(":memory:")
c.executescript("""
CREATE TABLE Module2 (
    mCode CHAR(8) PRIMARY KEY,
    mTitle VARCHAR(100) NOT NULL,
    mCredits INTEGER NOT NULL DEFAULT 10 CHECK (mCredits > 0)
);
INSERT INTO Module2 (mCode, mTitle) VALUES ('COMP1048', 'Databases');
""")
rows(c, "default + check", "SELECT * FROM Module2")
err(c, "CHECK rejects 0 credits", "INSERT INTO Module2 VALUES ('X1', 'Bad', 0)")

sec("L8 appendix: BETWEEN / IN / LIKE")
c = sqlite3.connect(":memory:")
c.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, sName VARCHAR(50) NOT NULL, sAddress VARCHAR(255), sYear INTEGER DEFAULT 1);
INSERT INTO Student VALUES (1,'John S','1 Sun St',1),(2,'Joe B','2 Bay St',2),(3,'Jane D','3 Elm Rd',3),(4,'Jack T','4 Bus Rd',1),(5,'Jess Y','5 Oak St',3);
""")
rows(c, "BETWEEN 2 AND 3", "SELECT sName, sYear FROM Student WHERE sYear BETWEEN 2 AND 3")
rows(c, "IN (1,3)", "SELECT sName, sYear FROM Student WHERE sYear IN (1, 3)")
rows(c, "LIKE 'J%'", "SELECT sName FROM Student WHERE sName LIKE 'J%'")
rows(c, "LIKE '_a%'", "SELECT sName FROM Student WHERE sName LIKE '_a%'")
rows(c, "LIKE with NOT", "SELECT sName FROM Student WHERE sName NOT LIKE 'J%'")
rows(c, "negated comparison (<> vs NOT =)", "SELECT sName FROM Student WHERE NOT sYear = 2")

sec("L10 appendix: JOIN ... USING")
c = sqlite3.connect(":memory:")
c.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, firstName VARCHAR(20) NOT NULL, lastName VARCHAR(20) NOT NULL);
CREATE TABLE Module (mCode CHAR(8) PRIMARY KEY, title VARCHAR(30) NOT NULL, credits INTEGER NOT NULL);
CREATE TABLE Grade (sID INTEGER NOT NULL, mCode CHAR(8) NOT NULL, grade INTEGER NOT NULL, PRIMARY KEY (sID, mCode));
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),(3,'Mary','Jones'),(4,'Joe','Bloggs');
INSERT INTO Module VALUES ('COMP1036','Fundamentals',20),('COMP1048','Databases',10),('COMP1038','Programming',20);
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65),(6,'COMP1038',55),(6,'COMP1099',68);
""")
rows(c, "JOIN USING (sID)", "SELECT Student.sID, Grade.grade FROM Student JOIN Grade USING (sID)")
rows(c, "JOIN USING (sID) then USING (mCode)",
     "SELECT Student.sID, Grade.grade, Module.title FROM Student JOIN Grade USING (sID) JOIN Module USING (mCode)")
rows(c, "USING column appears once", "SELECT * FROM Student JOIN Grade USING (sID) LIMIT 2")

sec("L7 appendix: DROP TABLE blocked by FK reference")
c = sqlite3.connect(":memory:")
c.execute("PRAGMA foreign_keys = ON")
c.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY);
CREATE TABLE Enrolment (sID INTEGER REFERENCES Student(sID), mCode TEXT, PRIMARY KEY (sID, mCode));
INSERT INTO Student VALUES (1);
INSERT INTO Enrolment VALUES (1, 'COMP1048');
""")
err(c, "DROP referenced parent table with FK ON", "DROP TABLE Student")
rows(c, "tables", "SELECT name FROM sqlite_master WHERE type='table'")

sec("L9 appendix: correlated subquery")
c = sqlite3.connect(":memory:")
c.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, firstName VARCHAR(20), lastName VARCHAR(20));
CREATE TABLE Grade (sID INTEGER, mCode CHAR(8), grade INTEGER);
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),(3,'Mary','Jones'),(4,'David','Smith');
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65);
""")
rows(c, "correlated: each student's best grade",
     "SELECT s.firstName, (SELECT MAX(grade) FROM Grade g WHERE g.sID = s.sID) AS best FROM Student s")
rows(c, "correlated EXISTS keeps David Smith out", "SELECT firstName FROM Student s WHERE EXISTS (SELECT 1 FROM Grade g WHERE g.sID = s.sID)")

sec("L9 appendix: logical evaluation order demonstration")
c = sqlite3.connect(":memory:")
c.executescript("CREATE TABLE G (mCode TEXT, grade INTEGER); INSERT INTO G VALUES ('A',10),('A',20),('B',30);")
rows(c, "HAVING cannot use SELECT alias in SQLite? (try)", "SELECT mCode AS m, AVG(grade) AS a FROM G GROUP BY mCode HAVING a > 10")
rows(c, "ORDER BY can use SELECT alias (standard)", "SELECT mCode AS m, AVG(grade) AS a FROM G GROUP BY mCode ORDER BY a DESC")

sec("L10 appendix: UPDATE/DELETE with subquery")
c = sqlite3.connect(":memory:")
c.executescript("""
CREATE TABLE Grade (sID INTEGER, mCode TEXT, grade INTEGER);
INSERT INTO Grade VALUES (1,'A',10),(2,'A',20),(3,'B',30);
""")
c.execute("UPDATE Grade SET grade = grade + 5 WHERE sID IN (SELECT sID FROM Grade WHERE grade >= 20)")
rows(c, "UPDATE with subquery", "SELECT * FROM Grade")
c.execute("DELETE FROM Grade WHERE grade > 100")
rows(c, "DELETE with condition", "SELECT * FROM Grade")

open(r".work\verify\sqlcheck2.out.txt", "w", encoding="utf-8").write(OUT.getvalue())
print("WROTE .work/verify/sqlcheck2.out.txt")
