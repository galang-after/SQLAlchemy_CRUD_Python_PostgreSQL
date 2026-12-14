# Person Management

A simple CRUD project using Python, SQLAlchemy Core, and PostgreSQL.

## Features

- Retrieve all person records.
- Retrieve person data by ID.
- Insert new person data.
- Update existing person data.
- Delete person data by ID.

## Database Structure

**Table: `person`**

| Column | Data Type | Constraint |
|---|---|---|
| id | SERIAL | PRIMARY KEY |
| full_name | VARCHAR(100) | NOT NULL |
| birth_date | DATE | NULL |
| email | VARCHAR(100) | UNIQUE, NOT NULL |
| address | TEXT | NULL |

## Technologies

- Python
- Psycopg 2
- SQLAlchemy Core
- PostgreSQL

## Project Structure

```text
person-management/
├── sqlalchemy_core_crud.py
├── postgresql_database.sql
└── README.md
```

## Purpose

This project was created as a learning exercise to practice database operations using SQLAlchemy Core and PostgreSQL.