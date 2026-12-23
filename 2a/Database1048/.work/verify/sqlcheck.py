# -*- coding: utf-8 -*-
"""Verify every SQL example cited in .work/draft/def-sql/L7-L10.md against SQLite."""
import sqlite3, io, sys

OUT = io.StringIO()

def w(s=""):
    OUT.write(s + "\n")

def sec(title):
    w("\n" + "=" * 78)
    w("## " + title)
    w("=" * 78)

def rows(conn, label, sql, params=()):
    w("\n>>> [" + label + "]")
    w("SQL: " + " ".join(sql.split()))
    cur = conn.execute(sql, params)
    data = cur.fetchall()
    w("OUT (" + str(len(data)) + " rows): " + repr(data))
    return data

def err(conn, label, sql, params=()):
    w("\n>>> [" + label + "]")
    w("SQL: " + " ".join(sql.split()))
    try:
        conn.execute(sql, params)
        w("OUT: <no error>")
    except Exception as e:
        w("ERROR: " + type(e).__name__ + ": " + str(e))

def newdb():
    c = sqlite3.connect(":memory:")
    c.execute("PRAGMA foreign_keys = ON")
    return c

w("SQLite version: " + sqlite3.sqlite_version)

# ============================================================ L7
sec("L7-A1 CREATE TABLE Student (inline PK) + schema readback")
c = newdb()
c.executescript("""
CREATE TABLE Student (
    sID INTEGER PRIMARY KEY,
    sName VARCHAR(50) NOT NULL,
    sAddress VARCHAR(255),
    sYear INTEGER DEFAULT 1
);
""")
rows(c, "sqlite_master.sql", "SELECT sql FROM sqlite_master WHERE name='Student'")
rows(c, "PRAGMA table_info(Student)", "PRAGMA table_info(Student)")
c.execute("INSERT INTO Student (sID, sName) VALUES (1, 'John S')")
rows(c, "DEFAULT applied", "SELECT * FROM Student")

sec("L7-A2 named table constraint pk_student")
c2 = newdb()
c2.executescript("""
CREATE TABLE Student2 (
    sID INTEGER,
    sName VARCHAR(50) NOT NULL,
    sAddress VARCHAR(255),
    sYear INTEGER DEFAULT 1,
    CONSTRAINT pk_student PRIMARY KEY (sID)
);
""")
rows(c2, "sqlite_master.sql Student2", "SELECT sql FROM sqlite_master WHERE name='Student2'")

sec("L7-A3 Module DEFAULT 10")
c3 = newdb()
c3.executescript("""
CREATE TABLE Module (
    mCode CHAR(8) PRIMARY KEY,
    mTitle VARCHAR(100) NOT NULL,
    mCredits INTEGER NOT NULL DEFAULT 10
);
""")
c3.execute("INSERT INTO Module (mCode, mTitle) VALUES ('COMP1048', 'Databases')")
rows(c3, "mCredits defaults to 10", "SELECT * FROM Module")

sec("L7-A4 UNIQUE / NOT NULL / CHECK violations + CHECK demo (check is supplementary)")
c4 = newdb()
c4.executescript("""
CREATE TABLE U (
    id INTEGER PRIMARY KEY,
    email TEXT UNIQUE,
    name TEXT NOT NULL,
    year INTEGER CHECK (year BETWEEN 1 AND 4)
);
""")
c4.execute("INSERT INTO U VALUES (1, 'a@x.com', 'Ann', 2)")
err(c4, "duplicate UNIQUE", "INSERT INTO U VALUES (2, 'a@x.com', 'Bob', 1)")
err(c4, "NULL into NOT NULL", "INSERT INTO U VALUES (3, 'b@x.com', NULL, 1)")
err(c4, "CHECK violation (year=9)", "INSERT INTO U VALUES (4, 'c@x.com', 'Cid', 9)")
rows(c4, "valid rows", "SELECT * FROM U")
try:
    c4.execute("INSERT INTO U VALUES (5, NULL, 'Dee', 1)")
    w("UNIQUE column also accepts NULL -> insert succeeded: " + repr(c4.execute("SELECT * FROM U WHERE id=5").fetchall()))
