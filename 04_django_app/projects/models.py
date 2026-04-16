"""
LEARN: Foreign Keys in Django Models
======================================
ForeignKey creates a many-to-one relationship: many projects can have one owner.

on_delete=models.CASCADE means: if the referenced User is deleted,
also delete all their projects. Other options:
  SET_NULL   — set owner_id to NULL (field must allow null=True)
  PROTECT    — prevent deleting the User if they own projects
  SET_DEFAULT — set to a default value

related_name gives you a reverse accessor on the User model:
  user.owned_projects.all()  — get all projects owned by this user
"""

from django.db import models
from users.models import User


class Project(models.Model):
    """A project groups related tasks together."""

    name = models.CharField(max_length=100)
    key = models.CharField(max_length=10, unique=True)  # e.g. "PROJ", "MYAPP"
    description = models.TextField(blank=True)
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="owned_projects",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    # TODO 1: Add a __str__ method that returns "key - name"
    # Example: "PROJ - Backend API"
    # HINT:
    #   def __str__(self):
    #       return f"{self.key} - {self.name}"

    # YOUR CODE HERE


    class Meta:
        db_table = "projects"
        ordering = ["name"]  # default sort order when listing projects
