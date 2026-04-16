"""
Flask Blueprint — Project Routes
==================================
LEARN: How to structure REST endpoints in Flask.

REST conventions:
  GET    /projects/        → list all projects
  POST   /projects/        → create a new project
  GET    /projects/<id>    → get a single project
  PUT    /projects/<id>    → update a project (not implemented here)
  DELETE /projects/<id>    → delete a project (not implemented here)

The url_prefix '/api/projects' is set when registering in app.py,
so these routes are:
  GET  /api/projects/
  POST /api/projects/
  etc.
"""

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app import get_db_connection
from models.project import Project

projects_bp = Blueprint('projects', __name__)


# =============================================================================
# COMPLETE EXAMPLE: GET all projects
# Study this route carefully — the other TODOs follow the same pattern.
# =============================================================================
@projects_bp.route('/', methods=['GET'])
@jwt_required()
def list_projects():
    """Return a list of all projects.

    The @jwt_required() decorator ensures only authenticated users can access this.
    If the Authorization header is missing or invalid, Flask-JWT returns 401 automatically.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, key, description, owner_id, created_at FROM projects")
    rows = cursor.fetchall()
    conn.close()

    # Convert each DB row to a Project object, then to a dict for JSON serialisation
    projects = [Project.from_row(row).to_dict() for row in rows]
    return jsonify(projects), 200


# =============================================================================
# TODO 1: POST /  — Create a new project
# Expected JSON: { "name": "Backend API", "key": "API", "description": "..." }
# Steps:
#   a) Get JSON from request
#   b) Validate 'name' and 'key' are present (return 400 if not)
#   c) Get the current user's id using get_jwt_identity()
#      (this returns the identity string we set in create_access_token)
#   d) INSERT into projects table with owner_id = current user's id
#   e) Return the new project's data with 201
#
# HINT:
#   @projects_bp.route('/', methods=['POST'])
#   @jwt_required()
#   def create_project():
#       data = request.get_json()
#       if not data.get('name') or not data.get('key'):
#           return jsonify({"error": "name and key are required"}), 400
#
#       current_user_id = int(get_jwt_identity())
#       conn = get_db_connection()
#       cursor = conn.cursor()
#       cursor.execute(
#           "INSERT INTO projects (name, key, description, owner_id) VALUES (?, ?, ?, ?)",
#           (data['name'], data['key'], data.get('description', ''), current_user_id)
#       )
#       conn.commit()
#       new_id = cursor.execute("SELECT @@IDENTITY").fetchval()  # SQL Server: get last inserted id
#       conn.close()
#       return jsonify({"id": new_id, "message": "Project created"}), 201
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 2: GET /<int:project_id>  — Get a single project by its id
# Steps:
#   a) Query the database for the project with the given id
#   b) If not found (fetchone() returns None), return 404
#   c) Return the project data as JSON
#
# HINT:
#   @projects_bp.route('/<int:project_id>', methods=['GET'])
#   @jwt_required()
#   def get_project(project_id):
#       conn = get_db_connection()
#       cursor = conn.cursor()
#       cursor.execute(
#           "SELECT id, name, key, description, owner_id, created_at FROM projects WHERE id = ?",
#           (project_id,)
#       )
#       row = cursor.fetchone()
#       conn.close()
#       if not row:
#           return jsonify({"error": "Project not found"}), 404
#       return jsonify(Project.from_row(row).to_dict()), 200
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 3: GET /<int:project_id>/tasks  — List all tasks for a project
# Steps:
#   a) Check the project exists (or just query tasks by project_id directly)
#   b) Query tasks WHERE project_id = <id>
#   c) Return the list as JSON
#
# HINT: Import Task from models.task, then:
#   from models.task import Task
#   cursor.execute(
#       "SELECT id, title, description, status, priority, project_id, "
#       "assignee_id, reporter_id, created_at, updated_at "
#       "FROM tasks WHERE project_id = ?",
#       (project_id,)
#   )
#   tasks = [Task.from_row(row).to_dict() for row in cursor.fetchall()]
#   return jsonify(tasks), 200
# =============================================================================

# YOUR CODE HERE