except Exception as e:
    w("UNIQUE column rejected NULL: " + str(e))
rows(c4, "after NULL email insert", "SELECT * FROM U")

sec("L7-A5 PK NULL: SQLite quirk (TEXT PK allows NULL)")
c5 = newdb()
c5.executescript("CREATE TABLE T2 (k TEXT PRIMARY KEY, v INTEGER);")
try:
    c5.execute("INSERT INTO T2 VALUES (NULL, 1)")
    w("TEXT PRIMARY KEY accepted NULL -> quirk confirmed")
except Exception as e:
    w("TEXT PRIMARY KEY rejected NULL: " + str(e))
rows(c5, "T2 contents", "SELECT k, v, k IS NULL AS k_is_null FROM T2")
c5b = newdb()
c5b.executescript("CREATE TABLE T3 (k INTEGER PRIMARY KEY, v INTEGER);")
c5b.execute("INSERT INTO T3 VALUES (NULL, 1)")
rows(c5b, "INTEGER PRIMARY KEY + NULL -> auto value", "SELECT * FROM T3")

sec("L7-A6 Enrolment composite PK + FK + ON UPDATE/DELETE CASCADE")
c6 = newdb()
c6.executescript("""
CREATE TABLE Student (
    sID INTEGER PRIMARY KEY,
    sName VARCHAR(50) NOT NULL,
    sAddress VARCHAR(255),
    sYear INTEGER DEFAULT 1
);
CREATE TABLE Module (
    mCode CHAR(8) PRIMARY KEY,
    mTitle VARCHAR(100) NOT NULL,
    mCredits INTEGER NOT NULL DEFAULT 10
);
CREATE TABLE Enrolment (
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    PRIMARY KEY (sID, mCode),
    CONSTRAINT en_fk1
        FOREIGN KEY (sID) REFERENCES Student(sID)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT en_fk2
        FOREIGN KEY (mCode) REFERENCES Module(mCode)
        ON UPDATE CASCADE
        ON DELETE CASCADE
);
""")
c6.executescript("""
INSERT INTO Student VALUES (1, 'John S', '1 Sun St', 1);
INSERT INTO Module VALUES ('COMP1048', 'Databases', 10);
INSERT INTO Enrolment VALUES (1, 'COMP1048');
""")
rows(c6, "enrolment", "SELECT * FROM Enrolment")
err(c6, "FK violation insert", "INSERT INTO Enrolment VALUES (99, 'COMP1048')")
c6.execute("UPDATE Student SET sID = 10 WHERE sID = 1")
rows(c6, "after ON UPDATE CASCADE", "SELECT * FROM Enrolment")
c6.execute("DELETE FROM Student WHERE sID = 10")
rows(c6, "after ON DELETE CASCADE, enrolments left", "SELECT * FROM Enrolment")

sec("L7-A7 FK ON vs OFF (the SQLite gotcha)")
c7 = sqlite3.connect(":memory:")  # default OFF
c7.executescript("""
CREATE TABLE P (id INTEGER PRIMARY KEY);
CREATE TABLE C (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id));
""")
c7.execute("INSERT INTO C VALUES (1, 99)")
c7.commit()
w("default (PRAGMA off): insert child with missing parent -> accepted: " + repr(c7.execute("SELECT * FROM C").fetchall()))
c7.execute("PRAGMA foreign_keys = ON")
err(c7, "same insert with PRAGMA ON", "INSERT INTO C VALUES (2, 98)")

sec("L7-A8 DROP TABLE / IF EXISTS")
c8 = newdb()
c8.executescript("CREATE TABLE Tmp (x INTEGER);")
c8.execute("DROP TABLE Tmp")
rows(c8, "tables after DROP", "SELECT name FROM sqlite_master WHERE type='table'")
err(c8, "DROP missing table -> error", "DROP TABLE Tmp")
c8.execute("DROP TABLE IF EXISTS Tmp")
w("DROP TABLE IF EXISTS missing table -> no error")

