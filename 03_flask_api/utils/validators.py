"""
LEARN: Utility / helper functions
====================================
It is good practice to pull reusable logic out of route handlers
into separate utility functions. This keeps your routes clean and
makes the validation logic easy to test independently.

This module provides validation helpers used across multiple route files.
"""

VALID_STATUSES = ["TODO", "IN_PROGRESS", "IN_REVIEW", "DONE"]
VALID_PRIORITIES = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]


# =============================================================================
# TODO 1: Implement validate_task_status(status)
# Should raise ValueError with a helpful message if status is not valid.
# Should return True if valid.
#
# HINT:
#   def validate_task_status(status):
#       """Raise ValueError if status is not a valid task status."""
#       if status not in VALID_STATUSES:
#           raise ValueError(
#               f"Invalid status '{status}'. Must be one of: {', '.join(VALID_STATUSES)}"
#           )
#       return True
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 2: Implement validate_priority(priority)
# Same pattern as validate_task_status but checks VALID_PRIORITIES.
#
# HINT:
#   def validate_priority(priority):
#       """Raise ValueError if priority is not valid."""
#       if priority not in VALID_PRIORITIES:
#           raise ValueError(
#               f"Invalid priority '{priority}'. Must be one of: {', '.join(VALID_PRIORITIES)}"
#           )
#       return True
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 3: Implement validate_required_fields(data, fields)
# Checks that each field in the 'fields' list is present and non-empty in 'data'.
# Returns an error message string if validation fails, or None if all fields are present.
# Returning None (instead of raising) makes it easier to use in route handlers.
#
# HINT:
#   def validate_required_fields(data, fields):
#       """Return an error message if any required field is missing, else None."""
#       if not data:
#           return "Request body is empty or not valid JSON"
#       for field in fields:
#           if not data.get(field):
#               return f"'{field}' is required"
#       return None
#
# Usage in a route:
#   error = validate_required_fields(data, ['title', 'project_id'])
#   if error:
#       return jsonify({"error": error}), 400
# =============================================================================

# YOUR CODE HERE
