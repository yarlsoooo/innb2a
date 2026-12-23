"""COMP1048 exam.md - real SQLite verification for all three past papers.

Runs every SQL used in exam.md against in-memory SQLite databases built from the
exam paper data (2024-25 Seller/Product/Sale, 2023-24 Customer/Brand/Purchase,
2022 Student/Module/Mark) plus sample data for the three ERD designs.
Prints raw outputs so the outputs can be transcribed verbatim into the document.
"""
import sqlite3
import sys
import traceback

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

OK = 0
FAIL = []


def hr(title):
    print()
    print('#' * 78)
    print('## ' + title)
    print('#' * 78)


def sub(title):
    print()
    print('== ' + title + ' ==')


def q(con, sql, label=''):
    """Run one SQL and print the raw output."""
    global OK
    sql_clean = ' '.join(sql.split())
    print('-- ' + (label or sql_clean))
    print('SQL: ' + sql_clean)
    try:
        cur = con.execute(sql)
        rows = cur.fetchall()
        print('OUT: ' + repr(rows))
        OK += 1
        return rows
    except Exception as e:
        print('ERR: %s: %s' % (type(e).__name__, e))
        return None


def qerr(con, sql, label=''):
    """Run SQL that is expected to fail; print the error (used for 'invalid' answers)."""
    print('-- ' + (label or sql))
    print('SQL: ' + ' '.join(sql.split()))
    try:
        rows = con.execute(sql).fetchall()
        print('OUT (unexpectedly succeeded): ' + repr(rows))
    except Exception as e:
        print('ERR (expected): %s: %s' % (type(e).__name__, e))


def ddl_check(con, statements):
    """Execute DDL/data statements one by one; print each with OK."""
    for s in statements:
        s2 = ' '.join(s.split())
        try:
            con.execute(s)
            print('OK  : ' + (s2[:120] + ('...' if len(s2) > 120 else '')))
        except Exception as e:
            print('FAIL: %s -> %s: %s' % (s2[:120], type(e).__name__, e))
            FAIL.append(s2[:80])


