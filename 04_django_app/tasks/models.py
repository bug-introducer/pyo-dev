"""
LEARN: Django choices for constrained fields
=============================================
When a field can only hold a fixed set of values, define them as
class-level constants and pass them to the field's choices parameter.

Django will:
  - Add a CHECK constraint in the database
  - Validate the value on model.full_clean()
  - Show a dropdown in the admin panel

Convention: define choices as (db_value, display_label) tuples.
"""

from django.db import models
from users.models import User
from projects.models import Project


class Task(models.Model):
    """A task belongs to a project and tracks work to be done."""

    # Status choices
    TODO = "TODO"
    IN_PROGRESS = "IN_PROGRESS"
    IN_REVIEW = "IN_REVIEW"
    DONE = "DONE"

    STATUS_CHOICES = [
        (TODO, "To Do"),
        (IN_PROGRESS, "In Progress"),
        (IN_REVIEW, "In Review"),
        (DONE, "Done"),
    ]

    # Priority choices
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

    PRIORITY_CHOICES = [
        (LOW, "Low"),
        (MEDIUM, "Medium"),
        (HIGH, "High"),
        (CRITICAL, "Critical"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=TODO,
    )
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default=MEDIUM,
    )
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="tasks",
    )
    assignee = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_tasks",
    )
    reporter = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="reported_tasks",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  # auto_now updates on every save()

    def __str__(self):
        return f"[{self.status}] {self.title}"

    class Meta:
        db_table = "tasks"
        ordering = ["-created_at"]  # newest first


class Comment(models.Model):
    """A comment left on a task by a user."""

    content = models.TextField()
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        preview = self.content[:40] + "..." if len(self.content) > 40 else self.content
        return f"{self.author.username}: {preview}"

    class Meta:
        db_table = "comments"
        ordering = ["created_at"]  # oldest first (chronological order)
