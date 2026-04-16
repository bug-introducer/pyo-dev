# Learning Path — Python to Django via Task Manager

Follow this guide in order. Each step builds on the previous one. Estimated total time: 10-14 days of focused practice.

---

## Step 1 — Python Basics (~2-3 days)

**Folder:** `01_python_basics/exercises/`

### What you will learn

- Variables, data types, type conversion
- Lists, dictionaries, list comprehensions
- Functions, default arguments, *args, **kwargs
- Object-Oriented Programming: classes, `__init__`, methods, inheritance
- Error handling: try/except, custom exceptions

### What you will build

A set of Python classes and functions that model a basic task manager:
- `Task`, `User`, `Project` classes with full OOP
- A `TaskManager` that stores and filters tasks
- Custom exceptions like `TaskNotFoundError`

### How to work through it

1. Open `exercises/01_variables_and_types.py`
2. Read the LEARN comment at the top
3. Fill in each TODO (the HINT below each TODO guides you)
4. Run the file: `python 01_variables_and_types.py`
5. Fix errors, re-run until all output looks correct
6. Move to the next exercise file
7. Only open `solutions/` after you have made a genuine attempt

### Exercises

| File | Concepts | Key Tasks |
|------|----------|-----------|
| `01_variables_and_types.py` | Variables, types, f-strings | Create task variables, format strings |
| `02_lists_and_dicts.py` | Lists, dicts, comprehensions | Build task lists, filter by status |
| `03_functions.py` | Functions, args, kwargs | Write `create_task()`, `filter_tasks()` |
| `04_classes_and_oop.py` | Classes, inheritance, OOP | Build `Task`, `User`, `Project` classes |
| `05_error_handling.py` | try/except, custom exceptions | Handle invalid status, missing tasks |

---

## Step 2 — SQL Basics (~1-2 days)

**Folder:** `02_sql_basics/exercises/`

### What you will learn

- Designing relational database schemas with primary and foreign keys
- Inserting sample data
- Writing SELECT queries with WHERE, ORDER BY, LIKE, IN
- Joining tables with INNER JOIN and LEFT JOIN
- Aggregating data with COUNT, GROUP BY, HAVING

### What you will build

The complete database for the task management system:
- Four tables: `users`, `projects`, `tasks`, `comments`
- Sample data with realistic tasks and users
- A library of useful queries you can reference later

### How to work through it

1. Connect to SQL Server (or SQLite — see `02_sql_basics/README.md`)
2. Open `exercises/01_schema.sql` and create the tables
3. Work through each file in order — data must exist before you can query it
4. Run each completed query and verify the results make sense
5. Compare with `solutions/` to see alternative approaches

### Exercises

| File | Concepts | Key Tasks |
|------|----------|-----------|
| `01_schema.sql` | CREATE TABLE, constraints, FKs | Design all four tables |
| `02_insert_data.sql` | INSERT INTO, sample data | Add users, projects, tasks, comments |
| `03_select_queries.sql` | SELECT, WHERE, ORDER BY, LIKE | Query tasks by status, user, priority |
| `04_joins.sql` | INNER JOIN, LEFT JOIN | Get tasks with assignee names |
| `05_aggregations.sql` | COUNT, GROUP BY, HAVING | Task counts per project, per status |

---

## Step 3 — Flask API (~3-4 days)

**Folder:** `03_flask_api/`

### What you will learn

- What Flask is and how it compares to Django
- The Flask app factory pattern
- Blueprints for organizing routes
- Building REST API endpoints (GET, POST, PUT, DELETE)
- JWT authentication (register, login, protected routes)
- Connecting to a database with pyodbc
- Writing API tests with pytest and pytest-flask

### What you will build

A fully functional REST API with:
- User registration and login with JWT tokens
- CRUD endpoints for Projects and Tasks
- Comment creation on tasks
- Input validation and error responses

### How to work through it

1. `pip install -r requirements.txt`
2. Read `README.md` to understand the endpoint structure
3. Start with `app.py` — register the blueprints (TODO 1-3)
4. Work through `routes/auth.py` first (registration and login)
5. Then `routes/projects.py` (follow the GET / example to build the rest)
6. Then `routes/tasks.py` (full CRUD + comments)
7. Run tests as you go: `pytest tests/`

### Key Files

| File | Role |
|------|------|
| `app.py` | App factory, DB connection helper |
| `config.py` | Configuration via environment variables |
| `models/` | Python classes representing database rows |
| `routes/auth.py` | Register and login endpoints |
| `routes/projects.py` | Project CRUD |
| `routes/tasks.py` | Task CRUD + comments |
| `utils/validators.py` | Reusable validation helpers |
| `tests/` | pytest test suite |

---

## Step 4 — Django App (~4-5 days)

**Folder:** `04_django_app/`

### What you will learn

- Django's MTV (Model-Template-View) architecture
- Django ORM — defining models, running migrations
- Django REST Framework (DRF): serializers, APIView, ModelViewSet
- Router-based URL configuration
- JWT authentication with simplejwt
- Django's test framework

### What you will build

The same task management system, but built the Django way:
- Proper Django models with migrations
- DRF serializers for data validation and transformation
- ViewSets that handle all CRUD operations
- Custom actions (e.g., task status transitions, adding comments)
- A test suite using Django's TestCase

### How to work through it

1. `pip install -r requirements.txt`
2. `python manage.py migrate` (creates SQLite database by default)
3. Read the LEARN comments at the top of each file — they explain the Django pattern
4. Start with `users/models.py` and `users/serializers.py`
5. Then `users/views.py` and `users/urls.py`
6. Repeat for `projects/` and `tasks/`
7. Run tests: `pytest` or `python manage.py test`

### How Django Differs from Flask

| Concept | Flask | Django |
|---------|-------|--------|
| Size | Microframework — you add what you need | Batteries-included — everything is built in |
| ORM | Not included (use SQLAlchemy or raw SQL) | Built-in Django ORM |
| Admin panel | Not included | Built-in admin at `/admin/` |
| URL routing | Manual `@app.route` or Blueprints | `urls.py` files, Router for DRF |
| Forms/Validation | Manual or marshmallow | Built-in forms + DRF serializers |
| Learning curve | Lower to start | Steeper, but more structured |

### Key Files

| File | Role |
|------|------|
| `taskmanager/settings.py` | All app configuration |
| `taskmanager/urls.py` | Root URL configuration |
| `users/models.py` | User database model |
| `users/serializers.py` | User data validation + transformation |
| `users/views.py` | Register and Login API views |
| `projects/` | Full Project CRUD (ViewSet) |
| `tasks/` | Full Task CRUD + comments + transitions |

---

## Tips for Success

1. **Type the code, don't copy-paste.** Muscle memory matters for syntax.
2. **Run your code often.** Don't write 50 lines before running — run every 5-10 lines.
3. **Read error messages carefully.** Python's errors tell you exactly where the problem is.
4. **Use print() liberally.** When confused, print variables to see what's in them.
5. **Check solutions only as a last resort.** Getting unstuck yourself is where learning happens.
6. **Commit your work to git.** It builds good habits and lets you track your progress.
