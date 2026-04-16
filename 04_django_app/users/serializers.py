"""
LEARN: DRF Serializers
========================
Serializers do two things:
  1. Serialization: Convert a model instance → Python dict → JSON (for responses)
  2. Deserialization: Validate incoming JSON → Python dict → model instance (for creates/updates)

ModelSerializer automatically generates fields from the model.
Custom Serializer lets you define exactly what fields you need.

Think of serializers as "smart forms" — they know how to validate input
and how to turn model objects into JSON.
"""

from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    """Read-only serializer for returning user data in responses.

    Note: password_hash is intentionally excluded so it is never
    included in API responses.
    """

    class Meta:
        model = User
        fields = ["id", "username", "email", "created_at"]
        # read_only_fields means these cannot be sent in POST/PUT requests
        read_only_fields = ["id", "created_at"]


class UserRegistrationSerializer(serializers.Serializer):
    """Validates and processes a user registration request."""

    username = serializers.CharField(max_length=50)
    email = serializers.EmailField()
    # write_only=True ensures the password never appears in responses
    # min_length=8 adds automatic length validation
    password = serializers.CharField(write_only=True, min_length=8)

    # TODO 1: Add custom field-level validation for username.
    # DRF calls validate_<fieldname> automatically during .is_valid().
    # HINT:
    #   def validate_username(self, value):
    #       """Ensure username has no spaces."""
    #       if " " in value:
    #           raise serializers.ValidationError("Username cannot contain spaces")
    #       return value

    # YOUR CODE HERE


    # TODO 2: Implement the create() method.
    # This is called by serializer.save() to actually create the object.
    # HINT:
    #   def create(self, validated_data):
    #       """Hash the password and create a User instance."""
    #       from django.contrib.auth.hashers import make_password
    #       return User.objects.create(
    #           username=validated_data["username"],
    #           email=validated_data["email"],
    #           password_hash=make_password(validated_data["password"]),
    #       )

    # YOUR CODE HERE
