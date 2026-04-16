"""
Task and Comment serializers.

LEARN: Multiple serializers for one model
==========================================
It is common to use different serializers for different operations:

  TaskSerializer        — for reading (includes nested data, read-only fields)
  TaskCreateSerializer  — for POST (only accept fields user should provide)
  TaskUpdateSerializer  — for PUT/PATCH (only allow certain fields to be changed)

This approach is cleaner than having one serializer that tries to handle
all cases with complex conditional logic.
"""

from rest_framework import serializers

from users.serializers import UserSerializer
from projects.serializers import ProjectSerializer
from .models import Task, Comment


class CommentSerializer(serializers.ModelSerializer):
    """Serializer for reading and writing comments."""

    author = UserSerializer(read_only=True)  # show author data, not just id

    class Meta:
        model = Comment
        fields = ["id", "content", "author", "created_at"]
        read_only_fields = ["id", "author", "created_at"]


class TaskSerializer(serializers.ModelSerializer):
    """Full task representation with nested project, assignee, reporter."""

    project = ProjectSerializer(read_only=True)
    assignee = UserSerializer(read_only=True)
    reporter = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)  # list of comments

    class Meta:
        model = Task
        fields = [
            "id", "title", "description", "status", "priority",
            "project", "assignee", "reporter", "comments",
            "created_at", "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class TaskCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a new task.

    Accepts IDs for project and assignee (not nested objects).
    reporter is set by the view (current user), not from the request body.
    """

    class Meta:
        model = Task
        fields = ["title", "description", "priority", "project", "assignee"]

    # TODO 1: Add validation to ensure priority is one of the valid choices.
    # The model already validates this via choices=, but adding it here gives
    # a better error message.
    # HINT:
    #   def validate_priority(self, value):
    #       valid = [choice[0] for choice in Task.PRIORITY_CHOICES]
    #       if value not in valid:
    #           raise serializers.ValidationError(f"Must be one of {valid}")
    #       return value

    # YOUR CODE HERE


class TaskUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating an existing task.

    Only allows changing status, priority, title, description, and assignee.
    project and reporter cannot be changed after creation.
    """

    class Meta:
        model = Task
        fields = ["title", "description", "status", "priority", "assignee"]

    # TODO 2: Add validation for the status field.
    # HINT:
    #   def validate_status(self, value):
    #       valid = [choice[0] for choice in Task.STATUS_CHOICES]
    #       if value not in valid:
    #           raise serializers.ValidationError(f"Must be one of {valid}")
    #       return value

    # YOUR CODE HERE
