# Module 2 — SQL Basics

Learn SQL by designing and querying the task management database.

## Database Setup

### Option A — SQL Server (recommended for production learning)

1. Install SQL Server (Developer Edition is free) and SQL Server Management Studio (SSMS).
2. Create a new database called `taskmanager_db`.
3. Open each `.sql` file in SSMS and execute it (F5 or the Execute button).

Connection string for later use with Python (pyodbc):
```
Server=localhost;Database=taskmanager_db;Trusted_Connection=yes;
```

Python connection example:
```python
import pyodbc
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=taskmanager_db;"
    "Trusted_Connection=yes;"
)
```

### Option B — SQLite (easiest for local development)

SQLite is built into Python — no installation needed.

```python
import sqlite3
conn = sqlite3.connect("taskmanager.db")
```

Note: A few SQL Server-specific functions differ in SQLite:
- Use `INTEGER PRIMARY KEY AUTOINCREMENT` instead of `INT IDENTITY(1,1) PRIMARY KEY`
- Use `CURRENT_TIMESTAMP` instead of `GETDATE()`
- SQLite does not enforce `CHECK` constraints as strictly

The solution files use SQL Server syntax. If you use SQLite, make these small adjustments.

## Exercises

Work through the files in order — each one depends on the previous.

| File | Topic | What you build |
|------|-------|----------------|
| `01_schema.sql` | CREATE TABLE, constraints, foreign keys | All four tables |
| `02_insert_data.sql` | INSERT INTO, sample data | Realistic data set |
| `03_select_queries.sql` | SELECT, WHERE, ORDER BY, LIKE, IN | Task query library |
| `04_joins.sql` | INNER JOIN, LEFT JOIN | Multi-table queries |
| `05_aggregations.sql` | COUNT, GROUP BY, HAVING, subqueries | Reporting queries |

## How to Use This Module

1. Open `exercises/01_schema.sql`
2. Read the comments — they explain what each table needs
3. Fill in each TODO
4. Execute the SQL and verify it runs without errors
5. Move to the next file in order

Always compare with `solutions/` after completing each file to see if there are better approaches.

## Tips

- Run `SELECT * FROM table_name;` after each INSERT to verify your data looks correct.
- In SQL Server, use `GO` between statements to separate batches.
- Foreign key constraints enforce referential integrity — you must insert the referenced row first (e.g. insert users before projects that reference them).
- `NULL` means "no value" — use `IS NULL` / `IS NOT NULL` to check for it, not `= NULL`.
