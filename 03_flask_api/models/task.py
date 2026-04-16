"""
LEARN: Python Enums for fixed value sets
==========================================
When a field can only hold a fixed set of values (like task status),
using an Enum makes the code safer and more readable.

  from enum import Enum
  class Color(Enum):
      RED = "red"
      GREEN = "green"

  Color.RED.value   # "red"
  Color("red")      # Color.RED — parse from string
"""

from enum import Enum


class TaskStatus(Enum):
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    IN_REVIEW = "IN_REVIEW"
    DONE = "DONE"


class TaskPriority(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class Task:
    """Represents a row in the tasks table."""

    def __init__(self, id, title, description, status, priority,
                 project_id, assignee_id, reporter_id, created_at=None, updated_at=None):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.project_id = project_id
        self.assignee_id = assignee_id
        self.reporter_id = reporter_id
        self.created_at = created_at
        self.updated_at = updated_at

    # TODO 1: Implement from_row() classmethod
    # Columns: id(0) title(1) description(2) status(3) priority(4)
    #          project_id(5) assignee_id(6) reporter_id(7) created_at(8) updated_at(9)
    # HINT:
    #   @classmethod
    #   def from_row(cls, row):
    #       return cls(
    #           id=row[0], title=row[1], description=row[2],
    #           status=row[3], priority=row[4], project_id=row[5],
    #           assignee_id=row[6], reporter_id=row[7],
    #           created_at=row[8], updated_at=row[9],
    #       )

    # YOUR CODE HERE


    # TODO 2: Implement to_dict() method
    # Remember to convert datetime fields to strings.
    # HINT:
    #   def to_dict(self):
    #       return {
    #           "id": self.id,
    #           "title": self.title,
    #           "description": self.description,
    #           "status": self.status,
    #           "priority": self.priority,
    #           "project_id": self.project_id,
    #           "assignee_id": self.assignee_id,
    #           "reporter_id": self.reporter_id,
    #           "created_at": str(self.created_at) if self.created_at else None,
    #           "updated_at": str(self.updated_at) if self.updated_at else None,
    #       }

    # YOUR CODE HERE


    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"


class Comment:
    """Represents a row in the comments table."""

    def __init__(self, id, content, task_id, author_id, created_at=None):
        self.id = id
        self.content = content
        self.task_id = task_id
        self.author_id = author_id
        self.created_at = created_at

    # TODO 3: Implement from_row() and to_dict() for Comment
    # Columns: id(0) content(1) task_id(2) author_id(3) created_at(4)
    # HINT: Same pattern as Task — from_row uses row indices, to_dict returns a plain dict.

    # YOUR CODE HERE


    def __repr__(self):
        return f"Comment(id={self.id}, task_id={self.task_id})"
