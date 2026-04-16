"""
LEARN: Model classes
=====================
In Flask (unlike Django) the database is not managed by the framework.
We write plain Python classes to represent database rows.

A "model" class:
  - Holds the data for one row as instance attributes
  - Provides a from_row() classmethod to build an instance from a DB result row
  - Provides a to_dict() method to convert the instance to a JSON-serialisable dict

This keeps our route code clean — we work with User objects, not raw tuples.
"""


class User:
    """Represents a row in the users table."""

    def __init__(self, id, username, email, created_at=None):
        self.id = id
        self.username = username
        self.email = email
        self.created_at = created_at
        # Note: password_hash is intentionally excluded from the model
        # so it is never accidentally serialised to JSON.

    # TODO 1: Implement the from_row() classmethod.
    # It takes a pyodbc Row object (or any sequence/mapping) and returns a User.
    # HINT:
    #   @classmethod
    #   def from_row(cls, row):
    #       """Build a User from a database row."""
    #       return cls(
    #           id=row[0],
    #           username=row[1],
    #           email=row[2],
    #           created_at=row[3],
    #       )
    # Note: if using pyodbc with column names you can also do row.username, row.email

    # YOUR CODE HERE


    # TODO 2: Implement the to_dict() method.
    # It should return a plain dict that can be passed to jsonify().
    # HINT:
    #   def to_dict(self):
    #       return {
    #           "id": self.id,
    #           "username": self.username,
    #           "email": self.email,
    #           "created_at": str(self.created_at) if self.created_at else None,
    #       }
    # Note: datetime objects are not JSON-serialisable by default — convert to str.

    # YOUR CODE HERE


    def __repr__(self):
        return f"User(id={self.id}, username='{self.username}')"
