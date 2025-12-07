# Mini DBMS Query Simulator (Python)

A tiny educational DBMS built in Python to demonstrate basic database concepts like
schema, instance, query processing and simple storage.

## Features

- `CREATE TABLE table_name (col1, col2, ...)`
- `INSERT INTO table_name VALUES (v1, v2, ...)`
- `SELECT * FROM table_name`
- `SELECT col1, col2 FROM table_name`
- `SELECT * FROM table_name WHERE col = value`
- `DESCRIBE table_name`
- `SHOW TABLES`

Tables are stored as JSON files in the `db/` folder, acting like a very small storage engine.

## How to Run

```bash
cd MiniDBMS
python main.py
```

Then try:

```sql
CREATE TABLE students (id, name, cgpa);
INSERT INTO students VALUES (1, 'Yash', 8.5);
INSERT INTO students VALUES (2, 'Parth', 8.0);
INSERT INTO students VALUES (3, 'Debo', 7.5);
INSERT INTO students VALUES (4, 'Tanveer', 9.1);

SELECT * FROM students;
SELECT name, cgpa FROM students WHERE cgpa = 9.1;
DESCRIBE students;
SHOW TABLES;
```

## DBMS Concepts Covered

- **Schema vs Instance**  
  - Schema = column list in `CREATE TABLE`
  - Instance = rows inserted via `INSERT`

- **Data Dictionary**  
  - `SHOW TABLES` and `DESCRIBE` act like a tiny system catalog.

- **Query Processing**  
  - Simple parsing of SQL-like commands in `main.py` → DB Engine.

- **Storage**  
  - Tables are saved as JSON files in `db/`, simulating real DBMS storage.