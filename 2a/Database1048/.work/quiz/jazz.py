import sqlite3

c = sqlite3.connect(r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\lab\quiz\quiz.db")
print("jazz total:", c.execute("SELECT COUNT(*) FROM Track t JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz'").fetchone()[0])
print("jazz >5min:", c.execute("SELECT COUNT(*) FROM Track t JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz' AND t.Milliseconds>300000").fetchone()[0])
print("jazz price dist:", c.execute("SELECT t.UnitPrice,COUNT(*) FROM Track t JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz' GROUP BY t.UnitPrice").fetchall())
print("jazz >5min names sample:", c.execute("SELECT t.Name,t.Milliseconds FROM Track t JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz' AND t.Milliseconds>300000 ORDER BY t.Name LIMIT 5").fetchall())
