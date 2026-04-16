# Frontend — Task Manager UI

This is a **pre-built** frontend. You do **not** need to write code here.

Once you have finished either the Flask API (Module 3) or the Django App (Module 4),
open this frontend in your browser and see your backend come to life.

---

## How to use

### 1. Start your backend

**Flask:**
```bash
cd 03_flask_api
python app.py
# Runs on http://localhost:5000
```

**Django:**
```bash
cd 04_django_app
python manage.py runserver
# Runs on http://localhost:8000
```

### 2. Point the frontend at your backend

Open `js/config.js` and set `API_BASE_URL` to match whichever backend you started:

```js
// For Flask:
const API_BASE_URL = "http://localhost:5000/api";

// For Django:
const API_BASE_URL = "http://localhost:8000/api";
```

### 3. Open the app

Just open `index.html` in your browser (no build step needed):

```
05_frontend/index.html   ← start here
```

---

## What you'll see

| Page | File | What it shows |
|---|---|---|
| Login / Register | `index.html` | Create an account and log in |
| Dashboard | `dashboard.html` | All your projects, create new projects |
| Kanban Board | `project.html` | Tasks as cards in columns by status |

### Kanban Board

```
┌────────────┐  ┌──────────────┐  ┌───────────┐  ┌──────┐
│    TODO    │  │ IN PROGRESS  │  │ IN REVIEW │  │ DONE │
├────────────┤  ├──────────────┤  ├───────────┤  ├──────┤
│ Fix login  │  │ Add search   │  │ Dark mode │  │ Auth │
│ bug        │  │ feature      │  │           │  │      │
├────────────┤  └──────────────┘  └───────────┘  └──────┘
│ Write docs │
└────────────┘
```

---

## File structure

```
05_frontend/
├── index.html          Login / Register
├── dashboard.html      Projects list
├── project.html        Kanban board for a single project
├── css/
│   └── styles.css      All styling
└── js/
    ├── config.js       API base URL — edit this first!
    ├── api.js          Fetch wrapper with auth headers
    ├── auth.js         Login / register logic
    ├── dashboard.js    Dashboard page logic
    └── project.js      Kanban board logic
```
