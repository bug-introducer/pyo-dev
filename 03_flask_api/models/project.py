"""
Model class for the projects table.
"""


class Project:
    """Represents a row in the projects table."""

    def __init__(self, id, name, key, description, owner_id, created_at=None):
        self.id = id
        self.name = name
        self.key = key          # Short code, e.g. "PROJ", "APP"
        self.description = description
        self.owner_id = owner_id
        self.created_at = created_at

    # TODO 1: Implement from_row() classmethod
    # The columns in the projects table are:
    #   id (0), name (1), key (2), description (3), owner_id (4), created_at (5)
    # HINT:
    #   @classmethod
    #   def from_row(cls, row):
    #       return cls(
    #           id=row[0], name=row[1], key=row[2],
    #           description=row[3], owner_id=row[4], created_at=row[5]
    #       )

    # YOUR CODE HERE


    # TODO 2: Implement to_dict() method
    # HINT:
    #   def to_dict(self):
    #       return {
    #           "id": self.id,
    #           "name": self.name,
    #           "key": self.key,
    #           "description": self.description,
    #           "owner_id": self.owner_id,
    #           "created_at": str(self.created_at) if self.created_at else None,
    #       }

    # YOUR CODE HERE


    def __repr__(self):
        return f"Project(id={self.id}, key='{self.key}', name='{self.name}')"
