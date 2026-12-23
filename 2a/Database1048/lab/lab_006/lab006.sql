--1
SELECT movYear AS year,
    movTitle AS movie_title,
    Actor.actName AS leading_actor
FROM Movie
LEFT JOIN Actor ON
    Actor.actId = Movie.actId
ORDER BY year ASC,movie_title ASC;
--2
SELECT region, SUM(movSales) AS total_sales
FROM Movie
JOIN MovieSales ON MovieSales.movId=Movie.movId
GROUP BY region 
ORDER BY total_sales;
--3
SELECT movTitle AS movie_title, region, movSales AS sales
FROM Movie
RIGHT JOIN MovieSales ON MovieSales.movId= Movie.movId
ORDER BY movie_title;
--4
SELECT movTitle AS movie_title,movSales AS sales
FROM Movie
LEFT JOIN MovieSales ON MovieSales.movId= Movie.movId
ORDER BY sales DESC;
--5
SELECT actName AS actor_name,movSales AS sales-- Get a list of tables and views in the current database
FROM Movie
RIGHT JOIN MovieSales
ON MovieSales.movId= Movie.movId

