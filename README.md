# Learn Python by Building a Jira-Like Task Manager

A hands-on learning repository for Python, SQL, Flask, and Django — built around a real-world project management system.

## Project Overview

You will learn Python fundamentals, SQL database design, REST API development with Flask, and full-stack web development with Django — all while building a Jira-like task management application from scratch.

By the end, you will have built:
- A solid Python foundation with OOP
- A normalized SQL database schema
- A Flask REST API with JWT authentication
- A Django + Django REST Framework CRUD application

## Prerequisites

- Python 3.10 or higher
- SQL Server (or SQLite for local development — SQLite is the default)
- pip (comes with Python)
- A code editor (VS Code recommended)

## Quick Start

```bash
# Clone or download this repository
cd pp-pro

# Module 1 — Python Basics (no dependencies needed)
cd 01_python_basics/exercises
python 01_variables_and_types.py

# Module 2 — SQL Basics
# Open the .sql files in SQL Server Management Studio or any SQL client
# SQLite users: see 02_sql_basics/README.md for adapter notes

# Module 3 — Flask API
cd 03_flask_api
pip install -r requirements.txt
python app.py
# API runs at http://localhost:5000

# Module 4 — Django App
cd 04_django_app
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
# App runs at http://localhost:8000
```

## Module Overview

| Module | Folder | Teaches | Duration |
|--------|--------|---------|----------|
| 1 — Python Basics | `01_python_basics/` | Variables, lists, dicts, functions, OOP, error handling | 2-3 days |
| 2 — SQL Basics | `02_sql_basics/` | Schema design, INSERT, SELECT, JOINs, aggregations | 1-2 days |
| 3 — Flask API | `03_flask_api/` | REST APIs, Blueprints, JWT auth, pyodbc, pytest | 3-4 days |
| 4 — Django App | `04_django_app/` | Django ORM, DRF ViewSets, serializers, JWT, testing | 4-5 days |

## How This Repo Works

Each module has two folders:

- `exercises/` — Files with TODO comments for you to fill in. This is where you do your work.
- `solutions/` — Complete working implementations. Check these **only after** you have attempted the exercises yourself.

The best way to learn is to struggle with the TODOs first. Getting stuck is part of the process. Use the HINT comments to guide you before looking at solutions.

## Domain Model

Every module uses the same four entities:

- **User** — id, username, email, password_hash, created_at
- **Project** — id, name, key (e.g. "PROJ"), description, owner_id, created_at
- **Task** — id, title, description, status, priority, project_id, assignee_id, reporter_id, created_at, updated_at
- **Comment** — id, content, task_id, author_id, created_at

Task statuses: `TODO`, `IN_PROGRESS`, `IN_REVIEW`, `DONE`
Task priorities: `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`

## Getting Help

- Read the `README.md` inside each module folder first.
- Each exercise file has LEARN comments at the top explaining the concept.
- Every TODO has a HINT directly below it.
- If still stuck, read the matching solution file.
