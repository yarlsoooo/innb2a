import sqlite3, os

def show(label, cur):
    try:
        rows = cur.fetchall()
        print(f"{label}: {rows}")
    except Exception as e:
        print(f"{label}: ERROR {e}")

def run(label, con, sql):
    cur = con.cursor()
    try:
        curexec = con.executescript(sql) if False else cur.execute(sql)
        show(label, cur)
    except Exception as e:
        print(f"{label}: EXC {e}")

# ---------- L8: INSERT / SELECT ----------
print("=== L8 ===")
con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE Student (
    sID INTEGER PRIMARY KEY,
    sName VARCHAR(50) NOT NULL,
    sAddress VARCHAR(255),
    sYear INTEGER DEFAULT 1
);
INSERT INTO Student (sID, sName, sAddress, sYear) VALUES (1,'John S','1 Sun St',1);
INSERT INTO Student (sName, sAddress, sYear) VALUES ('Joe B','2 Bay St',2),('Jane D','3 Elm Rd',3);
INSERT INTO Student (sName, sAddress) VALUES ('Jack T','4 Bus Rd');
INSERT INTO Student VALUES (NULL,'Jess Y','5 Oak St',3);
""")
run("L8 SELECT *", con, "SELECT * FROM Student;")
run("L8 names+address", con, "SELECT sName, sAddress FROM Student;")
run("L8 WHERE sYear=2", con, "SELECT sName FROM Student WHERE sYear = 2;")
run("L8 AND", con, "SELECT sID FROM Student WHERE sYear = 2 AND sName = 'John S';")
run("L8 OR", con, "SELECT sID FROM Student WHERE sYear = 2 OR sName = 'John S';")
run("L8 DISTINCT", con, "SELECT DISTINCT sYear FROM Student;")
run("L8 ORDER BY single", con, "SELECT * FROM Student ORDER BY sYear;")
run("L8 ORDER BY multi", con, "SELECT * FROM Student ORDER BY sYear DESC, sAddress ASC;")
try:
    con.execute("INSERT INTO Student VALUES ('Jess Y','5 Oak St',3);")
    print("L8 bad insert: NO ERROR (unexpected)")
except Exception as e:
    print("L8 bad insert: EXC", e)

# ---------- L9: alias / subquery / aggregate / grouping ----------
print("\n=== L9 ===")
c9 = sqlite3.connect(":memory:")
c9.executescript("""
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
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),
                         (2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65);
