"""
LEARN: Flask App Factory Pattern
=================================
The app factory pattern means we define a function (create_app) that builds
and returns a configured Flask application object.

Why a factory function instead of a global app object?
  - Easy to create multiple app instances (e.g., one for testing, one for prod)
  - Configuration can be passed in at creation time
  - Avoids circular import problems

Usage:
  app = create_app()        # production
  app = create_app(TestConfig)   # testing
"""

from flask import Flask
from flask_jwt_extended import JWTManager
from config import Config


def create_app(config=None):
    """Create and configure a Flask application instance.

    Args:
        config: Optional config object or dict to override defaults.

    Returns:
        A configured Flask app.
    """
    app = Flask(__name__)

    # Load configuration from the Config class
    app.config.from_object(Config())

    # Allow overriding config (useful in tests)
    if config:
        app.config.update(config)

    # Initialize JWT — this reads JWT_SECRET_KEY from app.config
    jwt = JWTManager(app)

    # TODO 1: Import and register the auth blueprint
    # Blueprints are Flask's way of organising routes into separate modules.
    # Each blueprint has its own routes, and is registered with a url_prefix.
    # HINT:
    #   from routes.auth import auth_bp
    #   app.register_blueprint(auth_bp, url_prefix='/api/auth')

    # YOUR CODE HERE


    # TODO 2: Import and register the projects blueprint
    # HINT:
    #   from routes.projects import projects_bp
    #   app.register_blueprint(projects_bp, url_prefix='/api/projects')

    # YOUR CODE HERE


    # TODO 3: Import and register the tasks blueprint
    # HINT:
    #   from routes.tasks import tasks_bp
    #   app.register_blueprint(tasks_bp, url_prefix='/api/tasks')

    # YOUR CODE HERE


    # Health check endpoint — no auth required, useful for monitoring
    @app.route('/health')
    def health():
        return {"status": "ok"}, 200

    return app


def get_db_connection():
    """Return a live pyodbc database connection.

    # TODO 4: Implement this function using pyodbc.
    # It should read connection settings from the current Flask app config.
    #
    # HINT:
    #   import pyodbc
    #   from flask import current_app
    #
    #   conn_str = (
    #       f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    #       f"SERVER={current_app.config['DB_SERVER']};"
    #       f"DATABASE={current_app.config['DB_NAME']};"
    #       "Trusted_Connection=yes;"
    #   )
    #   return pyodbc.connect(conn_str)
    #
    # Note: current_app is a special Flask proxy that refers to the
    # currently active application. You can only use it inside a
    # request context (i.e., inside a route handler or called from one).
    """
    pass


if __name__ == "__main__":
    app = create_app()
    # debug=True enables the reloader and detailed error pages.
    # NEVER use debug=True in production.
    app.run(debug=True)