sec("L7-A9 referential actions RESTRICT / SET NULL / SET DEFAULT")
c9 = newdb()
c9.executescript("""
CREATE TABLE P (id INTEGER PRIMARY KEY, tag TEXT);
CREATE TABLE C_RESTRICT (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id) ON DELETE RESTRICT);
CREATE TABLE C_CASCADE (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id) ON DELETE CASCADE);
CREATE TABLE C_SETNULL (id INTEGER PRIMARY KEY, pid INTEGER REFERENCES P(id) ON DELETE SET NULL);
CREATE TABLE C_SETDEFAULT (id INTEGER PRIMARY KEY, pid INTEGER DEFAULT 7 REFERENCES P(id) ON DELETE SET DEFAULT);
INSERT INTO P VALUES (1, 'p1'), (2, 'p2'), (3, 'p3'), (4, 'p4'), (7, 'p7');
INSERT INTO C_RESTRICT VALUES (1, 1);
INSERT INTO C_CASCADE VALUES (1, 2);
INSERT INTO C_SETNULL VALUES (1, 3);
INSERT INTO C_SETDEFAULT VALUES (1, 4);
""")
err(c9, "RESTRICT blocks DELETE", "DELETE FROM P WHERE id = 1")
c9.execute("DELETE FROM P WHERE id = 2")  # CASCADE
c9.execute("DELETE FROM P WHERE id = 3")  # SET NULL
c9.execute("DELETE FROM P WHERE id = 4")  # SET DEFAULT
rows(c9, "C_CASCADE after DELETE", "SELECT * FROM C_CASCADE")
rows(c9, "C_SETNULL after DELETE", "SELECT * FROM C_SETNULL")
rows(c9, "C_SETDEFAULT after DELETE", "SELECT * FROM C_SETDEFAULT")
rows(c9, "P remaining", "SELECT * FROM P")

sec("L7-A10 AUTO_INCREMENT is NOT SQLite syntax")
c10 = newdb()
err(c10, "AUTO_INCREMENT keyword is parsed as part of the type name (no error!)",
    "CREATE TABLE AI (id INTEGER AUTO_INCREMENT PRIMARY KEY, name TEXT)")
rows(c10, "sqlite_master.sql AI", "SELECT sql FROM sqlite_master WHERE name='AI'")
c10.execute("INSERT INTO AI (name) VALUES ('a')")
rows(c10, "AUTO_INCREMENT does NOT auto-number (NULL inserted)", "SELECT id, name FROM AI")
c10.executescript("CREATE TABLE AI2 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT);")
c10.execute("INSERT INTO AI2 (name) VALUES ('a'), ('b')")
rows(c10, "AUTOINCREMENT works", "SELECT * FROM AI2")

sec("L7-A11 dynamic typing / type affinity")
c11 = newdb()
c11.executescript("CREATE TABLE DT (x INTEGER);")
c11.execute("INSERT INTO DT VALUES ('abc')")
rows(c11, "string stored in INTEGER column (SQLite dynamic typing)",
     "SELECT x, typeof(x) FROM DT")
c11.execute("INSERT INTO DT VALUES ('42')")
rows(c11, "numeric-looking text coerced by affinity", "SELECT x, typeof(x) FROM DT")

sec("L7-A12 comments")
c12 = newdb()
c12.executescript("""
-- single line comment
CREATE TABLE Cmt ( /* inline multi-line
   comment */ x INTEGER
);
""")
rows(c12, "table created despite comments", "SELECT name FROM sqlite_master WHERE type='table'")