""")
for label, sql in [
 ("L9 alias cols", "SELECT sID AS 'ID', firstName AS 'First', lastName AS 'Last' FROM Student;"),
 ("L9 alias table+where", "SELECT s.sID AS 'ID', s.lastName AS 'Last' FROM Student AS s WHERE s.sID < 3;"),
 ("L9 subquery IN >=70", "SELECT firstName, lastName FROM Student WHERE sID IN (SELECT sID FROM Grade WHERE grade >= 70);"),
 ("L9 subquery = title", "SELECT grade FROM Grade WHERE mCode = (SELECT mCode FROM Module WHERE title = 'Databases');"),
 ("L9 IN title", "SELECT title AS 'Module Title' FROM Module WHERE mCode IN (SELECT mCode FROM Grade WHERE grade >= 70);"),
 ("L9 NOT IN (1,2)", "SELECT firstName AS 'First', lastName AS 'Last' FROM Student WHERE sID NOT IN (1, 2);"),
 ("L9 EXISTS", "SELECT firstName AS 'First', lastName AS 'Last' FROM Student s WHERE EXISTS (SELECT sID FROM Grade WHERE sID = s.sID);"),
 ("L9 NOT EXISTS", "SELECT title AS 'Module Title' FROM Module m WHERE NOT EXISTS (SELECT mCode FROM Grade WHERE grade >= 70 AND mCode = m.mCode);"),
 ("L9 nested", "SELECT firstName AS 'First', lastName AS 'Last' FROM Student WHERE sID IN (SELECT sID FROM Grade WHERE mCode IN (SELECT mCode FROM Module WHERE title IN ('Fundamentals','Programming')));"),
 ("L9 POWER", "SELECT POWER(2,3);"),
 ("L9 grade+-5", "SELECT grade AS 'Original', grade-5 AS 'G-5', grade+5 AS 'G+5' FROM Grade LIMIT 5;"),
 ("L9 aggregates", "SELECT SUM(grade) AS 'Sum', AVG(grade) AS 'Average', ROUND(AVG(grade),2) AS 'Rounded Avg', MIN(grade) AS 'Low', MAX(grade) AS 'High' FROM Grade;"),
 ("L9 count", "SELECT COUNT(*) AS 'Number of Students' FROM Student;"),
 ("L9 count distinct", "SELECT COUNT(DISTINCT mCode) AS 'Unique Modules with Grades' FROM Grade WHERE grade < 40;"),
 ("L9 range/avg-min", "SELECT MAX(grade)-MIN(grade) AS 'Range of Marks', AVG(grade)-MIN(grade) AS 'Average - Lowest' FROM Grade;"),
 ("L9 concat", "SELECT firstName || ' ' || UPPER(lastName) AS 'Student Name', LENGTH(firstName)+LENGTH(lastName)+1 AS 'Length' FROM Student;"),
 ("L9 group by", "SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade' FROM Grade GROUP BY mCode;"),
 ("L9 having", "SELECT mCode AS 'Module Code', AVG(grade) AS 'Average Grade' FROM Grade GROUP BY mCode HAVING AVG(grade) >= 60;"),
 ("L9 union max/min", "SELECT MAX(grade) AS Grade FROM Grade UNION SELECT MIN(grade) AS Grade FROM Grade;"),
 ("L9 union report", "SELECT mCode AS 'Module Code', ROUND(AVG(grade),2) AS 'Average Grade' FROM Grade GROUP BY mCode UNION SELECT 'Overall' AS 'Module Code', ROUND(AVG(grade),2) FROM Grade;"),
 ("L9 null test", "SELECT * FROM Grade WHERE grade = NULL;"),
 ("L9 ifnull", "SELECT IFNULL(grade,'No Grade') FROM Grade;"),
]:
    run(label, c9, sql)

# ---------- L10: joins / update / delete / transactions ----------
print("\n=== L10 ===")
c10 = sqlite3.connect(":memory:")
c10.executescript("""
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
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),
                         (2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65),
                         (6,'COMP1038',55),(6,'COMP1099',68);
