# Module 3 — Flask REST API

Build a REST API for the task management system using Flask.

## Flask vs Django

| | Flask | Django |
|--|-------|--------|
| Type | Microframework | Batteries-included |
| ORM | Not built-in | Built-in Django ORM |
| Structure | You decide | Convention-driven |
| Best for | APIs, microservices, learning REST | Full web apps, CMS, rapid prototyping |

Flask gives you full control. You wire up each piece yourself — which is excellent for learning how REST APIs actually work.

## Setup

```bash
cd 03_flask_api
pip install -r requirements.txt
```

Create a `.env` file (optional but recommended):
```
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
DB_SERVER=localhost
DB_NAME=taskmanager_db
```

## Running the API

```bash
python app.py
```

The API will start at `http://localhost:5000`.

## API Endpoints

| Method | Endpoint | Description | Auth required? |
|--------|----------|-------------|---------------|
| POST | `/api/auth/register` | Register a new user | No |
| POST | `/api/auth/login` | Login, receive JWT token | No |
| GET | `/api/projects/` | List all projects | Yes |
| POST | `/api/projects/` | Create a project | Yes |
| GET | `/api/projects/<id>` | Get a single project | Yes |
| GET | `/api/projects/<id>/tasks` | List tasks for a project | Yes |
| POST | `/api/tasks/` | Create a task | Yes |
| GET | `/api/tasks/<id>` | Get a single task | Yes |
| PUT | `/api/tasks/<id>` | Update a task | Yes |
| DELETE | `/api/tasks/<id>` | Delete a task | Yes |
| POST | `/api/tasks/<id>/comments` | Add a comment to a task | Yes |

## Authentication

This API uses **JWT (JSON Web Tokens)**. After logging in, you receive a token. Include it in subsequent requests:

```
Authorization: Bearer <your-token-here>
```

Example with curl:
```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "email": "alice@example.com", "password": "secret123"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "password": "secret123"}'

# Use the token
curl http://localhost:5000/api/projects/ \
  -H "Authorization: Bearer <token>"
```

## Database

By default this uses SQL Server via pyodbc. For local development, you can adapt `get_db_connection()` in `app.py` to use SQLite.

SQL Server connection string:
```
DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=taskmanager_db;Trusted_Connection=yes;
```

## Running Tests

```bash
pytest tests/ -v
```

## Key Concepts in This Module

- **App factory pattern** — `create_app()` creates a configured Flask application
- **Blueprints** — organise routes into separate modules (`auth`, `projects`, `tasks`)
- **JWT** — stateless authentication using signed tokens
- **pyodbc** — Python library for connecting to SQL Server
- **Request/Response cycle** — `request.get_json()` reads incoming data, `jsonify()` sends JSON responses
- **HTTP status codes** — 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found
