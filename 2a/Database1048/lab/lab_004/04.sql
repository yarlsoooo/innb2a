PRAGMA foreign_keys = ON;
CREATE TABLE mov(
    mov_id CHAR(5) PRIMARY KEY,
    price FLOAT,
    title VARCHAR (50),
    year CHAR(5),
    genre VARCHAR(50),
    act_id CHAR(5),
    FOREIGN KEY (act_id) REFERENCES act (act_id)

);
CREATE TABLE act(
    act_id INT PRIMARY KEY,
    name VARCHAR(100),
    FOREIGN KEY (act_id) references act(act_id)
);

INSERT INTO act (act_id, name)
VALUES (1, 'Barry Nelson'),
(2, 'Arethan Franklin'),
(3, 'Bullet Prakash'),
(4, 'Daniel Craig'),
(5, 'James Bond'),
(6, 'Jonny Walker'),
(7, 'Laura Dern'),
(8, 'Ryan Reynolds');

INSERT INTO mov (mov_id, title, price, year, genre, act_id)
VALUES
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