# ---------------------------------------------------------------- 2024-25
def build_2425(con):
    hr('2024-25  Seller / Product / Sale')
    con.execute('PRAGMA foreign_keys = ON;')
    ddl_check(con, [
        'CREATE TABLE Seller (sID INTEGER PRIMARY KEY, sName TEXT NOT NULL)',
        'CREATE TABLE Product (pID INTEGER PRIMARY KEY, pName TEXT NOT NULL, price INTEGER NOT NULL)',
        '''CREATE TABLE Sale (
             sID INTEGER NOT NULL, pID INTEGER NOT NULL, quantity INTEGER NOT NULL,
             PRIMARY KEY (sID, pID),
             FOREIGN KEY (sID) REFERENCES Seller(sID) ON UPDATE CASCADE ON DELETE RESTRICT,
             FOREIGN KEY (pID) REFERENCES Product(pID) ON UPDATE CASCADE ON DELETE RESTRICT)''',
        "INSERT INTO Seller  VALUES (1,'Alan'),(2,'Bob'),(3,'Carl')",
        "INSERT INTO Product VALUES (1,'Desk',100),(2,'Eraser',5),(3,'Folder',10)",
        'INSERT INTO Sale VALUES (1,1,10),(1,3,100),(2,2,1000),(2,3,10000),(3,1,1),(3,2,2),(3,3,5)',
    ])
    # FK really enforced?
    sub('FK enforced check (should fail)')
    try:
        con.execute('INSERT INTO Sale VALUES (99,1,1)')
        print('ERR: FK NOT enforced (bad)')
    except Exception as e:
        print('OK: %s: %s' % (type(e).__name__, e))
    con.rollback()

    sub('base tables')
    for t in ('Seller', 'Product', 'Sale'):
        q(con, 'SELECT * FROM ' + t)

    hr('2024-25 Q2(1)(a)')
    q(con, 'SELECT * FROM Sale WHERE sID = 1', 'sigma_{sID=1}(Sale)')
    q(con, 'SELECT * FROM Sale WHERE sID = 1 AND quantity > 100', 'sigma_{sID=1 and quantity>100}(Sale)')

    hr('2024-25 Q2(1)(b)')
    q(con, 'SELECT * FROM Sale WHERE quantity > 1000', 'sigma_{quantity>1000}(Sale)')
    q(con, '''SELECT * FROM Seller NATURAL JOIN (SELECT * FROM Sale WHERE quantity > 1000)''',
      'Seller natural-join sigma result')
    q(con, '''SELECT DISTINCT sName FROM Seller s JOIN Sale a ON s.sID = a.sID WHERE a.quantity > 1000''',
      'pi_{sName}(...)')

    hr('2024-25 Q2(1)(c)')
    q(con, '''SELECT * FROM Sale WHERE quantity < 200 AND pID = 3''', 'operand1 sigma')
    q(con, '''SELECT DISTINCT s.sName FROM Seller s JOIN (SELECT * FROM Sale WHERE quantity < 200 AND pID = 3) a
              ON s.sID = a.sID''', 'operand1 pi')
    q(con, '''SELECT * FROM Sale WHERE quantity > 100 AND pID = 2''', 'operand2 sigma')
    q(con, '''SELECT DISTINCT s.sName FROM Seller s JOIN (SELECT * FROM Sale WHERE quantity > 100 AND pID = 2) a
              ON s.sID = a.sID''', 'operand2 pi')
    q(con, '''SELECT DISTINCT s.sName FROM Seller s JOIN (SELECT * FROM Sale WHERE quantity < 200 AND pID = 3) a
              ON s.sID = a.sID
              INTERSECT
              SELECT DISTINCT s.sName FROM Seller s JOIN (SELECT * FROM Sale WHERE quantity > 100 AND pID = 2) a
              ON s.sID = a.sID''', 'intersection')

    hr('2024-25 Q2(2) NATURAL JOIN / GROUP BY / MAX')
    q(con, '''SELECT Sale.sID, Sale.pID, Sale.quantity, Seller.sName, Product.pName, Product.price
              FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
              ORDER BY Sale.sID, Sale.quantity''', 'intermediate: the 7 joined rows')
    q(con, '''SELECT sName, pName, MAX(quantity) AS 'Sold'
              FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
              GROUP BY sID
              ORDER BY sID DESC''', 'the exam query (bare columns + MAX)')
    q(con, '''SELECT sID, sName, pName, MAX(quantity) AS 'Sold'
              FROM Sale NATURAL JOIN Seller NATURAL JOIN Product
              GROUP BY sID
              ORDER BY sID DESC''', 'diagnostic: sID included')

    hr('2024-25 Q2(3) total revenue per seller')
    q(con, '''SELECT s.sName, p.pName, a.quantity, p.price, a.quantity * p.price AS revenue
              FROM Seller s JOIN Sale a ON a.sID = s.sID JOIN Product p ON p.pID = a.pID
              ORDER BY s.sID, p.pID''', 'intermediate: per-sale revenue')
    q(con, '''SELECT s.sName, SUM(a.quantity * p.price) AS totalRevenue
              FROM Seller s
              JOIN Sale a ON a.sID = s.sID
              JOIN Product p ON p.pID = a.pID
              GROUP BY s.sID, s.sName
              ORDER BY s.sID''', 'primary answer (INNER JOIN)')
    q(con, '''SELECT s.sName, COALESCE(SUM(a.quantity * p.price), 0) AS totalRevenue
              FROM Seller s
              LEFT JOIN Sale a ON a.sID = s.sID
              LEFT JOIN Product p ON p.pID = a.pID
              GROUP BY s.sID, s.sName
              ORDER BY s.sID''', 'robust variant (LEFT JOIN, keeps sellers with no sales)')

    # ------------------------------------------------------------ Olympic design
    hr('2024-25 Q3(1)(2) Olympic ERD -> DDL (my design)')
    ddl_check(con, [
        '''CREATE TABLE Sport (
             sportID INTEGER PRIMARY KEY,
             sportName TEXT NOT NULL UNIQUE)''',
        '''CREATE TABLE Event (
             eventID INTEGER PRIMARY KEY,
             eventName TEXT NOT NULL,
             sportID INTEGER NOT NULL,
             UNIQUE (sportID, eventName),
             FOREIGN KEY (sportID) REFERENCES Sport(sportID)
                 ON UPDATE CASCADE ON DELETE RESTRICT)''',
        '''CREATE TABLE Nation (
             nationID INTEGER PRIMARY KEY,
             nationName TEXT NOT NULL UNIQUE)''',
        '''CREATE TABLE Athlete (
             regNo INTEGER PRIMARY KEY,
             athleteName TEXT NOT NULL,
             gender TEXT NOT NULL CHECK (gender IN ('M','F')),
             dateOfBirth TEXT NOT NULL,
             nationID INTEGER NOT NULL,
             FOREIGN KEY (nationID) REFERENCES Nation(nationID)
                 ON UPDATE CASCADE ON DELETE RESTRICT)''',
        '''CREATE TABLE Competition (
             regNo INTEGER NOT NULL,
             eventID INTEGER NOT NULL,
             PRIMARY KEY (regNo, eventID),
             FOREIGN KEY (regNo) REFERENCES Athlete(regNo)
                 ON UPDATE CASCADE ON DELETE CASCADE,
             FOREIGN KEY (eventID) REFERENCES Event(eventID)
                 ON UPDATE CASCADE ON DELETE CASCADE)''',
        '''CREATE TABLE Medal (
             medalID INTEGER PRIMARY KEY,
             eventID INTEGER NOT NULL,
             rank INTEGER NOT NULL CHECK (rank BETWEEN 1 AND 3),
             regNo INTEGER NOT NULL,
             UNIQUE (eventID, rank),
             FOREIGN KEY (eventID) REFERENCES Event(eventID)
                 ON UPDATE CASCADE ON DELETE CASCADE,
             FOREIGN KEY (regNo) REFERENCES Athlete(regNo)
                 ON UPDATE CASCADE ON DELETE RESTRICT)''',
        "INSERT INTO Sport VALUES (1,'Athletics'),(2,'Swimming'),(3,'Gymnastics')",
        "INSERT INTO Nation VALUES (1,'China'),(2,'United States'),(3,'Great Britain'),(4,'Japan'),(5,'France')",
        '''INSERT INTO Event VALUES (1,"Men's 100m Sprint",1),(2,"Women's 100m Sprint",1),
             (3,'Marathon',1),(4,"Men's 100m Freestyle",2),(5,"Women's 100m Freestyle",2),
             (6,"200m Butterfly",2),(7,"Women's Floor",3),(8,"Men's Vault",3)''',
        '''INSERT INTO Athlete VALUES (101,'Li Na','F','1998-03-01',1),
             (102,'Wang Wei','M','1996-07-12',1),(103,'Zhang Min','F','2000-01-20',1),
             (201,'John Smith','M','1997-05-09',2),(202,'Emily Davis','F','1999-11-30',2),
             (203,'Mike Brown','M','1995-02-14',2),(204,'Sarah Wilson','F','2001-08-08',2),
             (301,'Tom Taylor','M','1996-04-04',3),(302,'Lucy Clark','F','1998-12-25',3),
             (401,'Ken Sato','M','1997-09-17',4),(402,'Yui Tanaka','F','2000-06-06',4),
             (501,'Pierre Martin','M','1999-03-03',5)''',
        '''INSERT INTO Competition VALUES (101,1),(101,3),(102,1),(201,1),(201,4),(202,2),
             (203,4),(204,5),(301,8),(302,7),(401,8),(402,6),(501,2)''',
        '''INSERT INTO Medal VALUES (1,1,1,201),(2,1,2,102),(3,1,3,401),
             (4,2,1,202),(5,2,2,501),(6,2,3,103),
             (7,3,1,101),(8,3,2,204),(9,3,3,203),
             (10,4,1,201),(11,4,2,203),(12,4,3,301),
             (13,5,1,103),(14,5,2,204),(15,5,3,202),
             (16,6,1,103),(17,6,2,402),(18,6,3,501),
             (19,7,1,301),(20,7,2,302),(21,7,3,101),
             (22,8,1,401),(23,8,2,301),(24,8,3,203)''',
    ])
    sub('FK enforced check (should fail: unknown nation)')
    try:
        con.execute("INSERT INTO Athlete VALUES (999,'X','M','2000-01-01',99)")
        print('ERR: FK NOT enforced (bad)')
    except Exception as e:
        print('OK: %s: %s' % (type(e).__name__, e))
    con.rollback()

    hr('2024-25 Q3(3) top three countries by gold medals')
    q(con, '''SELECT n.nationName, a.athleteName, m.rank
              FROM Nation n JOIN Athlete a ON a.nationID = n.nationID
              JOIN Medal m ON m.regNo = a.regNo
              WHERE m.rank = 1
              ORDER BY n.nationName''', 'intermediate: gold medals with nation')
    q(con, '''SELECT n.nationName, COUNT(*) AS goldMedals
              FROM Nation n JOIN Athlete a ON a.nationID = n.nationID
              JOIN Medal m ON m.regNo = a.regNo
              WHERE m.rank = 1
              GROUP BY n.nationID, n.nationName
              ORDER BY goldMedals DESC, n.nationName DESC''', 'full ranking before LIMIT')
    q(con, '''SELECT n.nationName, COUNT(*) AS goldMedals
              FROM Nation n JOIN Athlete a ON a.nationID = n.nationID
              JOIN Medal m ON m.regNo = a.regNo
              WHERE m.rank = 1
              GROUP BY n.nationID, n.nationName
              ORDER BY goldMedals DESC, n.nationName DESC
              LIMIT 3''', 'answer: LIMIT 3')

    hr('2024-25 Q3(2) constraint demos (DDL 8 marks)')
    qerr(con, 'INSERT INTO Medal VALUES (99,1,1,101)',
         'UNIQUE(eventID, rank) blocks a second gold medal for event 1')
    qerr(con, 'INSERT INTO Medal VALUES (98,1,4,101)',
         'CHECK(rank BETWEEN 1 AND 3) blocks rank 4')
    qerr(con, "INSERT INTO Athlete VALUES (999,'X','M','2000-01-01',99)",
         'FK blocks an athlete whose nation does not exist')
    qerr(con, 'DELETE FROM Nation WHERE nationID = 1',
         'ON DELETE RESTRICT: cannot delete a nation with athletes')
    qerr(con, 'DELETE FROM Athlete WHERE regNo = 201',
         'ON DELETE RESTRICT: cannot delete an athlete holding medals')
    q(con, 'DELETE FROM Competition WHERE regNo = 101',
      'ON DELETE CASCADE demo: a competition row can be deleted')

    con.close()


