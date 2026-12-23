# -*- coding: utf-8 -*-
import sqlite3
c = sqlite3.connect(":memory:")
c.executescript("""
CREATE TABLE Student (sID INTEGER PRIMARY KEY, sName VARCHAR(50), sYear INTEGER);
INSERT INTO Student VALUES (1,'John S',1),(2,'Joe B',2),(3,'Jane D',3),(4,'Jack T',1),(5,'Jess Y',3);
""")
print(c.execute("SELECT sName, sYear FROM Student ORDER BY sYear DESC, sName ASC").fetchall())