# ============================================================ L8
sec("L8 setup: Student with 5 rows")
c8db = sqlite3.connect(":memory:")
c8db.executescript("""
CREATE TABLE Student (
    sID INTEGER PRIMARY KEY,
    sName VARCHAR(50) NOT NULL,
    sAddress VARCHAR(255),
    sYear INTEGER DEFAULT 1
);
INSERT INTO Student (sID, sName, sAddress, sYear) VALUES (1, 'John S', '1 Sun St', 1);
INSERT INTO Student (sName, sAddress, sYear) VALUES
    ('Joe B', '2 Bay St', 2),
    ('Jane D', '3 Elm Rd', 3);
INSERT INTO Student (sName, sAddress) VALUES ('Jack T', '4 Bus Rd');
INSERT INTO Student VALUES (NULL, 'Jess Y', '5 Oak St', 3);
""")
rows(c8db, "Table 4 data", "SELECT * FROM Student")

sec("L8-B1 INSERT all columns required when column list omitted")
err(c8db, "INSERT without column list but 3 values", "INSERT INTO Student VALUES ('Jess Y', '5 Oak St', 3)")

sec("L8-B2 SELECT forms")
rows(c8db, "SELECT *", "SELECT * FROM Student")
rows(c8db, "specific columns", "SELECT sName, sAddress FROM Student")
rows(c8db, "WHERE sYear = 2", "SELECT sName FROM Student WHERE sYear = 2")
rows(c8db, "AND (0 rows)", "SELECT sID FROM Student WHERE sYear = 2 AND sName = 'John S'")
rows(c8db, "OR", "SELECT sID FROM Student WHERE sYear = 2 OR sName = 'John S'")
rows(c8db, "DISTINCT", "SELECT DISTINCT sYear FROM Student")
rows(c8db, "ORDER BY sYear", "SELECT * FROM Student ORDER BY sYear")
rows(c8db, "ORDER BY sYear DESC, sAddress ASC", "SELECT * FROM Student ORDER BY sYear DESC, sAddress ASC")
rows(c8db, "ORDER BY ... DESC", "SELECT sName, sYear FROM Student ORDER BY sYear DESC")
rows(c8db, "comparison <>", "SELECT sName FROM Student WHERE sName <> 'John S'")

# ============================================================ L9
sec("L9 setup: Student / Module / Grade from L9 p3-p4")
c9db = sqlite3.connect(":memory:")
c9db.executescript("""
CREATE TABLE Student(
    sID INTEGER PRIMARY KEY,
    firstName VARCHAR(20) NOT NULL,
    lastName VARCHAR(20) NOT NULL
);
CREATE TABLE Module(
    mCode CHAR(8) PRIMARY KEY,
    title VARCHAR(30) NOT NULL,
    credits INTEGER NOT NULL
);
CREATE TABLE Grade(
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    grade INTEGER NOT NULL,
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID) REFERENCES Student(sID),
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
);
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),(3,'Mary','Jones'),(4,'David','Smith');
INSERT INTO Module VALUES ('COMP1036','Fundamentals',20),('COMP1048','Databases',10),('COMP1038','Programming',20);
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65);
""")
rows(c9db, "Student", "SELECT * FROM Student")
rows(c9db, "Module", "SELECT * FROM Module")
rows(c9db, "Grade", "SELECT * FROM Grade")

sec("L9-C1 aliases")
rows(c9db, "column aliases", "SELECT sID AS 'ID', firstName AS 'First', lastName AS 'Last' FROM Student")
rows(c9db, "table alias + WHERE", "SELECT s.sID AS 'ID', s.lastName AS 'Last' FROM Student AS s WHERE s.sID < 3")
rows(c9db, "alias in WHERE: standard SQL forbids it, SQLite accepts it (dialect)",
     "SELECT sID AS 'ID' FROM Student WHERE ID < 3")
err(c9db, "alias not visible in WHERE for a computed column (standard-behaviour probe)",
    "SELECT sID * 2 AS dbl FROM Student WHERE dbl > 3")
