SELECT movYear AS year,
    movTitle AS movie_title, 
    actName AS leading_actor
FROM Movie
LEFT JOIN Actor ON
    Actor.actId=Movie.actId
ORDER BY year ASC, movTitle ASC;

--2 
SELECT region, SUM(movSale) AS total_sales
FROM MovieSales
GROUP BY region
ORDER BY region;

--3
SELECT movTitle AS movie_title,region,movSales AS sales
FROM Movie
LEFT JOIN MovieSales
ON Movie.movId=MovieSales.movId
ORDER BY movTitle;

--4
SELECT movTitle AS movie_title, SUM(movSales) AS sales
FROM Movie
LEFT JOIN MovieSales
ON Movie.movId=MovieSales.movId
GROUP BY region
ORDER BY movSales DESC;

--5
SELECT actName AS actor_name, SUM(movSales) AS sales
FROM Actor A
LEFT JOIN Movie M
ON A.actId=M.actId
LEFT JOIN MovieSales MS
ON M.movId=MS.movId
GROUP BY region
ORDER BY movSales DESC;

--6

--7
SELECT movYear AS year, movTitle AS movie_title, ROUND(SUM(movSales)*movPrice,2)
FROM Movie M 
JOIN MovieSales MS
ON MS.movId=M.movId
GROUP BY M.movId
ORDER BY movYear, movTitle;

--8


SELECT region, actName AS actor_name,AVG(movSales) AS average_sales
FROM Actor A
INNER JOIN Movie M
ON M.actId=A.actId
INNER JOIN MovieSales MS
ON MS.movId=M.movId
GROUP BY region, M.actId
HAVING AVG(movSales)=(
    SELECT MAX(avg_sales)
    FROM(
        SELECT AVG(MS2.movSales) AS avg_sales
        FROM Movie M2
        INNER JOIN MovieSales MS2 ON 
        MS2.movId=M2.movId
        WHERE MS2.region=MS.region
        GROUP BY M2.actId
    )
)
ORDER BY region;

