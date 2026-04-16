# Module 4 — Django REST API

Build the task management system using Django and Django REST Framework (DRF).

## What is Django?

Django is a "batteries-included" web framework. Unlike Flask (where you wire up every piece), Django provides:
- A built-in ORM for database access
- An admin panel at `/admin/`
- A user authentication system
- Form validation
- URL routing
- Much more

**Django REST Framework (DRF)** extends Django to make building REST APIs straightforward:
- Serializers handle validation and JSON conversion
- ViewSets handle full CRUD with minimal code
- Routers auto-generate URL patterns
- Built-in pagination, filtering, and permission classes

## Setup

```bash
cd 04_django_app
pip install -r requirements.txt

# Create the SQLite database and run migrations
python manage.py migrate

# Start the development server
python manage.py runserver
```

The API runs at `http://localhost:8000`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/users/register/` | Register a new user |
| POST | `/api/users/login/` | Login, receive JWT tokens |
| GET | `/api/projects/` | List all projects |
| POST | `/api/projects/` | Create a project |
| GET | `/api/projects/<id>/` | Get a project |
| PUT | `/api/projects/<id>/` | Update a project |
| DELETE | `/api/projects/<id>/` | Delete a project |
| GET | `/api/tasks/` | List all tasks |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/<id>/` | Get a task |
| PUT | `/api/tasks/<id>/` | Update a task |
| DELETE | `/api/tasks/<id>/` | Delete a task |
| POST | `/api/tasks/<id>/comments/` | Add a comment |
| PATCH | `/api/tasks/<id>/transition/` | Change task status |

## Authentication

Uses JWT via `djangorestframework-simplejwt`. After login, include the token:

```
Authorization: Bearer <access_token>
```

## Django vs Flask: The Key Differences

| Concept | Flask | Django |
|---------|-------|--------|
| Database | pyodbc / raw SQL | Django ORM (Python classes = DB tables) |
| Migrations | Manual SQL | `python manage.py makemigrations && migrate` |
| Validation | Manual or marshmallow | DRF serializers |
| CRUD views | Manual route functions | ModelViewSet (one class = all CRUD) |
| URL routing | `@app.route` / Blueprints | `urls.py` + DRF Router |
| Auth | Flask-JWT-Extended | simplejwt |

## Key Concepts in This Module

- **Models** — Python classes that define your database schema. Django creates the SQL for you.
- **Migrations** — auto-generated database change scripts (`makemigrations` / `migrate`)
- **Serializers** — convert models to/from JSON, validate incoming data
- **APIView** — base class for views; you override `get()`, `post()`, etc.
- **ModelViewSet** — one class handles list, create, retrieve, update, destroy
- **Router** — maps ViewSets to URLs automatically
- **@action** — decorator to add custom endpoints to a ViewSet

## Running Tests

```bash
# Using pytest (recommended)
pytest

# Or using Django's test runner
python manage.py test
```