rows(c9db, "alias with space needs quoting", "SELECT grade AS 'Original', grade - 5 AS 'G - 5' FROM Grade LIMIT 3")

sec("L9-C2 subqueries")
rows(c9db, "IN subquery (grade >= 70)", "SELECT firstName, lastName FROM Student WHERE sID IN (SELECT sID FROM Grade WHERE grade >= 70)")
rows(c9db, "scalar subquery (=)", "SELECT grade FROM Grade WHERE mCode = (SELECT mCode FROM Module WHERE title = 'Databases')")
rows(c9db, "IN subquery on Module", "SELECT title AS 'Module Title' FROM Module WHERE mCode IN (SELECT mCode FROM Grade WHERE grade >= 70)")
rows(c9db, "NOT IN list", "SELECT firstName AS 'First', lastName AS 'Last' FROM Student WHERE sID NOT IN (1, 2)")
rows(c9db, "EXISTS", "SELECT firstName AS 'First', lastName AS 'Last' FROM Student s WHERE EXISTS (SELECT sID FROM Grade WHERE sID = s.sID)")
rows(c9db, "NOT EXISTS", "SELECT title AS 'Module Title' FROM Module m WHERE NOT EXISTS (SELECT mCode FROM Grade WHERE grade >= 70 AND mCode = m.mCode)")
rows(c9db, "nested subquery", """SELECT firstName AS 'First', lastName AS 'Last' FROM Student WHERE sID IN (
    SELECT sID FROM Grade WHERE mCode IN (
        SELECT mCode FROM Module WHERE title IN ('Fundamentals','Programming')))""")

sec("L9-C3 NULL semantics")
c9n = sqlite3.connect(":memory:")
c9n.executescript("CREATE TABLE Demo (x INTEGER); INSERT INTO Demo VALUES (1),(NULL),(2);")
rows(c9n, "demo data", "SELECT x FROM Demo")
rows(c9n, "= NULL returns nothing", "SELECT * FROM Demo WHERE x = NULL")
rows(c9n, "IS NULL", "SELECT * FROM Demo WHERE x IS NULL")
rows(c9n, "IS NOT NULL", "SELECT * FROM Demo WHERE x IS NOT NULL")
rows(c9n, "NOT IN containing NULL -> empty set", "SELECT * FROM Demo WHERE x NOT IN (1, NULL)")
rows(c9n, "NULL = NULL evaluates to NULL", "SELECT NULL = NULL AS cmp, NULL IS NULL AS is_null")
rows(c9n, "IFNULL", "SELECT IFNULL(x, 'Default Value') FROM Demo")
rows(c9n, "grades shown as No Grade", "SELECT IFNULL(NULL, 'No Grade') AS g")

sec("L9-C4 arithmetic / POWER / LIMIT")
rows(c9db, "POWER(2,3)", "SELECT POWER(2, 3)")
rows(c9db, "grade +/- 5 (LIMIT 5)", "SELECT grade AS 'Original', grade - 5 AS 'G - 5', grade + 5 AS 'G + 5' FROM Grade LIMIT 5")

sec("L9-C5 aggregate functions")
rows(c9db, "SUM/AVG/ROUND/MIN/MAX", "SELECT SUM(grade) AS 'Sum', AVG(grade) AS 'Average', ROUND(AVG(grade),2) AS 'Rounded Avg', MIN(grade) AS 'Low', MAX(grade) AS 'High' FROM Grade")
rows(c9db, "COUNT(*) students", "SELECT COUNT(*) AS 'Number of Students' FROM Student")
rows(c9db, "COUNT(DISTINCT) with <40", "SELECT COUNT(DISTINCT mCode) AS 'Unique Modules with Grades' FROM Grade WHERE grade < 40")
rows(c9db, "MAX-MIN / AVG-MIN", "SELECT MAX(Grade) - MIN(Grade) AS 'Range of Marks', AVG(Grade) - MIN(Grade) AS 'Average - Lowest' FROM Grade")
rows(c9db, "SUM + ROUND(AVG,0)", "SELECT SUM(Grade) AS 'Total Grades', ROUND(AVG(Grade), 0) AS 'Average Grade' FROM Grade")
rows(c9db, "COUNT(col) vs COUNT(*) vs COUNT(DISTINCT)", "SELECT COUNT(*) AS star, COUNT(mCode) AS col, COUNT(DISTINCT mCode) AS dist FROM Grade")

