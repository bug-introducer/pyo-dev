# =============================================================================
# LEARN: Error Handling
# =============================================================================
# Errors (exceptions) happen. Good code handles them gracefully instead of crashing.
#
# Basic structure:
#   try:
#       risky_code()
#   except SomeError as e:
#       handle_the_error(e)
#   else:
#       runs_only_if_no_error()
#   finally:
#       always_runs()
#
# You can raise exceptions yourself:
#   raise ValueError("Bad input!")
#
# You can create custom exceptions by subclassing Exception:
#   class MyError(Exception):
#       pass
#
# Common built-in exceptions:
#   ValueError     — wrong type of value (e.g. "abc" where int expected)
#   TypeError      — wrong type entirely (e.g. adding str + int)
#   KeyError       — dict key does not exist
#   IndexError     — list index out of range
#   AttributeError — object does not have that attribute
# =============================================================================

# --- Starter data ---
VALID_STATUSES = ["TODO", "IN_PROGRESS", "IN_REVIEW", "DONE"]
VALID_PRIORITIES = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

tasks_db = {
    1: {"id": 1, "title": "Fix login bug", "status": "IN_PROGRESS", "priority": "HIGH"},
    2: {"id": 2, "title": "Write unit tests", "status": "TODO", "priority": "MEDIUM"},
    3: {"id": 3, "title": "Deploy to staging", "status": "DONE", "priority": "HIGH"},
}

# --- Example: Basic try/except ---
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
        return None
    return result

print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))
print()

# =============================================================================
# TODO 1: Define two custom exception classes:
#           TaskNotFoundError   — raised when a task ID does not exist
#           ProjectNotFoundError — raised when a project key does not exist
#         Both should inherit from Exception.
#         Optionally, store the missing id/key as an attribute.
# HINT:
#   class TaskNotFoundError(Exception):
#       def __init__(self, task_id):
#           self.task_id = task_id
#           super().__init__(f"Task with id {task_id} not found")
#
#   class ProjectNotFoundError(Exception):
#       def __init__(self, project_key):
#           self.project_key = project_key
#           super().__init__(f"Project '{project_key}' not found")
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 2: Write a function 'validate_status(status)' that:
#           - Checks if status is a string (raise TypeError if not)
#           - Checks if status is in VALID_STATUSES (raise ValueError if not)
#           - Returns True if valid
# HINT:
#   def validate_status(status):
#       if not isinstance(status, str):
#           raise TypeError(f"Status must be a string, got {type(status).__name__}")
#       if status not in VALID_STATUSES:
#           raise ValueError(f"Invalid status '{status}'. Must be one of {VALID_STATUSES}")
#       return True
#
# Test it:
#   print(validate_status("TODO"))        # True
#   print(validate_status("INVALID"))     # ValueError
#   print(validate_status(123))           # TypeError
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 3: Write a function 'validate_priority(priority)' that does the same
#         as validate_status but checks against VALID_PRIORITIES.
# HINT: Same structure as validate_status, but use VALID_PRIORITIES.
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 4: Write a function 'get_task(task_id)' that:
#           - Looks up task_id in tasks_db
#           - Raises TaskNotFoundError if not found
#           - Returns the task dict if found
# HINT:
#   def get_task(task_id):
#       if task_id not in tasks_db:
#           raise TaskNotFoundError(task_id)
#       return tasks_db[task_id]
#
# Test it:
#   task = get_task(1)     # should work
#   task = get_task(999)   # should raise TaskNotFoundError
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 5: Write a function 'update_task_status(task_id, new_status)' that:
#           - Uses get_task() to find the task (may raise TaskNotFoundError)
#           - Uses validate_status() to check new_status (may raise ValueError/TypeError)
#           - Updates the task's status
#           - Returns the updated task dict
# HINT:
#   def update_task_status(task_id, new_status):
#       task = get_task(task_id)           # may raise TaskNotFoundError
#       validate_status(new_status)        # may raise ValueError or TypeError
#       task["status"] = new_status
#       return task
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 6: Write a function 'safe_update(task_id, new_status)' that calls
#         update_task_status() inside a try/except block and handles:
#           - TaskNotFoundError: print "Task not found: <message>"
#           - ValueError: print "Validation error: <message>"
#           - TypeError: print "Type error: <message>"
#         Return the updated task on success, or None on failure.
#         Use a finally block to print "Update attempt finished."
# HINT:
#   def safe_update(task_id, new_status):
#       try:
#           return update_task_status(task_id, new_status)
#       except TaskNotFoundError as e:
#           print(f"Task not found: {e}")
#       except ValueError as e:
#           print(f"Validation error: {e}")
#       except TypeError as e:
#           print(f"Type error: {e}")
#       finally:
#           print("Update attempt finished.")
#       return None
#
# Test it:
#   safe_update(1, "IN_REVIEW")     # success
#   safe_update(999, "DONE")        # TaskNotFoundError
#   safe_update(2, "FLYING")        # ValueError
#   safe_update(3, 42)              # TypeError
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 7 (Bonus): Write a function 'bulk_update(updates)' that takes a list of
#         (task_id, new_status) tuples and applies each update using safe_update().
#         Collect successful updates and failed updates into separate lists.
#         Print a summary at the end.
# HINT:
#   def bulk_update(updates):
#       successes = []
#       failures = []
#       for task_id, new_status in updates:
#           result = safe_update(task_id, new_status)
#           if result:
#               successes.append(task_id)
#           else:
#               failures.append(task_id)
#       print(f"\nBulk update: {len(successes)} succeeded, {len(failures)} failed")
#
# Test it:
#   bulk_update([(1, "DONE"), (999, "TODO"), (2, "IN_PROGRESS"), (3, "INVALID")])
# =============================================================================

# YOUR CODE HERE


print("\nError handling exercise complete!")
