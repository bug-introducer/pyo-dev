"""
LEARN: Configuration with environment variables
=========================================================
It is bad practice to hard-code secrets (passwords, keys) in source code.
Instead, store them in environment variables and read them at startup.

python-dotenv loads a .env file automatically so you can set variables
without exporting them manually in your shell.

os.getenv("KEY", "default") reads the variable named KEY from the environment.
If the variable is not set, it falls back to the default value.
"""

import os
from dotenv import load_dotenv

# Load variables from .env file (if it exists)
load_dotenv()


class Config:
    # Flask's signing key for session cookies
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-in-prod")

    # JWT signing key — keep this secret and different from SECRET_KEY
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "jwt-secret-change-in-prod")

    # How long an access token lives (in seconds). 3600 = 1 hour.
    JWT_ACCESS_TOKEN_EXPIRES = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRES", "3600"))

    # SQL Server connection settings
    DB_SERVER = os.getenv("DB_SERVER", "localhost")
    DB_NAME = os.getenv("DB_NAME", "taskmanager_db")
    DB_DRIVER = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")

    # TODO: Complete the DB_CONNECTION_STRING property
    # It should build and return a pyodbc connection string using the
    # DB_SERVER, DB_NAME, and DB_DRIVER attributes above.
    # HINT: A valid pyodbc connection string looks like:
    #   "DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=mydb;Trusted_Connection=yes;"
    #
    # Note the curly braces around the driver name — these are required by pyodbc
    # and must be literal { } characters, not Python f-string placeholders.
    # Use double braces {{ }} in an f-string to produce a literal brace: f"DRIVER={{{self.DB_DRIVER}}}"
    @property
    def DB_CONNECTION_STRING(self):
        # YOUR CODE HERE
        return (
            f"DRIVER={{{self.DB_DRIVER}}};"
            # TODO: Add SERVER=..., DATABASE=..., and Trusted_Connection=yes;
        )


class TestConfig(Config):
    """Configuration used during pytest tests.

    Overrides the database connection so tests use SQLite in-memory
    and do not touch the real database.
    """
    TESTING = True
    JWT_SECRET_KEY = "test-jwt-secret"
    # Tests use a mock DB connection rather than pyodbc
