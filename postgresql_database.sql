-- PERSON DATABASE
-- 1. Create database
CREATE DATABASE person_db;


-- 2. Create person table
CREATE TABLE person (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    birth_date DATE,
    email VARCHAR(100) UNIQUE NOT NULL,
    address TEXT
);


-- 3. Insert sample records
INSERT INTO person (full_name, birth_date, email, address)
VALUES
    ('Liam Carter', '1984-12-25', 'liam@example.com', 'New York'),
    ('Olivia Bennet', '1987-08-15', 'olivia@example.com', 'London'),
    ('Noah Mitchell', '1981-06-24', 'noah@example.com', 'San Francisco'),
    ('Emma Wilson', '1990-04-12', 'emma@example.com', 'Boston'),
    ('James Anderson', '1985-09-30', 'james@example.com', 'Toronto'),
    ('Sophia Martinez', '1993-02-18', 'sophia@example.com', 'Madrid'),
    ('William Thomas', '1988-11-07', 'william@example.com', 'Sydney'),
    ('Ava Robinson', '1995-07-21', 'ava@example.com', 'Chicago'),
    ('Benjamin Lewis', '1982-05-14', 'benjamin@example.com', 'Berlin'),
    ('Isabella Walker', '1992-12-03', 'isabella@example.com', 'Melbourne');


-- 4. Retrieve all person records
SELECT * FROM person;

-- 5. Retrieve a person by ID
SELECT *
FROM person
WHERE id = 1;

-- 6. Update person information
UPDATE person
SET address = 'Washington'
WHERE id = 1;

-- 7. Delete a person by ID
DELETE FROM person
WHERE id = 10;
