import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.executescript("""
CREATE TABLE Seller (sID INTEGER PRIMARY KEY, sName TEXT NOT NULL);
CREATE TABLE Product (pID INTEGER PRIMARY KEY, pName TEXT NOT NULL, price INTEGER NOT NULL);
CREATE TABLE Sale (
    sID INTEGER NOT NULL REFERENCES Seller(sID),
    pID INTEGER NOT NULL REFERENCES Product(pID),
    quantity INTEGER NOT NULL,
    PRIMARY KEY (sID, pID)
);
INSERT INTO Seller VALUES (1,'Alan'),(2,'Bob'),(3,'Carl');
INSERT INTO Product VALUES (1,'Desk',100),(2,'Eraser',5),(3,'Folder',10);
INSERT INTO Sale VALUES (1,1,10),(1,3,100),(2,2,1000),(2,3,10000),(3,1,1),(3,2,2),(3,3,5);
""")

print("--- (a) pi_{sID=1 and quantity>100}(Sale) : as selection ---")
print(cur.execute("SELECT * FROM Sale WHERE sID=1 AND quantity>100").fetchall(), "(empty => no rows)")

print("\n--- (a') raw rows with sID=1 ---")
print(cur.execute("SELECT * FROM Sale WHERE sID=1").fetchall())

print("\n--- (b) pi_sName(Seller JOIN sigma_{qty>1000}(Sale)) ---")
print(cur.execute("""
SELECT DISTINCT s.sName
FROM Seller s JOIN Sale a ON s.sID = a.sID
WHERE a.quantity > 1000
""").fetchall())

print("\n--- (c) operand 1: pi_sName(Seller JOIN sigma_{qty<200 AND pID=3}(Sale)) ---")
o1 = cur.execute("""
SELECT DISTINCT s.sName
FROM Seller s JOIN Sale a ON s.sID = a.sID
WHERE a.quantity < 200 AND a.pID = 3
""").fetchall()
print("operand1 =", o1)

print("\n--- (c) operand 2: pi_sName(Seller JOIN sigma_{qty>100 AND pID=2}(Sale)) ---")
o2 = cur.execute("""
SELECT DISTINCT s.sName
FROM Seller s JOIN Sale a ON s.sID = a.sID
WHERE a.quantity > 100 AND a.pID = 2
""").fetchall()
print("operand2 =", o2)

print("\n--- (c) intersection (set semantics, not SQL INTERSECT of multisets) ---")
print(sorted(set(o1) & set(o2)))

print("\n--- sanity: intermediate relations ---")
print("sigma_{qty>1000}(Sale) =", cur.execute("SELECT sID,pID,quantity FROM Sale WHERE quantity>1000").fetchall())
print("sigma_{qty<200,pID=3}(Sale) =", cur.execute("SELECT sID,pID,quantity FROM Sale WHERE quantity<200 AND pID=3").fetchall())
print("sigma_{qty>100,pID=2}(Sale) =", cur.execute("SELECT sID,pID,quantity FROM Sale WHERE quantity>100 AND pID=2").fetchall())
print("Seller join sale (all) =", cur.execute("SELECT s.sID,s.sName,a.pID,a.quantity FROM Seller s JOIN Sale a ON s.sID=a.sID").fetchall())
print("\nSQLite version:", sqlite3.sqlite_version)
