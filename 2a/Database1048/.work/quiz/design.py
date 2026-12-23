import io
import sqlite3
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
c = sqlite3.connect(r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\lab\quiz\quiz.db")


def run(label, sql):
    try:
        rows = c.execute(sql).fetchall()
        print(f"\n### {label}: {len(rows)} rows")
        for r in rows[:5]:
            print("   ", r)
    except Exception as e:
        print(f"\n### {label}: ERROR {e}")


run("Q1 jazz 0.99", "SELECT t.Name AS TrackName, t.UnitPrice FROM Track t JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz' AND t.UnitPrice=0.99 ORDER BY t.Name")
run("Q2 top5 genres", "SELECT g.Name AS GenreName, COUNT(*) AS TrackCount FROM Track t JOIN Genre g ON t.GenreId=g.GenreId GROUP BY g.GenreId ORDER BY TrackCount DESC LIMIT 5")
run("Q3 albums avg>5min", "SELECT a.Title AS AlbumTitle, AVG(t.Milliseconds) AS AverageMilliseconds FROM Album a JOIN Track t ON a.AlbumId=t.AlbumId GROUP BY a.AlbumId HAVING AVG(t.Milliseconds)>300000 ORDER BY AverageMilliseconds DESC")
run("Q4 no invoice", "SELECT c.CustomerId, c.FirstName, c.LastName FROM Customer c LEFT JOIN Invoice i ON c.CustomerId=i.CustomerId WHERE i.InvoiceId IS NULL")
run("Q5 top10 spend", "SELECT c.FirstName, c.LastName, ROUND(SUM(i.Total),2) AS TotalSpent FROM Customer c JOIN Invoice i ON c.CustomerId=i.CustomerId GROUP BY c.CustomerId ORDER BY TotalSpent DESC LIMIT 10")
run("Q6 manager", "SELECT e.FirstName||' '||e.LastName AS EmployeeName, m.FirstName||' '||m.LastName AS ManagerName FROM Employee e LEFT JOIN Employee m ON e.ReportsTo=m.EmployeeId ORDER BY e.EmployeeId")
run("Q7 jazz buyers", "SELECT DISTINCT c.FirstName, c.LastName FROM Customer c WHERE EXISTS (SELECT 1 FROM Invoice i JOIN InvoiceLine il ON i.InvoiceId=il.InvoiceId JOIN Track t ON il.TrackId=t.TrackId JOIN Genre g ON t.GenreId=g.GenreId WHERE i.CustomerId=c.CustomerId AND g.Name='Jazz') ORDER BY c.LastName")
run("Q8 artists no album count", "SELECT COUNT(*) AS ArtistCount FROM Artist a WHERE NOT EXISTS (SELECT 1 FROM Album al WHERE al.ArtistId=a.ArtistId)")
run("Q9 playlists with track", "SELECT p.Name AS PlaylistName FROM Playlist p JOIN PlaylistTrack pt ON p.PlaylistId=pt.PlaylistId JOIN Track t ON pt.TrackId=t.TrackId WHERE t.Name='Balls to the Wall' ORDER BY p.Name")
run("Q10 year stats", "SELECT strftime('%Y', i.InvoiceDate) AS InvoiceYear, COUNT(*) AS InvoiceCount, ROUND(SUM(i.Total),2) AS TotalRevenue FROM Invoice i GROUP BY InvoiceYear ORDER BY InvoiceYear")
run("Q11 customers >3 invoices", "SELECT c.FirstName, c.LastName, COUNT(*) AS InvoiceCount FROM Customer c JOIN Invoice i ON c.CustomerId=i.CustomerId GROUP BY c.CustomerId HAVING COUNT(*)>3 ORDER BY InvoiceCount DESC")
run("Q12 rep with zero", "SELECT e.FirstName||' '||e.LastName AS EmployeeName, COUNT(c.CustomerId) AS CustomerCount FROM Employee e LEFT JOIN Customer c ON e.EmployeeId=c.SupportRepId GROUP BY e.EmployeeId HAVING COUNT(c.CustomerId)=0")
run("Q13 never purchased", "SELECT COUNT(*) AS TrackCount FROM Track t WHERE NOT EXISTS (SELECT 1 FROM InvoiceLine il WHERE il.TrackId=t.TrackId)")
run("Q14 tracks in playlist count", "SELECT p.Name AS PlaylistName, COUNT(*) AS TrackCount FROM Playlist p JOIN PlaylistTrack pt ON p.PlaylistId=pt.PlaylistId GROUP BY p.PlaylistId ORDER BY TrackCount DESC")
run("Q15 invoices 2013", "SELECT i.InvoiceId, i.InvoiceDate, i.Total FROM Invoice i WHERE i.InvoiceDate >= '2013-01-01' AND i.InvoiceDate < '2014-01-01' ORDER BY i.InvoiceDate")
run("Q16 longest tracks per album", "SELECT a.Title AS AlbumTitle, t.Name AS TrackName, t.Milliseconds FROM Album a JOIN Track t ON a.AlbumId=t.AlbumId WHERE t.Milliseconds=(SELECT MAX(t2.Milliseconds) FROM Track t2 WHERE t2.AlbumId=a.AlbumId) ORDER BY t.Milliseconds DESC LIMIT 10")
