"""
Project serializers.

LEARN: Nested serializers
===========================
A nested serializer embeds a related object's data inline.

  class ProjectSerializer(serializers.ModelSerializer):
      owner = UserSerializer(read_only=True)  # nested — owner's data is embedded

  Result:
    {
      "id": 1,
      "name": "Backend API",
      "owner": {"id": 1, "username": "alice", "email": "..."}
    }

read_only=True means the nested field is only used for output (responses),
not for input (creating/updating). For creating a project, you send owner_id
as a simple integer, not a full user object.
"""

from rest_framework import serializers

from users.serializers import UserSerializer
from .models import Project


class ProjectSerializer(serializers.ModelSerializer):
    """Full project representation for list/retrieve responses."""

    # Nest the owner's data so the response includes username, not just owner_id
    owner = UserSerializer(read_only=True)

    class Meta:
        model = Project
        fields = ["id", "name", "key", "description", "owner", "created_at"]
        read_only_fields = ["id", "created_at"]


class ProjectCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating a new project.

    Accepts owner_id as a plain integer (no nesting).
    The view is responsible for setting owner to the current user.
    """

    class Meta:
        model = Project
        fields = ["name", "key", "description"]
        # Note: owner is NOT included — the view sets it via perform_create()

    # TODO 1: Add validation for the 'key' field.
    # The key should be uppercase letters only (no spaces or special chars).
    # HINT:
    #   def validate_key(self, value):
    #       """Ensure key contains only uppercase letters and digits."""
    #       if not value.replace("_", "").isalnum() or value != value.upper():
    #           raise serializers.ValidationError(
    #               "Project key must be uppercase letters and digits only (e.g. PROJ, MY2)"
    #           )
    #       return value

    # YOUR CODE HERE
