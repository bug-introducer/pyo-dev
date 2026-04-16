"""
Flask Blueprint — Task Routes
================================
LEARN: Full CRUD for the tasks resource.

REST conventions for tasks:
  POST   /tasks/              → create a task
  GET    /tasks/<id>          → get a single task
  PUT    /tasks/<id>          → update a task (status, assignee, etc.)
  DELETE /tasks/<id>          → delete a task
  POST   /tasks/<id>/comments → add a comment to a task

All routes require a valid JWT token (@jwt_required()).
Use get_jwt_identity() to find out which user is making the request.
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app import get_db_connection
from models.task import Task, Comment, TaskStatus, TaskPriority
from utils.validators import validate_task_status, validate_priority, validate_required_fields

tasks_bp = Blueprint('tasks', __name__)


# =============================================================================
# TODO 1: POST /  — Create a new task
# Expected JSON:
#   {
#     "title": "Fix login bug",
#     "description": "...",
#     "priority": "HIGH",
#     "project_id": 1,
#     "assignee_id": 2    (optional)
#   }
# Steps:
#   a) Get JSON, validate required fields: title, project_id
#   b) Validate priority if provided (use validate_priority from utils.validators)
#   c) Get current user id as the reporter_id
#   d) INSERT into tasks table
#   e) Return 201 with the new task id
#
# HINT:
#   @tasks_bp.route('/', methods=['POST'])
#   @jwt_required()
#   def create_task():
#       data = request.get_json()
#       error = validate_required_fields(data, ['title', 'project_id'])
#       if error:
#           return jsonify({"error": error}), 400
#
#       priority = data.get('priority', 'MEDIUM')
#       try:
#           validate_priority(priority)
#       except ValueError as e:
#           return jsonify({"error": str(e)}), 400
#
#       reporter_id = int(get_jwt_identity())
#       conn = get_db_connection()
#       cursor = conn.cursor()
#       cursor.execute(
#           "INSERT INTO tasks (title, description, status, priority, project_id, assignee_id, reporter_id) "
#           "VALUES (?, ?, 'TODO', ?, ?, ?, ?)",
#           (data['title'], data.get('description', ''), priority,
#            data['project_id'], data.get('assignee_id'), reporter_id)
#       )
#       conn.commit()
#       new_id = cursor.execute("SELECT @@IDENTITY").fetchval()
#       conn.close()
#       return jsonify({"id": new_id, "message": "Task created"}), 201
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 2: GET /<int:task_id>  — Get a single task
# Steps:
#   a) Query tasks WHERE id = task_id
#   b) Return 404 if not found
#   c) Return task as JSON
#
# HINT: Similar to get_project in projects.py.
#   cursor.execute(
#       "SELECT id, title, description, status, priority, project_id, "
#       "assignee_id, reporter_id, created_at, updated_at "
#       "FROM tasks WHERE id = ?",
#       (task_id,)
#   )
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 3: PUT /<int:task_id>  — Update a task
# Fields that can be updated: title, description, status, priority, assignee_id
# Steps:
#   a) Check the task exists, return 404 if not
#   b) Get JSON, validate any status/priority values provided
#   c) Build an UPDATE statement for only the fields provided in the request
#   d) Also update the updated_at field (use GETDATE() in SQL Server)
#   e) Return 200 with a success message
#
# HINT: Build the SET clause dynamically:
#   updates = []
#   params = []
#   if 'title' in data:
#       updates.append("title = ?")
#       params.append(data['title'])
#   if 'status' in data:
#       validate_task_status(data['status'])
#       updates.append("status = ?")
#       params.append(data['status'])
#   updates.append("updated_at = GETDATE()")
#   params.append(task_id)
#   sql = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
#   cursor.execute(sql, params)
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 4: DELETE /<int:task_id>  — Delete a task
# Steps:
#   a) Check the task exists, return 404 if not
#   b) Delete comments first (foreign key constraint)
#   c) Delete the task
#   d) Return 200 with a success message
#
# HINT:
#   cursor.execute("DELETE FROM comments WHERE task_id = ?", (task_id,))
#   cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
#   conn.commit()
#   return jsonify({"message": "Task deleted"}), 200
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 5: POST /<int:task_id>/comments  — Add a comment to a task
# Expected JSON: { "content": "Looks good to me!" }
# Steps:
#   a) Check the task exists
#   b) Validate 'content' is present
#   c) Get the current user as author_id
#   d) INSERT into comments table
#   e) Return 201
#
# HINT:
#   @tasks_bp.route('/<int:task_id>/comments', methods=['POST'])
#   @jwt_required()
#   def add_comment(task_id):
#       ...
#       author_id = int(get_jwt_identity())
#       cursor.execute(
#           "INSERT INTO comments (content, task_id, author_id) VALUES (?, ?, ?)",
#           (data['content'], task_id, author_id)
#       )
# =============================================================================

# YOUR CODE HERE
