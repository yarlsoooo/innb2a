import sqlite3

# ---------- 2024-25: Seller / Product / Sale ----------
c = sqlite3.connect(":memory:"); cur = c.cursor()
cur.executescript("""
CREATE TABLE Seller (sID INTEGER PRIMARY KEY, sName TEXT NOT NULL);
CREATE TABLE Product (pID INTEGER PRIMARY KEY, pName TEXT NOT NULL, price INTEGER NOT NULL);
CREATE TABLE Sale (sID INTEGER NOT NULL, pID INTEGER NOT NULL, quantity INTEGER NOT NULL,
                   PRIMARY KEY (sID,pID),
                   FOREIGN KEY (sID) REFERENCES Seller(sID),
                   FOREIGN KEY (pID) REFERENCES Product(pID));
INSERT INTO Seller VALUES (1,'Alan'),(2,'Bob'),(3,'Carl');
INSERT INTO Product VALUES (1,'Desk',100),(2,'Eraser',5),(3,'Folder',10);
INSERT INTO Sale VALUES (1,1,10),(1,3,100),(2,2,1000),(2,3,10000),(3,1,1),(3,2,2),(3,3,5);
""")
q = """SELECT sName, pName, MAX(quantity) AS 'Sold'
FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
GROUP BY sID
ORDER BY sID DESC;"""
print("2024-25 Q2(2) ->", cur.execute(q).fetchall())
print("   bare sID   ->", cur.execute("""SELECT sID, sName, pName, MAX(quantity) AS 'Sold'
FROM Sale NATURAL JOIN Seller NATURAL JOIN Product GROUP BY sID ORDER BY sID DESC;""").fetchall())

# ---------- 2022: Student / Module / Mark ----------
c2 = sqlite3.connect(":memory:"); cur2 = c2.cursor()
cur2.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, sName TEXT NOT NULL);
CREATE TABLE Module (mCode TEXT PRIMARY KEY, mTitle TEXT NOT NULL);
CREATE TABLE Mark (sID INTEGER NOT NULL, mCode TEXT NOT NULL, mark INTEGER NOT NULL,
                   PRIMARY KEY (sID,mCode),
                   FOREIGN KEY (sID) REFERENCES Student(sID),
                   FOREIGN KEY (mCode) REFERENCES Module(mCode));
INSERT INTO Student VALUES (1,'Tom'),(2,'John'),(3,'Mike');
INSERT INTO Module VALUES ('DBI','Databases and Interfaces'),
                          ('PGA','Programming and Algorithms'),
                          ('MCS','Mathematics for Computer Scientists');
INSERT INTO Mark VALUES (1,'DBI',30),(1,'PGA',60),(1,'MCS',80),
                        (2,'DBI',60),(2,'MCS',45),
                        (3,'DBI',71),(3,'PGA',35),(3,'MCS',60);
""")
print("\n2022 Q2(b) inner ->", cur2.execute("SELECT sID FROM Mark WHERE mark < 40;").fetchall())
q2 = """SELECT sName, mTitle, mCode, mark
FROM Student NATURAL JOIN Mark NATURAL JOIN Module
WHERE sID NOT IN ( SELECT sID FROM Mark WHERE mark < 40)
ORDER BY mark;"""
print("2022 Q2(b) out   ->", cur2.execute(q2).fetchall())
print("2022 Q2(c) avg/range ->", cur2.execute("""
SELECT s.sName, AVG(m.mark), MAX(m.mark)-MIN(m.mark)
FROM Student s JOIN Mark m ON s.sID=m.sID GROUP BY s.sID ORDER BY s.sID;""").fetchall())
