CREATE TABLE movies (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100),
    genre VARCHAR(50),
    release_year INT
);
INSERT INTO movies (title, genre, release_year)
VALUES 
('Leo', 'Action', 2023),
('Vikram', 'Action Thriller', 2022),
('Master', 'Action Drama', 2021),
('96', 'Romance', 2018),
('Soorarai Pottru', 'Drama', 2020),
('Jailer', 'Action Comedy', 2023),
('Kaithi', 'Action Thriller', 2019),
('Love Today', 'Romantic Comedy', 2022),
('Good Night', 'Comedy Drama', 2023),
('Doctor', 'Comedy Thriller', 2021);
DROP TABLE movies;
select * from movies;
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50),
    email VARCHAR(100),
    age INT
);
INSERT INTO users (username, email, age)
VALUES
('Karthik', 'karthik@gmail.com', 23),
('Meena', 'meena@gmail.com', 21),
('Rahul', 'rahul@gmail.com', 24),
('Sneha', 'sneha@gmail.com', 22),
('Vignesh', 'vignesh@gmail.com', 25),
('Divya', 'divya@gmail.com', 20),
('Ajay', 'ajay@gmail.com', 23),
('Nisha', 'nisha@gmail.com', 21),
('Harish', 'harish@gmail.com', 26),
('Pooja', 'pooja@gmail.com', 22);
select * from users;
ALTER TABLE movies
ADD COLUMN user_id INT;
ALTER TABLE movies
ADD CONSTRAINT fk_user
FOREIGN KEY (user_id)
REFERENCES users(id);
UPDATE movies SET user_id = 1 WHERE title = 'Leo';

UPDATE movies SET user_id = 2 WHERE title = 'Vikram';

UPDATE movies SET user_id = 3 WHERE title = 'Master';

UPDATE movies SET user_id = 1 WHERE title = 'Jailer';

UPDATE movies SET user_id = 2 WHERE title = 'Kaithi';
