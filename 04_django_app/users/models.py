"""
LEARN: Django Models
=====================
Django models define your database schema using Python classes.
Each model class becomes one database table.
Each field attribute becomes one database column.

Django handles creating the SQL CREATE TABLE statements for you
when you run: python manage.py makemigrations && python manage.py migrate

Common field types:
  CharField(max_length=n)      — VARCHAR(n)
  TextField()                  — TEXT / VARCHAR(MAX)
  EmailField()                 — VARCHAR with email validation
  IntegerField()               — INT
  DateTimeField(auto_now_add=True) — DATETIME, set automatically on create
  ForeignKey(Model, on_delete=...) — foreign key relationship

The Meta class lets you set table-level options like the table name.
"""

from django.db import models


class User(models.Model):
    """A registered user of the task management system."""

    username = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    password_hash = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    # TODO 1: Add a __str__ method that returns the username.
    # __str__ is used by Django admin and the shell to show a readable label.
    # HINT:
    #   def __str__(self):
    #       return self.username

    # YOUR CODE HERE


    class Meta:
        db_table = "users"  # Use this SQL table name instead of "users_user"