sec("L9-C6 string functions")
rows(c9db, "concat/UPPER/LENGTH", "SELECT firstName || ' ' || UPPER(lastName) AS 'Student Name', LENGTH(firstName) + LENGTH(lastName) + 1 AS 'Length' FROM Student")
rows(c9db, "basic string funcs", "SELECT 'Hello' || ' ' || 'World' AS cat, LENGTH('Hello') AS len, LOWER('Hello') AS lo, UPPER('Hello') AS up")

sec("L9-C7 GROUP BY / HAVING")
rows(c9db, "AVG per module", "SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade' FROM Grade GROUP BY mCode")
rows(c9db, "HAVING AVG >= 60", "SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade' FROM Grade GROUP BY mCode HAVING AVG(grade) >= 60")
rows(c9db, "WHERE before grouping (avg of >=40 grades per module)",
     "SELECT mCode, AVG(grade) FROM Grade WHERE grade >= 40 GROUP BY mCode")
rows(c9db, "non-aggregated SELECT column not in GROUP BY (SQLite allows but meaningless)",
     "SELECT sID, mCode, AVG(grade) FROM Grade GROUP BY mCode")

sec("L9-C8 UNION")
rows(c9db, "UNION max/min", "SELECT MAX(grade) AS Grade FROM Grade UNION SELECT MIN(grade) AS Grade FROM Grade")
rows(c9db, "module + overall report", """SELECT mCode AS 'Module Code', ROUND(AVG(grade),2) AS 'Average Grade'
FROM Grade GROUP BY mCode
UNION
SELECT 'Overall' AS 'Module Code', ROUND(AVG(grade),2) AS 'Average Grade' FROM Grade""")

# ============================================================ L10
sec("L10 setup: Student / Module / Grade from L10 p3-p4")
c10db = sqlite3.connect(":memory:")
c10db.executescript("""
CREATE TABLE Student(
    sID INTEGER PRIMARY KEY,
    firstName VARCHAR(20) NOT NULL,
    lastName VARCHAR(20) NOT NULL
);
CREATE TABLE Module(
    mCode CHAR(8) PRIMARY KEY,
    title VARCHAR(30) NOT NULL,
    credits INTEGER NOT NULL
);
CREATE TABLE Grade(
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    grade INTEGER NOT NULL,
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID) REFERENCES Student(sID),
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
);
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),(3,'Mary','Jones'),(4,'Joe','Bloggs');
INSERT INTO Module VALUES ('COMP1036','Fundamentals',20),('COMP1048','Databases',10),('COMP1038','Programming',20);
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65),(6,'COMP1038',55),(6,'COMP1099',68);
""")
rows(c10db, "Student", "SELECT * FROM Student")
rows(c10db, "Grade", "SELECT * FROM Grade")

sec("L10-D1 CROSS JOIN")
rows(c10db, "CROSS JOIN limit 5", "SELECT * FROM Student CROSS JOIN Module LIMIT 5")
rows(c10db, "comma join limit 5", "SELECT * FROM Student, Module LIMIT 5")
rows(c10db, "count of cross product", "SELECT COUNT(*) FROM Student CROSS JOIN Module")

sec("L10-D2 ambiguous column + multi-table SELECT")
err(c10db, "ambiguous sID", "SELECT sID FROM Student, Grade")
rows(c10db, "qualified multi-table select with WHERE",
     "SELECT Student.sID, Module.mCode, grade FROM Student, Grade, Module WHERE Student.sID = Grade.sID AND Module.mCode = Grade.mCode")

