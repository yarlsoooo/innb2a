# -*- coding: utf-8 -*-
import sqlite3
c = sqlite3.connect(":memory:")
c.executescript("""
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
print("5 rows:", c.execute("SELECT * FROM Student").fetchall())
c.execute("INSERT INTO Student (sID, sName, sAddress, sYear) VALUES (6,'Alex K','6 Pine St',2)")
print("sID=6:", c.execute("SELECT * FROM Student WHERE sID = 6").fetchall())
print("count:", c.execute("SELECT COUNT(*) FROM Student").fetchone())
