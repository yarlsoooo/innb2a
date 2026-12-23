PRAGMA foreign_keys = ON;
DROP TABLE IF EXISTS mov;
DROP TABLE IF EXISTS act;
CREATE TABLE mov(
    mId INT PRIMARY KEY,
    title TEXT,
    price FLOAT,
    year CHAR(6),
    genre VARCHAR(10),
    aid INT,
    FOREIGN KEY (aid) REFERENCES act(aid)
);
CREATE TABLE act(
    aid INT PRIMARY KEY,
    leading_act VARCHAR
);
INSERT INTO act
VALUES(1,'BarryNelson');
INSERT INTO mov
VALUES(1,'Die Hard with a Vengeance',12.24,1999,'Action',1);

SELECT title,year
FROM mov;

SELECT title
FROM mov
WHERE price>10;

SELECT title
FROM mov