sec("L10-D3 INNER JOIN")
rows(c10db, "INNER JOIN", "SELECT Student.lastName, Grade.grade FROM Student INNER JOIN Grade ON Student.sID = Grade.sID")
rows(c10db, "INNER JOIN 3 tables", """SELECT Student.lastName, Grade.grade, Module.title
FROM Student INNER JOIN Grade ON Student.sID = Grade.sID
INNER JOIN Module ON Grade.mCode = Module.mCode""")

sec("L10-D4 LEFT / RIGHT JOIN")
rows(c10db, "LEFT JOIN", """SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
FROM Student LEFT JOIN Grade ON Student.sID = Grade.sID""")
rows(c10db, "LEFT JOIN 3 tables", """SELECT Student.sID, Student.lastName AS "Last", Module.mCode AS "Module", Grade.grade AS "Grade"
FROM Student LEFT JOIN Grade ON Student.sID = Grade.sID
LEFT JOIN Module ON Grade.mCode = Module.mCode""")
rows(c10db, "RIGHT JOIN (SQLite >= 3.39)", """SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
FROM Student RIGHT JOIN Grade ON Student.sID = Grade.sID""")
rows(c10db, "RIGHT converted to LEFT by swapping", """SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
FROM Grade LEFT JOIN Student ON Student.sID = Grade.sID""")

sec("L10-D5 NATURAL JOIN")
rows(c10db, "NATURAL JOIN Student/Grade", """SELECT Student.sID, Student.lastName AS "Last", Grade.grade AS "Grade"
FROM Student NATURAL JOIN Grade""")
rows(c10db, "NATURAL JOIN 3 tables", """SELECT Student.sID, Student.lastName AS "Last", Module.mCode AS "Module", Grade.grade AS "Grade"
FROM Student NATURAL JOIN Grade NATURAL JOIN Module""")

sec("L10-D6 FULL OUTER JOIN")
rows(c10db, "FULL OUTER JOIN", """SELECT Student.sID, Student.lastName AS "Last", Module.mCode AS "Module", Grade.grade AS "Grade"
FROM Student FULL OUTER JOIN Grade ON Student.sID = Grade.sID
FULL OUTER JOIN Module ON Grade.mCode = Module.mCode""")

sec("L10-D7 UPDATE / DELETE")
cud = sqlite3.connect(":memory:")
cud.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, firstName VARCHAR(20) NOT NULL, lastName VARCHAR(20) NOT NULL);
CREATE TABLE Grade (sID INTEGER NOT NULL, mCode CHAR(8) NOT NULL, grade INTEGER NOT NULL, PRIMARY KEY (sID, mCode));
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),(3,'Mary','Jones'),(4,'Joe','Bloggs');
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65),(6,'COMP1038',55),(6,'COMP1099',68);
""")
cud.execute("UPDATE Student SET firstName = 'Johnathan', lastName = 'Creek' WHERE sID = 1")
rows(cud, "after UPDATE one row", "SELECT * FROM Student")
cud.execute("UPDATE Grade SET grade = grade + 10")
rows(cud, "after UPDATE all rows (+10), LIMIT 5", "SELECT * FROM Grade LIMIT 5")
cud.execute("UPDATE Grade SET grade = sID + grade")
rows(cud, "after UPDATE grade = sID + grade, LIMIT 5", "SELECT * FROM Grade LIMIT 5")
cud.execute("DELETE FROM Grade WHERE sID = 3")
rows(cud, "after DELETE sID=3", "SELECT * FROM Grade")

sec("L10-D8 referential integrity + CASCADE walkthrough")
cri = sqlite3.connect(":memory:")
cri.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, firstName VARCHAR(20) NOT NULL, lastName VARCHAR(20) NOT NULL);
CREATE TABLE Module (mCode CHAR(8) PRIMARY KEY, title VARCHAR(30) NOT NULL, credits INTEGER NOT NULL);
CREATE TABLE Grade (
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    grade INTEGER NOT NULL,
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID) REFERENCES Student(sID),
    FOREIGN KEY (mCode) REFERENCES Module(mCode)
);
INSERT INTO Student VALUES (1,'Johnathan','Creek'),(2,'Jane','Doe'),(3,'Mary','Jones'),(4,'Joe','Bloggs');
INSERT INTO Module VALUES ('COMP1036','Fundamentals',20),('COMP1048','Databases',10),('COMP1038','Programming',20);
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65),(6,'COMP1038',55),(6,'COMP1099',68);
""")
cri.commit()
cri.execute("PRAGMA foreign_keys = ON")
err(cri, "DELETE student 1 with NO ACTION default", "DELETE FROM Student WHERE sID = 1")
cri.commit()
cri.execute("PRAGMA foreign_keys = OFF")
cri.executescript("""
DROP TABLE Grade;
CREATE TABLE Grade (
    sID INTEGER NOT NULL,
    mCode CHAR(8) NOT NULL,
    grade INTEGER NOT NULL,
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID) REFERENCES Student(sID) ON DELETE CASCADE,
    FOREIGN KEY (mCode) REFERENCES Module(mCode) ON DELETE CASCADE
);
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65),(6,'COMP1038',55),(6,'COMP1099',68);
""")
cri.commit()
cri.execute("PRAGMA foreign_keys = ON")
cri.execute("DELETE FROM Student WHERE sID = 1")
rows(cri, "Student after CASCADE delete", "SELECT * FROM Student")
rows(cri, "Grade after CASCADE delete", "SELECT * FROM Grade")