# ---------------------------------------------------------------- 2023-24
def build_2324(con):
    hr('2023-24  Customer / Brand / Purchase')
    con.execute('PRAGMA foreign_keys = ON;')
    ddl_check(con, [
        'CREATE TABLE Customer (cID INTEGER PRIMARY KEY, cName TEXT NOT NULL)',
        'CREATE TABLE Brand (bCode TEXT PRIMARY KEY, bName TEXT NOT NULL)',
        '''CREATE TABLE Purchase (
             cID INTEGER NOT NULL, bCode TEXT NOT NULL, pItem TEXT NOT NULL, pCost INTEGER NOT NULL,
             PRIMARY KEY (cID, bCode, pItem),
             FOREIGN KEY (cID) REFERENCES Customer(cID) ON UPDATE CASCADE ON DELETE RESTRICT,
             FOREIGN KEY (bCode) REFERENCES Brand(bCode) ON UPDATE CASCADE ON DELETE RESTRICT)''',
        "INSERT INTO Customer VALUES (1,'Tom'),(2,'John'),(3,'Mike')",
        # NOTE: the paper's Purchase table uses bCode 'PGA', which is missing from the
        # paper's Brand table; add it here so that referential integrity holds.
        '''INSERT INTO Brand VALUES ('MSI','Micro-Star International'),('ROG','Republic of Gamers'),
             ('GALAX','Galaxy Microsystems'),('GS','G.Skill'),('COR','Corsair Gaming'),
             ('KT','Kingston'),('HP','Hewlett-Packard'),('PGA','PGA')''',
        '''INSERT INTO Purchase VALUES (1,'ROG','Graphic Card',18000),(1,'PGA','Memory',800),
             (1,'ROG','Monitor',5500),(2,'MSI','Graphic Card',14500),(2,'COR','Memory',350),
             (3,'GALAX','Graphic Card',15000),(3,'KT','Memory',600),(3,'HP','Monitor',3000)''',
    ])
    sub('FK enforced check (should fail)')
    try:
        con.execute("INSERT INTO Purchase VALUES (9,'ROG','Mouse',10)")
        print('ERR: FK NOT enforced (bad)')
    except Exception as e:
        print('OK: %s: %s' % (type(e).__name__, e))
    con.rollback()

    sub('base tables')
    for t in ('Customer', 'Brand', 'Purchase'):
        q(con, 'SELECT * FROM ' + t)

    hr('2023-24 Q2(a)(i)')
    qerr(con, 'SELECT * FROM Purchase WHERE cID = 1 AND price > 5000',
         'literal exam text: price is not an attribute of Purchase')
    q(con, 'SELECT * FROM Purchase WHERE cID = 1 AND pCost > 5000',
      'reading price as pCost')

    hr('2023-24 Q2(a)(ii)')
    q(con, 'SELECT * FROM Purchase WHERE pCost > 2000', 'sigma_{pCost>2000}(Purchase)')
    q(con, '''SELECT * FROM Brand NATURAL JOIN (SELECT * FROM Purchase WHERE pCost > 2000)''',
      'Brand natural-join sigma result')
    q(con, '''SELECT DISTINCT b.bName FROM Brand b JOIN Purchase p ON b.bCode = p.bCode
              WHERE p.pCost > 2000 ORDER BY b.bName''', 'pi_{bName}(...)')

    hr('2023-24 Q2(a)(iii)')
    q(con, '''SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500''', 'operand1 sigma')
    q(con, '''SELECT DISTINCT c.cName FROM Customer c
              JOIN (SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500) p ON c.cID = p.cID''',
      'operand1 pi')
    q(con, '''SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000''', 'operand2 sigma')
    q(con, '''SELECT DISTINCT c.cName FROM Customer c
              JOIN (SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000) p ON c.cID = p.cID''',
      'operand2 pi')
    q(con, '''SELECT DISTINCT c.cName FROM Customer c
              JOIN (SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500) p ON c.cID = p.cID
              UNION
              SELECT DISTINCT c.cName FROM Customer c
              JOIN (SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000) p ON c.cID = p.cID''',
      'union (exam asks for UNION)')
    q(con, '''SELECT DISTINCT c.cName FROM Customer c
              JOIN (SELECT * FROM Purchase WHERE pItem = 'Memory' AND pCost < 500) p ON c.cID = p.cID
              INTERSECT
              SELECT DISTINCT c.cName FROM Customer c
              JOIN (SELECT * FROM Purchase WHERE pItem = 'Graphic Card' AND pCost > 15000) p ON c.cID = p.cID''',
      'intersection (contrast: empty)')

    hr('2023-24 Q2(b) NOT IN')
    q(con, "SELECT cID FROM Purchase WHERE pItem = 'Monitor'", 'subquery result')
    q(con, '''SELECT DISTINCT cName FROM Customer NATURAL JOIN Purchase
              WHERE cID NOT IN (SELECT cID FROM Purchase WHERE pItem = 'Monitor')''',
      'the exam query')

    hr('2023-24 Q2(c) top-spend brand per customer')
    q(con, '''SELECT c.cID, c.cName, p.bCode, SUM(p.pCost) AS brandTotal
              FROM Customer c JOIN Purchase p ON c.cID = p.cID
              GROUP BY c.cID, c.cName, p.bCode
              ORDER BY c.cID, brandTotal DESC''', 'intermediate: spend per customer/brand')
    q(con, '''SELECT c.cName, p.bCode, SUM(p.pCost) AS totalSpend
              FROM Customer c JOIN Purchase p ON c.cID = p.cID
              GROUP BY c.cID, c.cName, p.bCode
              HAVING SUM(p.pCost) = (
                  SELECT MAX(brandTotal) FROM (
                      SELECT SUM(p2.pCost) AS brandTotal
                      FROM Purchase p2
                      WHERE p2.cID = c.cID
                      GROUP BY p2.bCode))
              ORDER BY c.cName''', 'primary answer (correlated subquery)')
    q(con, '''SELECT c.cName, t.bCode, t.brandTotal
              FROM Customer c
              JOIN (SELECT cID, bCode, SUM(pCost) AS brandTotal
                    FROM Purchase GROUP BY cID, bCode) t ON t.cID = c.cID
              WHERE t.brandTotal = (
                  SELECT MAX(u.brandTotal)
                  FROM (SELECT cID, bCode, SUM(pCost) AS brandTotal
                        FROM Purchase GROUP BY cID, bCode) u
                  WHERE u.cID = c.cID)
              ORDER BY c.cName''', 'alternative answer (derived table)')

    # ------------------------------------------------------------ GRP design
    hr('2023-24 Q3(a)(b) GRP ERD -> DDL (my design)')
    ddl_check(con, [
        '''CREATE TABLE Teacher (
             staffID INTEGER PRIMARY KEY,
             tName TEXT NOT NULL,
             gender TEXT NOT NULL CHECK (gender IN ('M','F')))''',
        '''CREATE TABLE Topic (
             topicID INTEGER PRIMARY KEY,
             title TEXT NOT NULL,
             description TEXT NOT NULL,
             staffID INTEGER NOT NULL UNIQUE,
             FOREIGN KEY (staffID) REFERENCES Teacher(staffID)
                 ON UPDATE CASCADE ON DELETE RESTRICT)''',
        '''CREATE TABLE Team (
             teamID INTEGER PRIMARY KEY,
             teamName TEXT NOT NULL UNIQUE,
             supervisorID INTEGER NOT NULL,
             topicID INTEGER UNIQUE,
             FOREIGN KEY (supervisorID) REFERENCES Teacher(staffID)
                 ON UPDATE CASCADE ON DELETE RESTRICT,
             FOREIGN KEY (topicID) REFERENCES Topic(topicID)
                 ON UPDATE CASCADE ON DELETE SET NULL)''',
        '''CREATE TABLE Student (
             studentID INTEGER PRIMARY KEY,
             sName TEXT NOT NULL,
             gender TEXT NOT NULL CHECK (gender IN ('M','F')),
             teamID INTEGER NOT NULL,
             FOREIGN KEY (teamID) REFERENCES Team(teamID)
                 ON UPDATE CASCADE ON DELETE RESTRICT)''',
        '''CREATE TABLE Assessment (
             teamID INTEGER NOT NULL,
             staffID INTEGER NOT NULL,
             score INTEGER NOT NULL CHECK (score BETWEEN 0 AND 100),
             PRIMARY KEY (teamID, staffID),
             FOREIGN KEY (teamID) REFERENCES Team(teamID)
                 ON UPDATE CASCADE ON DELETE CASCADE,
             FOREIGN KEY (staffID) REFERENCES Teacher(staffID)
                 ON UPDATE CASCADE ON DELETE RESTRICT)''',
        '''INSERT INTO Teacher VALUES (1,'Alice Chen','F'),(2,'Bob Wang','M'),
             (3,'Carol Li','F'),(4,'David Xu','M'),(5,'Eve Zhang','F')''',
        '''INSERT INTO Topic VALUES (1,'Smart Campus','A web app for campus services',1),
             (2,'Traffic Prediction','ML model for traffic flow',2),
             (3,'Library Assistant','Chatbot for library queries',3),
             (4,'Lab Booking','Booking system for labs',4)''',
        '''INSERT INTO Team VALUES (1,'Team Alpha',1,1),(2,'Team Beta',2,2),
             (3,'Team Gamma',3,3),(4,'Team Delta',4,NULL)''',
        '''INSERT INTO Student VALUES (1001,'Amy Liu','F',1),(1002,'Ben Zhou','M',1),
             (1003,'Cindy Wu','F',2),(1004,'Dan Ma','M',2),
             (1005,'Ella Sun','F',3),(1006,'Frank Hu','M',4)''',
        '''INSERT INTO Assessment VALUES (1,1,80),(1,2,75),(1,3,72),
             (2,1,60),(2,2,65),(2,3,70),
             (3,4,88),(3,5,90),(3,1,85),
             (4,2,72),(4,4,78),(4,5,81)''',
    ])
    sub('checks: topic unique per teacher / team')
    qerr(con, "INSERT INTO Topic VALUES (5,'Extra','x',1)", 'teacher already provides a topic (should fail)')
    qerr(con, 'INSERT INTO Team VALUES (5, "Team Epsilon", 1, 1)', 'topic already allocated (should fail)')

    hr('2023-24 Q3(c) students whose average team score >= 70')
    q(con, '''SELECT t.teamID, t.teamName, AVG(a.score) AS teamAverage
              FROM Team t JOIN Assessment a ON a.teamID = t.teamID
              GROUP BY t.teamID, t.teamName
              ORDER BY t.teamID''', 'intermediate: average score per team')
    q(con, '''SELECT s.studentID
              FROM Student s JOIN Assessment a ON a.teamID = s.teamID
              GROUP BY s.studentID
              HAVING AVG(a.score) >= 70
              ORDER BY s.studentID''', 'answer')
    q(con, '''SELECT s.studentID, s.sName, s.teamID
              FROM Student s JOIN Assessment a ON a.teamID = s.teamID
              GROUP BY s.studentID, s.sName, s.teamID
              HAVING AVG(a.score) >= 70
              ORDER BY s.studentID''', 'diagnostic: with names')

    hr('2023-24 Q2(d) transaction demo (ACID)')
    q(con, 'SELECT COUNT(*) FROM Customer', 'before the transaction')
    con.execute('BEGIN')
    con.execute("INSERT INTO Customer VALUES (4, 'Anna')")
    q(con, 'SELECT COUNT(*) FROM Customer', 'inside the transaction (uncommitted)')
    con.execute('ROLLBACK')
    q(con, 'SELECT COUNT(*) FROM Customer', 'after ROLLBACK: the insert is undone')
    con.execute('BEGIN')
    con.execute("INSERT INTO Customer VALUES (5, 'Ben')")
    con.execute('COMMIT')
    q(con, 'SELECT COUNT(*) FROM Customer', 'after COMMIT: the insert is kept')

    hr('2023-24 Q3(b) DDL constraint demos')
    qerr(con, 'DELETE FROM Team WHERE teamID = 1',
         'ON DELETE RESTRICT: students still reference team 1')
    q(con, 'DELETE FROM Assessment WHERE teamID = 4',
      'ON DELETE CASCADE demo: removing a team assessment row is allowed')

    con.close()


