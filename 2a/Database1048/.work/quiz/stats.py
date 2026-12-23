import io
import sqlite3
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
c = sqlite3.connect(r"C:\Users\SLR\Desktop\slr\innb\2a\Database1048\lab\quiz\quiz.db")


def q(s):
    return c.execute(s).fetchall()


print("genres by tracks:", q("SELECT g.Name,COUNT(*) n FROM Genre g JOIN Track t ON g.GenreId=t.GenreId GROUP BY g.GenreId ORDER BY n DESC LIMIT 5"))
print("distinct composers:", q("SELECT COUNT(DISTINCT Composer) FROM Track")[0][0])
print("top composers:", q("SELECT Composer,COUNT(*) FROM Track WHERE Composer IS NOT NULL GROUP BY Composer ORDER BY 2 DESC LIMIT 5"))
print("employee titles:", q("SELECT DISTINCT Title FROM Employee"))
print("playlists:", q("SELECT Name FROM Playlist"))
print("top spend:", q("SELECT c.FirstName,c.LastName,ROUND(SUM(i.Total),2) s FROM Customer c JOIN Invoice i ON c.CustomerId=i.CustomerId GROUP BY c.CustomerId ORDER BY s DESC LIMIT 3"))
print("invoice years:", q("SELECT strftime('%Y',InvoiceDate) y,COUNT(*),ROUND(SUM(Total),2) FROM Invoice GROUP BY y"))
print("albums by tracks:", q("SELECT a.Title,COUNT(*) n FROM Album a JOIN Track t ON a.AlbumId=t.AlbumId GROUP BY a.AlbumId ORDER BY n DESC LIMIT 3"))
print("tracks never purchased:", q("SELECT COUNT(*) FROM Track WHERE TrackId NOT IN (SELECT TrackId FROM InvoiceLine)")[0][0])
print("customers bought jazz:", q("SELECT COUNT(DISTINCT i.CustomerId) FROM Invoice i JOIN InvoiceLine il ON i.InvoiceId=il.InvoiceId JOIN Track t ON il.TrackId=t.TrackId JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz'"))
print("support reps:", q("SELECT e.EmployeeId,e.FirstName,e.LastName,COUNT(c.CustomerId) FROM Employee e LEFT JOIN Customer c ON e.EmployeeId=c.SupportRepId GROUP BY e.EmployeeId"))
print("usa customers:", q("SELECT COUNT(*) FROM Customer WHERE Country='USA'"))
print("top jazz buyers:", q("SELECT c.FirstName,c.LastName,SUM(il.Quantity) q FROM Customer c JOIN Invoice i ON c.CustomerId=i.CustomerId JOIN InvoiceLine il ON i.InvoiceId=il.InvoiceId JOIN Track t ON il.TrackId=t.TrackId JOIN Genre g ON t.GenreId=g.GenreId WHERE g.Name='Jazz' GROUP BY c.CustomerId ORDER BY q DESC LIMIT 3"))
print("tracks > 5 min:", q("SELECT COUNT(*) FROM Track WHERE Milliseconds > 300000")[0][0])
print("top artists by albums:", q("SELECT ar.Name,COUNT(*) n FROM Artist ar JOIN Album al ON ar.ArtistId=al.ArtistId GROUP BY ar.ArtistId ORDER BY n DESC LIMIT 3"))
print("customers no invoice:", q("SELECT CustomerId,FirstName,LastName FROM Customer WHERE CustomerId NOT IN (SELECT CustomerId FROM Invoice)"))
print("invoices before 2010:", q("SELECT COUNT(*) FROM Invoice WHERE InvoiceDate < '2010-01-01'"))
print("customers with >3 invoices:", q("SELECT COUNT(*) FROM (SELECT CustomerId FROM Invoice GROUP BY CustomerId HAVING COUNT(*)>3)"))
print("playlist 'Music' track count:", q("SELECT p.Name,COUNT(*) FROM Playlist p JOIN PlaylistTrack pt ON p.PlaylistId=pt.PlaylistId GROUP BY p.PlaylistId ORDER BY 2 DESC LIMIT 3"))
print("tracks with Name LIKE '%Love%':", q("SELECT COUNT(*) FROM Track WHERE Name LIKE '%Love%'")[0][0])
print("invoices 2013:", q("SELECT COUNT(*) FROM Invoice WHERE InvoiceDate LIKE '2013%'")[0][0])
print("customers per country top:", q("SELECT Country,COUNT(*) FROM Customer GROUP BY Country ORDER BY 2 DESC LIMIT 3"))
print("avg track ms:", q("SELECT ROUND(AVG(Milliseconds)) FROM Track")[0][0])
print("albums with >=20 tracks:", q("SELECT COUNT(*) FROM (SELECT AlbumId FROM Track GROUP BY AlbumId HAVING COUNT(*)>=20)")[0][0])
