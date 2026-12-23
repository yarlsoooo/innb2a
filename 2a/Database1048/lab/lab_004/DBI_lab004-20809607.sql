-- Name: Lirui Sun
-- Student ID: 20809607
-- Email:scyls4@nottingham.edu.cn
-- Module: COMP1048 Databases and Interfaces
-- Lab 004: SQL CREATE, INSERT and SELECT
-- Date:2026/10/26

PRAGMA foreign_keys = ON;
DROP TABLE IF EXISTS FILMS;
DROP TABLE IF EXISTS actors;
CREATE TABLE IF NOT EXISTS FILMS (
    movie_id INTEGER PRIMARY KEY,
    price NUMERIC CHECK (price >= 0),
    title VARCHAR NOT NULL,
    year VARCHAR,
    genre VARCHAR,
    actor_id INTEGER,
    FOREIGN KEY (actor_id) REFERENCES actors (actor_id)
);

CREATE TABLE IF NOT EXISTS actors (
    actor_id VARCHAR PRIMARY KEY,
    name VARCHAR

);

INSERT INTO actors (actor_id, name)
VALUES (1, 'Barry Nelson'),
(2, 'Arethan Franklin'),
(3, 'Bullet Prakash'),
(4, 'Daniel Craig'),
(5, 'James Bond'),
(6, 'Jonny Walker'),
(7, 'Laura Dern'),
(8, 'Ryan Reynolds');
/*
title	price	year	genre	leading_actor
Die Hard with a Vengeance	12.24	1999	Action	Barry Nelson
Black Snake Moan	9.99	2007	Adventure	Barry Nelson
Snakes on a Plane	9.99	2011	Comedy	Arethan Franklin
Freeway of Love	9.99	2018	Drama	Bullet Prakash
I knew you were waiting for me	12.25	1997	Comedy	Daniel Craig
The Black Panther	10.99	2018	Action	James Bond
The Jungle Book	9.99	2015	Adventure	Jonny Walker
Infinity War	8.5	1975	Horror	Laura Dern
Coming to Europe	12.99	2001	Adventure	Laura Dern
The Midnight	10.99	2019	Drama	Ryan Reynolds

*/
INSERT INTO FILMS (movie_id, title, price, year, genre, actor_id) VALUES
(1,  'Die Hard with a Vengeance',    12.24, 1999, 'Action',    1),
(2,  'Black Snake Moan',              9.99, 2007, 'Adventure', 1),
(3,  'Snakes on a Plane',             9.99, 2011, 'Comedy',    2),
(4,  'Freeway of Love',               9.99, 2018, 'Drama',     3),
(5,  'I knew you were waiting for me',12.25, 1997, 'Comedy',    4),
(6,  'The Black Panther',            10.99, 2018, 'Action',    5),
(7,  'The Jungle Book',               9.99, 2015, 'Adventure', 6),
(8,  'Infinity War',                  8.50, 1975, 'Horror',    7),
(9,  'Coming to Europe',             12.99, 2001, 'Adventure', 7),
(10, 'The Midnight',                 10.99, 2019, 'Drama',     8);

SELECT title, year 
FROM FILMS;

SELECT title 
FROM FILMS WHERE price > 10;

SELECT title
FROM FILMS
WHERE price <= 9.99
AND genre = 'Adventure';

SELECT title, genre 
FROM FILMS 
WHERE genre in ('Action', 'Comedy');

SELECT DISTINCT name 
FROM actors ORDER BY name DESC;