# ---------------------------------------------------------------- 2022
def build_2022(con):
    hr('2022  Student / Module / Mark')
    con.execute('PRAGMA foreign_keys = ON;')
    ddl_check(con, [
        'CREATE TABLE Student (sID INTEGER PRIMARY KEY, sName TEXT NOT NULL)',
        'CREATE TABLE Module (mCode TEXT PRIMARY KEY, mTitle TEXT NOT NULL)',
        '''CREATE TABLE Mark (
             sID INTEGER NOT NULL, mCode TEXT NOT NULL, mark INTEGER NOT NULL
                 CHECK (mark BETWEEN 0 AND 100),
             PRIMARY KEY (sID, mCode),
             FOREIGN KEY (sID) REFERENCES Student(sID) ON UPDATE CASCADE ON DELETE RESTRICT,
             FOREIGN KEY (mCode) REFERENCES Module(mCode) ON UPDATE CASCADE ON DELETE RESTRICT)''',
        "INSERT INTO Student VALUES (1,'Tom'),(2,'John'),(3,'Mike')",
        '''INSERT INTO Module VALUES ('DBI','Databases and Interfaces'),
             ('PGA','Programming and Algorithms'),
             ('MCS','Mathematics for Computer Scientists')''',
        '''INSERT INTO Mark VALUES (1,'DBI',30),(1,'PGA',60),(1,'MCS',80),
             (2,'DBI',60),(2,'MCS',45),(3,'DBI',71),(3,'PGA',35),(3,'MCS',60)''',
    ])
    sub('FK enforced check (should fail)')
    try:
        con.execute("INSERT INTO Mark VALUES (9,'DBI',50)")
        print('ERR: FK NOT enforced (bad)')
    except Exception as e:
        print('OK: %s: %s' % (type(e).__name__, e))
    con.rollback()

    sub('base tables')
    for t in ('Student', 'Module', 'Mark'):
        q(con, 'SELECT * FROM ' + t)

    hr('2022 Q2(a)(i)')
    q(con, 'SELECT * FROM Mark WHERE sID = 1 AND mark > 65', 'sigma_{sID=1 and mark>65}(Mark)')

    hr('2022 Q2(a)(ii)')
    q(con, 'SELECT * FROM Mark WHERE mark < 40', 'sigma_{mark<40}(Mark)')
    q(con, '''SELECT * FROM Module NATURAL JOIN (SELECT * FROM Mark WHERE mark < 40)''',
      'Module natural-join sigma result')
    q(con, '''SELECT DISTINCT m.mTitle FROM Module m JOIN Mark k ON m.mCode = k.mCode
              WHERE k.mark < 40 ORDER BY m.mTitle''', 'pi_{mTitle}(...)')

    hr('2022 Q2(a)(iii)')
    q(con, "SELECT * FROM Mark WHERE mark > 70 AND mCode = 'DBI'", 'operand1 sigma')
    q(con, '''SELECT DISTINCT s.sName FROM Student s
              JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'DBI') k ON s.sID = k.sID''',
      'operand1 pi')
    q(con, "SELECT * FROM Mark WHERE mark > 70 AND mCode = 'MCS'", 'operand2 sigma')
    q(con, '''SELECT DISTINCT s.sName FROM Student s
              JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'MCS') k ON s.sID = k.sID''',
      'operand2 pi')
    q(con, '''SELECT DISTINCT s.sName FROM Student s
              JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'DBI') k ON s.sID = k.sID
              UNION
              SELECT DISTINCT s.sName FROM Student s
              JOIN (SELECT * FROM Mark WHERE mark > 70 AND mCode = 'MCS') k ON s.sID = k.sID''',
      'union')

    hr('2022 Q2(b) NOT IN / ORDER BY')
    q(con, 'SELECT sID FROM Mark WHERE mark < 40', 'subquery result')
    q(con, '''SELECT sName, mTitle, mCode, mark
              FROM Student NATURAL JOIN Mark NATURAL JOIN Module
              WHERE sID NOT IN (SELECT sID FROM Mark WHERE mark < 40)
              ORDER BY mark''', 'the exam query')

    hr('2022 Q2(c) average mark and range per student')
    q(con, '''SELECT s.sID, s.sName, AVG(m.mark) AS avgMark,
                     MAX(m.mark) - MIN(m.mark) AS markRange
              FROM Student s JOIN Mark m ON s.sID = m.sID
              GROUP BY s.sID, s.sName
              ORDER BY s.sID''', 'answer')
    q(con, '''SELECT s.sID, s.sName, AVG(m.mark) AS avgMark,
                     MAX(m.mark) - MIN(m.mark) AS markRange
              FROM Student s LEFT JOIN Mark m ON s.sID = m.sID
              GROUP BY s.sID, s.sName
              ORDER BY s.sID''', 'LEFT JOIN variant (students without marks)')

    # ------------------------------------------------------------ conference
    hr('2022 Q3(a)(b) conference ERD -> DDL (my design)')
    ddl_check(con, [
        '''CREATE TABLE Participant (
             participantID INTEGER PRIMARY KEY,
             pName TEXT NOT NULL,
             email TEXT NOT NULL UNIQUE)''',
        '''CREATE TABLE Paper (
             paperID INTEGER PRIMARY KEY,
             title TEXT NOT NULL)''',
        '''CREATE TABLE Authorship (
             participantID INTEGER NOT NULL,
             paperID INTEGER NOT NULL,
             PRIMARY KEY (participantID, paperID),
             FOREIGN KEY (participantID) REFERENCES Participant(participantID)
                 ON UPDATE CASCADE ON DELETE CASCADE,
             FOREIGN KEY (paperID) REFERENCES Paper(paperID)
                 ON UPDATE CASCADE ON DELETE CASCADE)''',
        '''CREATE TABLE Assignment (
             paperID INTEGER NOT NULL,
             reviewerID INTEGER NOT NULL,
             PRIMARY KEY (paperID, reviewerID),
             FOREIGN KEY (paperID) REFERENCES Paper(paperID)
                 ON UPDATE CASCADE ON DELETE CASCADE,
             FOREIGN KEY (reviewerID) REFERENCES Participant(participantID)
                 ON UPDATE CASCADE ON DELETE RESTRICT)''',
        '''CREATE TABLE Review (
             reviewID INTEGER PRIMARY KEY,
             paperID INTEGER NOT NULL,
             reviewerID INTEGER NOT NULL,
             recommendation TEXT NOT NULL
                 CHECK (recommendation IN ('positive', 'negative')),
             UNIQUE (paperID, reviewerID),
             FOREIGN KEY (paperID, reviewerID)
                 REFERENCES Assignment(paperID, reviewerID)
                 ON UPDATE CASCADE ON DELETE CASCADE)''',
        '''INSERT INTO Participant VALUES
             (1,'Alice','alice@unnc.edu.cn'),(2,'Bob','bob@unnc.edu.cn'),
             (3,'Carol','carol@unnc.edu.cn'),(4,'Dave','dave@unnc.edu.cn'),
             (5,'Eve','eve@unnc.edu.cn'),(6,'Frank','frank@unnc.edu.cn'),
             (7,'Grace','grace@unnc.edu.cn')''',
        '''INSERT INTO Paper VALUES (1,'Query Optimisation'),(2,'Graph Databases'),
             (3,'ER Modelling Patterns'),(4,'SQL Tutoring Systems'),(5,'Index Structures')''',
        '''INSERT INTO Authorship VALUES (1,1),(2,1),(3,2),(4,3),(1,4),(5,5)''',
        '''INSERT INTO Assignment VALUES
             (1,3),(1,5),(1,6),
             (2,1),(2,4),(2,7),
             (3,2),(3,5),(3,7),
             (4,2),(4,3),(4,6),
             (5,1),(5,4),(5,6)''',
        '''INSERT INTO Review VALUES
             (1,1,3,'positive'),(2,1,5,'positive'),(3,1,6,'positive'),
             (4,2,1,'positive'),(5,2,4,'negative'),(6,2,7,'positive'),
             (7,3,2,'positive'),(8,3,5,'positive'),(9,3,7,'positive'),
             (10,4,2,'negative'),(11,4,3,'positive'),(12,4,6,'positive'),
             (13,5,1,'positive'),(14,5,4,'positive'),(15,5,6,'positive')''',
    ])
    sub('checks')
    qerr(con, "INSERT INTO Review VALUES (99,2,1,'positive')",
         'reviewer 1 already reviewed paper 2 (unique assignment/review)')

    hr('2022 Q3(c) accepted papers (all reviews positive)')
    q(con, 'SELECT * FROM Review ORDER BY paperID, reviewerID', 'intermediate: all reviews')
    q(con, '''SELECT p.paperID
              FROM Paper p
              WHERE EXISTS (SELECT 1 FROM Review r WHERE r.paperID = p.paperID)
                AND NOT EXISTS (SELECT 1 FROM Review r
                                WHERE r.paperID = p.paperID AND r.recommendation = 'negative')
              ORDER BY p.paperID''', 'primary answer (NOT EXISTS)')
    q(con, '''SELECT r.paperID
              FROM Review r
              GROUP BY r.paperID
              HAVING SUM(CASE WHEN r.recommendation = 'negative' THEN 1 ELSE 0 END) = 0
              ORDER BY r.paperID''', 'alternative answer (GROUP BY/HAVING)')
    q(con, '''SELECT p.paperID, r.recommendation, COUNT(*) AS n
              FROM Paper p JOIN Review r ON r.paperID = p.paperID
              GROUP BY p.paperID, r.recommendation
              ORDER BY p.paperID, r.recommendation''', 'diagnostic: review tally per paper')

    hr('2022 Q2(c) rounded variant')
    q(con, '''SELECT s.sName, ROUND(AVG(m.mark), 2) AS averageMark,
                     MAX(m.mark) - MIN(m.mark) AS markRange
              FROM Student s JOIN Mark m ON s.sID = m.sID
              GROUP BY s.sID, s.sName
              ORDER BY s.sID''', 'same answer with ROUND(AVG,2)')

    hr('2022 Q3(b) DDL cascade demo')
    q(con, 'SELECT COUNT(*) FROM Authorship WHERE paperID = 1', 'authorships of paper 1 (before)')
    q(con, 'SELECT COUNT(*) FROM Review WHERE paperID = 1', 'reviews of paper 1 (before)')
    q(con, 'DELETE FROM Paper WHERE paperID = 1', 'ON DELETE CASCADE: delete paper 1')
    q(con, 'SELECT COUNT(*) FROM Authorship WHERE paperID = 1', 'authorships of paper 1 (after)')
    q(con, 'SELECT COUNT(*) FROM Review WHERE paperID = 1', 'reviews of paper 1 (after)')

    con.close()


def main():
    print('SQLite library version: %s' % sqlite3.sqlite_version)
    for name, fn in (('2024-25', build_2425), ('2023-24', build_2324), ('2022', build_2022)):
        con = sqlite3.connect(':memory:')
        con.isolation_level = None   # autocommit: a failed INSERT must not roll back the data
        try:
            fn(con)
        except Exception:
            traceback.print_exc()
            FAIL.append('volume ' + name)
        finally:
            con.close()
    print()
    print('#' * 78)
    print('TOTAL successful SQL statements: %d' % OK)
    print('FAILED statements: %d' % len(FAIL))
    for f in FAIL:
        print('  - ' + f)


main()