""")
print("L10 default foreign_keys:", c10.execute("PRAGMA foreign_keys;").fetchall())
for label, sql in [
 ("L10 cross join limit5", "SELECT * FROM Student CROSS JOIN Module LIMIT 5;"),
 ("L10 select multi limit5", "SELECT * FROM Student, Module LIMIT 5;"),
 ("L10 ambiguous", "SELECT sID FROM Student, Grade;"),
 ("L10 select 3 tables", "SELECT Student.sID, Module.mCode, grade FROM Student, Grade, Module WHERE Student.sID = Grade.sID AND Module.mCode = Grade.mCode;"),
 ("L10 inner join", "SELECT Student.lastName, Grade.grade FROM Student INNER JOIN Grade ON Student.sID = Grade.sID;"),
 ("L10 inner join 3", "SELECT Student.lastName, Grade.grade, Module.title FROM Student INNER JOIN Grade ON Student.sID = Grade.sID INNER JOIN Module ON Grade.mCode = Module.mCode;"),
 ("L10 left join", "SELECT Student.sID, Student.lastName AS 'Last', Grade.grade AS 'Grade' FROM Student LEFT JOIN Grade ON Student.sID = Grade.sID;"),
 ("L10 left join multi", "SELECT Student.sID, Student.lastName AS 'Last', Module.mCode AS 'Module', Grade.grade AS 'Grade' FROM Student LEFT JOIN Grade ON Student.sID = Grade.sID LEFT JOIN Module ON Grade.mCode = Module.mCode;"),
 ("L10 natural join", "SELECT Student.sID, Student.lastName AS 'Last', Grade.grade AS 'Grade' FROM Student NATURAL JOIN Grade;"),
 ("L10 natural join multi", "SELECT Student.sID, Student.lastName AS 'Last', Module.mCode AS 'Module', Grade.grade AS 'Grade' FROM Student NATURAL JOIN Grade NATURAL JOIN Module;"),
 ("L10 full outer", "SELECT Student.sID, Student.lastName AS 'Last', Module.mCode AS 'Module', Grade.grade AS 'Grade' FROM Student FULL OUTER JOIN Grade ON Student.sID = Grade.sID FULL OUTER JOIN Module ON Grade.mCode = Module.mCode;"),
]:
    run(label, c10, sql)

# UPDATE sequence (lecture p26-p28)
c10.executescript("UPDATE Student SET firstName='Johnathan', lastName='Creek' WHERE sID=1;")
run("L10 after update sID1", c10, "SELECT * FROM Student;")
c10.executescript("UPDATE Grade SET grade = grade + 10;")
run("L10 after grade+10 (limit5)", c10, "SELECT * FROM Grade LIMIT 5;")
c10.executescript("UPDATE Grade SET grade = sID + grade;")
run("L10 after grade=sID+grade (limit5)", c10, "SELECT * FROM Grade LIMIT 5;")
c10.executescript("DELETE FROM Grade WHERE sID = 3;")
run("L10 after delete grade sID3", c10, "SELECT * FROM Grade;")

# RI: PRAGMA on, delete parent fails; rebuild with cascade
c10.execute("PRAGMA foreign_keys = ON;")
try:
    c10.execute("DELETE FROM Student WHERE sID = 1;")
    print("L10 RI delete sID1 with PRAGMA ON: NO ERROR (unexpected)")
except Exception as e:
    print("L10 RI delete sID1 with PRAGMA ON: EXC", e)

c11 = sqlite3.connect(":memory:")
c11.executescript("""
PRAGMA foreign_keys = OFF;
CREATE TABLE Student(sID INTEGER PRIMARY KEY, firstName VARCHAR(20) NOT NULL, lastName VARCHAR(20) NOT NULL);
CREATE TABLE Module(mCode CHAR(8) PRIMARY KEY, title VARCHAR(30) NOT NULL, credits INTEGER NOT NULL);
CREATE TABLE Grade(
    sID INTEGER NOT NULL, mCode CHAR(8) NOT NULL, grade INTEGER NOT NULL,
    PRIMARY KEY (sID, mCode),
    FOREIGN KEY (sID) REFERENCES Student(sID) ON DELETE CASCADE,
    FOREIGN KEY (mCode) REFERENCES Module(mCode) ON DELETE CASCADE
);
INSERT INTO Student VALUES (1,'John','Smith'),(2,'Jane','Doe'),(3,'Mary','Jones'),(4,'Joe','Bloggs');
INSERT INTO Module VALUES ('COMP1036','Fundamentals',20),('COMP1048','Databases',10),('COMP1038','Programming',20);
INSERT INTO Grade VALUES (1,'COMP1036',35),(1,'COMP1048',50),(2,'COMP1048',65),(2,'COMP1038',70),(3,'COMP1036',35),(3,'COMP1038',65),(6,'COMP1038',55),(6,'COMP1099',68);
PRAGMA foreign_keys = ON;
""")
c11.executescript("DELETE FROM Student WHERE sID = 1;")
run("L10 cascade after delete sID1 Student", c11, "SELECT * FROM Student;")
run("L10 cascade after delete sID1 Grade", c11, "SELECT * FROM Grade;")

# transactions
c12 = sqlite3.connect(":memory:")
c12.executescript("""
CREATE TABLE Student(sID INTEGER PRIMARY KEY, firstName VARCHAR(20) NOT NULL, lastName VARCHAR(20) NOT NULL);
INSERT INTO Student VALUES (2,'Jane','Doe'),(3,'Mary','Jones'),(4,'Joe','Bloggs'),(5,'Jane','Smith');
""")
c12.executescript("BEGIN TRANSACTION; INSERT INTO Student VALUES (6,'Adam','Smith'); ROLLBACK;")
run("L10 after rollback", c12, "SELECT * FROM Student;")
c12.executescript("BEGIN TRANSACTION; INSERT INTO Student VALUES (6,'Adam','Smith'); COMMIT;")
run("L10 after commit", c12, "SELECT * FROM Student;")

# PRAGMA quirk check: NULL in non-integer primary key
c13 = sqlite3.connect(":memory:")
c13.executescript("CREATE TABLE T(code CHAR(8) PRIMARY KEY, x TEXT); INSERT INTO T VALUES (NULL,'a');")
run("L7 SQLite PK NULL quirk", c13, "SELECT * FROM T;")
print("done")
