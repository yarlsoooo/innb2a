import io
import re
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

SRC = Path(r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\lab\quiz\quiz.db")
E = Path(r"E:\obsidian\innb2a\SQL")

QUERIES = {
    "Q1": ("SELECT t.Name AS TrackName, t.UnitPrice FROM Track t JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz' AND t.UnitPrice=0.99 ORDER BY t.Name", 130),
    "Q2": ("SELECT g.Name AS GenreName, COUNT(*) AS TrackCount FROM Track t JOIN Genre g ON t.GenreId=g.GenreId GROUP BY g.GenreId ORDER BY TrackCount DESC, GenreName ASC LIMIT 5", 5),
    "Q3": ("SELECT a.Title AS AlbumTitle, AVG(t.Milliseconds) AS AverageMilliseconds FROM Album a JOIN Track t ON a.AlbumId=t.AlbumId GROUP BY a.AlbumId HAVING AVG(t.Milliseconds)>300000 ORDER BY AverageMilliseconds DESC", 123),
    "Q4": ("SELECT c.CustomerId, c.FirstName, c.LastName FROM Customer c LEFT JOIN Invoice i ON c.CustomerId=i.CustomerId WHERE i.InvoiceId IS NULL ORDER BY c.CustomerId", 1),
    "Q5": ("SELECT c.FirstName, c.LastName, ROUND(SUM(i.Total),2) AS TotalSpent FROM Customer c JOIN Invoice i ON c.CustomerId=i.CustomerId GROUP BY c.CustomerId ORDER BY TotalSpent DESC, c.LastName ASC LIMIT 10", 10),
    "Q6": ("SELECT e.FirstName||' '||e.LastName AS EmployeeName, m.FirstName||' '||m.LastName AS ManagerName FROM Employee e LEFT JOIN Employee m ON e.ReportsTo=m.EmployeeId ORDER BY e.EmployeeId", 8),
    "Q7": ("SELECT DISTINCT c.FirstName, c.LastName FROM Customer c WHERE EXISTS (SELECT 1 FROM Invoice i JOIN InvoiceLine il ON i.InvoiceId=il.InvoiceId JOIN Track t ON il.TrackId=t.TrackId JOIN Genre g ON t.GenreId=g.GenreId WHERE i.CustomerId=c.CustomerId AND g.Name='Jazz') ORDER BY c.LastName ASC, c.FirstName ASC", 32),
    "Q8": ("SELECT COUNT(*) AS ArtistCount FROM Artist a WHERE NOT EXISTS (SELECT 1 FROM Album al WHERE al.ArtistId=a.ArtistId)", 1),
    "Q9": ("SELECT DISTINCT t.Name AS TrackName FROM Playlist p JOIN PlaylistTrack pt ON p.PlaylistId=pt.PlaylistId JOIN Track t ON pt.TrackId=t.TrackId WHERE p.Name='Heavy Metal Classic' AND t.Milliseconds>300000 ORDER BY t.Name", None),
    "Q10": ("SELECT strftime('%Y', i.InvoiceDate) AS InvoiceYear, COUNT(*) AS InvoiceCount, ROUND(SUM(i.Total),2) AS TotalRevenue FROM Invoice i GROUP BY InvoiceYear ORDER BY InvoiceYear", 5),
    "Q11": ("SELECT COUNT(*) AS TrackCount FROM Track t WHERE NOT EXISTS (SELECT 1 FROM InvoiceLine il WHERE il.TrackId=t.TrackId)", 1),
    "Q12": ("SELECT e.FirstName||' '||e.LastName AS EmployeeName, COUNT(c.CustomerId) AS CustomerCount FROM Employee e LEFT JOIN Customer c ON e.EmployeeId=c.SupportRepId GROUP BY e.EmployeeId HAVING COUNT(c.CustomerId)=0 ORDER BY EmployeeName", 5),
    "Q13": ("SELECT i.InvoiceId, i.InvoiceDate, i.Total FROM Invoice i WHERE i.InvoiceDate >= '2013-01-01' AND i.InvoiceDate < '2013-02-01' ORDER BY i.InvoiceDate ASC, i.InvoiceId ASC", None),
    "Q14": ("SELECT COUNT(*) AS TrackCount FROM Track WHERE Composer IS NULL", 1),
    "Q15": ("SELECT a.Title AS AlbumTitle, COUNT(*) AS TrackCount FROM Album a JOIN Track t ON a.AlbumId=t.AlbumId GROUP BY a.AlbumId HAVING COUNT(*)>=20 ORDER BY TrackCount DESC, AlbumTitle ASC", 22),
    "Q16": ("SELECT Name AS TrackName, Milliseconds FROM Track WHERE Milliseconds > (SELECT AVG(Milliseconds) FROM Track) ORDER BY Milliseconds DESC", None),
    "Q17": ("SELECT DISTINCT c.FirstName, c.LastName FROM Customer c WHERE EXISTS (SELECT 1 FROM Invoice i JOIN InvoiceLine il ON i.InvoiceId=il.InvoiceId JOIN Track t ON il.TrackId=t.TrackId JOIN Genre g ON t.GenreId=g.GenreId WHERE i.CustomerId=c.CustomerId AND g.Name='Rock') AND NOT EXISTS (SELECT 1 FROM Invoice i JOIN InvoiceLine il ON i.InvoiceId=il.InvoiceId JOIN Track t ON il.TrackId=t.TrackId JOIN Genre g ON t.GenreId=g.GenreId WHERE i.CustomerId=c.CustomerId AND g.Name='Jazz') ORDER BY c.LastName ASC, c.FirstName ASC", None),
    "Q18": ("SELECT g.Name AS GenreName, COUNT(*) AS TrackCount, ROUND(AVG(t.UnitPrice),2) AS AveragePrice FROM Genre g JOIN Track t ON g.GenreId=t.GenreId GROUP BY g.GenreId HAVING COUNT(*)>100 ORDER BY TrackCount DESC", None),
    "Q19": ("SELECT DISTINCT p.Name AS PlaylistName FROM Playlist p JOIN PlaylistTrack pt ON p.PlaylistId=pt.PlaylistId JOIN Track t ON pt.TrackId=t.TrackId WHERE t.Name='Balls to the Wall' ORDER BY PlaylistName", 3),
}

con = sqlite3.connect(SRC)
print("=== query validation (expected rows where known) ===")
for k, (sql, exp) in QUERIES.items():
    try:
        rows = con.execute(sql).fetchall()
        flag = "" if exp is None else ("OK" if len(rows) == exp else f"MISMATCH exp={exp}")
        print(f"{k:4s} rows={len(rows):4d} {flag}")
    except Exception as e:
        print(f"{k:4s} ERROR {e}")

# Q20 UPDATE on a copy only
tmp = Path(tempfile.gettempdir()) / "quiz_copy_for_check.db"
shutil.copy2(SRC, tmp)
c2 = sqlite3.connect(tmp)
before = c2.execute("SELECT SUM(UnitPrice) FROM Track JOIN Genre USING(GenreId) WHERE Genre.Name='Jazz'").fetchone()[0]
c2.execute("UPDATE Track SET UnitPrice = ROUND(UnitPrice*1.1, 2) WHERE GenreId = (SELECT GenreId FROM Genre WHERE Name='Jazz')")
after = c2.execute("SELECT SUM(UnitPrice) FROM Track JOIN Genre USING(GenreId) WHERE Genre.Name='Jazz'").fetchone()[0]
print(f"Q20 update on copy: jazz price sum {before:.2f} -> {after:.2f}")
c2.close()
tmp.unlink(missing_ok=True)

# original untouched?
print("original jazz sum unchanged:", round(con.execute("SELECT SUM(UnitPrice) FROM Track JOIN Genre USING(GenreId) WHERE Genre.Name='Jazz'").fetchone()[0], 2))

# ---- wikilink anchor check for moc.md ----
print("\n=== moc.md wikilink anchors ===")
moc = (E / "moc.md").read_text(encoding="utf-8")
targets = {}
for name in ["point.md", "exam.md", "definition.md"]:
    t = (E / "Definition" / name).read_text(encoding="utf-8")
    targets[name] = {m.group(2).strip() for m in re.finditer(r"^(#{1,4})\s+(.*)$", t, re.M)}
for m in re.finditer(r"\[\[([^\[\]]+?)\]\]", moc):
    inner = m.group(1).split("|")[0]
    if "#" in inner:
        fn, anc = inner.split("#", 1)
        fn = fn.strip() + ".md"
        print(("OK  " if anc.strip() in targets.get(fn, set()) else "BAD ") + inner)
    else:
        fn = inner.strip() + ".md"
        print(("OK  " if fn in targets else "BAD ") + inner)