sec("L10-D9 transactions")
ct = sqlite3.connect(":memory:")
ct.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, firstName VARCHAR(20) NOT NULL, lastName VARCHAR(20) NOT NULL);
INSERT INTO Student VALUES (2,'Jane','Doe'),(3,'Mary','Jones'),(4,'Joe','Bloggs');
""")
ct.execute("BEGIN TRANSACTION")
ct.execute("INSERT INTO Student VALUES (5, 'Jane', 'Smith')")
ct.execute("COMMIT")
rows(ct, "after COMMIT", "SELECT * FROM Student")
ct.execute("BEGIN TRANSACTION")
ct.execute("INSERT INTO Student VALUES (6, 'Adam', 'Smith')")
ct.execute("ROLLBACK")
rows(ct, "after ROLLBACK", "SELECT * FROM Student")
w("implicit transaction: every standalone INSERT/UPDATE/DELETE autocommits in SQLite (p38)")

sec("L10-D10 SQL injection: concatenation vs parameterised query (supplementary)")
w("[demo] table Users(username TEXT, password TEXT); login check by name")
ci = sqlite3.connect(":memory:")
ci.executescript("CREATE TABLE Users (username TEXT, password TEXT); INSERT INTO Users VALUES ('alice','secret'),('bob','hunter2');")
w("(a) string concatenation with input  \"' OR '1'='1\" :")
inp = "' OR '1'='1"
sql_bad = "SELECT * FROM Users WHERE username = '" + inp + "'"
w("SQL becomes: " + sql_bad)
w("OUT: " + repr(ci.execute(sql_bad).fetchall()))
w("(b) parameterised query with the same input:")
w("OUT: " + repr(ci.execute("SELECT * FROM Users WHERE username = ?", (inp,)).fetchall()))
w("(c) parameterised with a real user:")
w("OUT: " + repr(ci.execute("SELECT * FROM Users WHERE username = ?", ("alice",)).fetchall()))

sec("L10-D11 SQLite version-dependent join support")
w("SQLite version here: " + sqlite3.sqlite_version + " -> RIGHT/FULL OUTER JOIN supported (>=3.39.0)")

open(r".work\verify\sqlcheck.out.txt", "w", encoding="utf-8").write(OUT.getvalue())
print("WROTE .work/verify/sqlcheck.out.txt")
