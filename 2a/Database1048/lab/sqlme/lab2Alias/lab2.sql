SELECT movTitle AS Movie_Title, movGenre AS Genre, movYear AS Year_of_Release
FROM Movie
ORDER BY Year_of_Release;

SELECT movTitle AS Movie_Title, movYear AS Year_of_Release
FROM Movie
WHERE (movGenre ='Comedy' OR movGenre ='Drama') AND movYear>=2000;
--4
SELECT AVG(movPrice) AS Average_Price
FROM Movie;

--5
SELECT movGenre AS Genre, ROUND(AVG(movPrice),2) AS Average_Price
FROM Movie
GROUP BY movGenre;

--6
SELECT movGenre AS Genre, COUNT(movId) AS Number_of_Movie
FROM Movie
GROUP BY movGenre
ORDER BY Number_of_Movie DESC;

--7
SELECT movTitle AS Movie_Title, movGenre AS Genre
FROM Movie
WHERE Genre IN(
    SELECT movGenre 
    FROM Movie
    GROUP BY movGenre
    HAVING COUNT(movId)>2
);
--8
SELECT movTitle AS Movie_Title,movGenre AS Genre
FROM Movie
WHERE Genre IN(
    SELECT movGenre
    FROM Movie
    WHERE actId IN (
        SELECT actId 
        FROM Actor
        WHERE actName ='Barry Nelson'
    )
);

--9
SELECT movTitle || '(' ||movGenre||')' ||'-'||movYear AS Headline
FROM Movie
ORDER BY Headline DESC;

--10
SELECT movGenre AS Genre, SUM(movPrice) AS Total_Price
FROM Movie
GROUP BY Genre
UNION
SELECT 'Total' AS Genre,SUM(movPrice) AS Total_Price
FROM Movie;