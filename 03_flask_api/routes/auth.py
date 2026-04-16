"""
LEARN: Flask Blueprints
========================
A Blueprint is a way to organise a group of related routes.
Instead of registering all routes on the main app object,
you register them on a Blueprint, then register that Blueprint with the app.

Benefits:
  - Keeps route files small and focused
  - Can be reused or mounted at different URL prefixes
  - Separates concerns (auth routes vs project routes vs task routes)

Usage:
  auth_bp = Blueprint('auth', __name__)   # create the blueprint

  @auth_bp.route('/register', methods=['POST'])
  def register():
      ...

  # In app.py:
  app.register_blueprint(auth_bp, url_prefix='/api/auth')
  # → /api/auth/register, /api/auth/login
"""

import hashlib

from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

from app import get_db_connection

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user.

    Expected JSON body:
        { "username": "alice", "email": "alice@example.com", "password": "secret123" }

    Returns:
        201 with user data on success.
        400 if required fields are missing.
        409 if username or email already exists.
    """
    # TODO 1: Get JSON data from the request body.
    # Flask parses the incoming JSON and returns it as a Python dict.
    # HINT: data = request.get_json()
    #       if not data:
    #           return jsonify({"error": "No JSON body provided"}), 400

    # YOUR CODE HERE


    # TODO 2: Validate that username, email, and password are all present.
    # HINT:
    #   required = ['username', 'email', 'password']
    #   for field in required:
    #       if not data.get(field):
    #           return jsonify({"error": f"{field} is required"}), 400

    # YOUR CODE HERE


    # TODO 3: Hash the password before storing it.
    # IMPORTANT: Never store plain-text passwords in a database.
    # We use SHA-256 here for simplicity. In production, use bcrypt or argon2.
    # HINT: password_hash = hashlib.sha256(data['password'].encode()).hexdigest()

    # YOUR CODE HERE


    # TODO 4: Insert the new user into the database.
    # HINT:
    #   conn = get_db_connection()
    #   cursor = conn.cursor()
    #   try:
    #       cursor.execute(
    #           "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
    #           (data['username'], data['email'], password_hash)
    #       )
    #       conn.commit()
    #   except Exception as e:
    #       conn.rollback()
    #       return jsonify({"error": "Username or email already exists"}), 409
    #   finally:
    #       conn.close()

    # YOUR CODE HERE


    # TODO 5: Return a success response with HTTP 201 Created.
    # HINT: return jsonify({"message": "User registered successfully",
    #                        "username": data['username']}), 201

    # YOUR CODE HERE


@auth_bp.route('/login', methods=['POST'])
def login():
    """Authenticate a user and return a JWT access token.

    Expected JSON body:
        { "username": "alice", "password": "secret123" }

    Returns:
        200 with access_token on success.
        400 if fields are missing.
        401 if credentials are invalid.
    """
    # TODO 6: Get username and password from the request JSON.
    # HINT: data = request.get_json()
    #       username = data.get('username')
    #       password = data.get('password')
    #       if not username or not password:
    #           return jsonify({"error": "username and password required"}), 400

    # YOUR CODE HERE


    # TODO 7: Look up the user in the database by username.
    # HINT:
    #   conn = get_db_connection()
    #   cursor = conn.cursor()
    #   cursor.execute(
    #       "SELECT id, username, password_hash FROM users WHERE username = ?",
    #       (username,)
    #   )
    #   row = cursor.fetchone()
    #   conn.close()
    #   if not row:
    #       return jsonify({"error": "Invalid username or password"}), 401

    # YOUR CODE HERE


    # TODO 8: Compare the provided password with the stored hash.
    # HINT:
    #   user_id, stored_username, stored_hash = row
    #   provided_hash = hashlib.sha256(password.encode()).hexdigest()
    #   if provided_hash != stored_hash:
    #       return jsonify({"error": "Invalid username or password"}), 401

    # YOUR CODE HERE


    # TODO 9: Create a JWT access token and return it.
    # create_access_token() takes an 'identity' — a string that identifies the user.
    # We use the user's id (as a string) so we can extract it later with get_jwt_identity().
    # HINT:
    #   token = create_access_token(identity=str(user_id))
    #   return jsonify({"access_token": token}), 200

    # YOUR CODE HERE
