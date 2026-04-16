# =============================================================================
# LEARN: Functions
# =============================================================================
# Functions let you package reusable logic into named blocks.
#
#   def function_name(param1, param2="default"):
#       """Docstring: explains what this function does."""
#       # logic here
#       return result
#
# Key concepts:
#   - Parameters can have default values (optional args)
#   - *args collects extra positional arguments as a tuple
#   - **kwargs collects extra keyword arguments as a dict
#   - Always write a docstring (the triple-quoted string after def)
#   - return sends a value back to the caller; without return, Python returns None
# =============================================================================

import datetime

# --- Example: A simple function ---
def greet_user(username, role="member"):
    """Return a welcome message for a user."""
    return f"Welcome, {username}! Your role is: {role}"

print(greet_user("alice"))
print(greet_user("bob", role="admin"))
print()

# Starter data — your functions will operate on this
tasks = [
    {"id": 1, "title": "Set up database schema", "status": "DONE", "priority": "HIGH", "assignee": "alice", "project": "PROJ"},
    {"id": 2, "title": "Build authentication API", "status": "IN_PROGRESS", "priority": "HIGH", "assignee": "bob", "project": "PROJ"},
    {"id": 3, "title": "Write unit tests", "status": "TODO", "priority": "MEDIUM", "assignee": "alice", "project": "PROJ"},
    {"id": 4, "title": "Design UI mockups", "status": "IN_REVIEW", "priority": "LOW", "assignee": "carol", "project": "APP"},
    {"id": 5, "title": "Fix pagination bug", "status": "TODO", "priority": "CRITICAL", "assignee": "bob", "project": "APP"},
]

# =============================================================================
# TODO 1: Write a function called 'create_task' that takes:
#           title (required), status="TODO", priority="MEDIUM", assignee=None
#         It should return a dict with those fields plus an auto-incremented id.
#         For the id, you can use len(tasks) + 1 as a simple approach.
#         Include a docstring.
# HINT:
#   def create_task(title, status="TODO", priority="MEDIUM", assignee=None):
#       """Create a new task dict and return it."""
#       return {
#           "id": len(tasks) + 1,
#           "title": title,
#           "status": status,
#           "priority": priority,
#           "assignee": assignee,
#       }
#
# Test it: new_task = create_task("Deploy to staging", priority="HIGH", assignee="alice")
#          print(new_task)
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 2: Write a function called 'filter_tasks_by_status' that takes:
#           task_list, status
#         Returns a new list containing only tasks with that status.
#         Include a docstring.
# HINT: def filter_tasks_by_status(task_list, status):
#           return [t for t in task_list if t["status"] == status]
#
# Test it: in_progress = filter_tasks_by_status(tasks, "IN_PROGRESS")
#          print(f"In progress: {[t['title'] for t in in_progress]}")
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 3: Write a function called 'filter_tasks_by_assignee' that takes:
#           task_list, assignee
#         Returns all tasks assigned to that person.
# HINT: Similar to TODO 2, but check task["assignee"] == assignee
#
# Test it: alice_tasks = filter_tasks_by_assignee(tasks, "alice")
#          print(f"Alice's tasks: {len(alice_tasks)}")
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 4: Write a function called 'get_task_summary' that takes a single task dict
#         and returns a formatted one-line string summary.
#         Format: "[PRIORITY] title (STATUS) → assignee"
#         Example: "[HIGH] Build authentication API (IN_PROGRESS) → bob"
# HINT: def get_task_summary(task):
#           assignee = task.get("assignee") or "Unassigned"
#           return f"[{task['priority']}] {task['title']} ({task['status']}) → {assignee}"
#
# Test it: for t in tasks: print(get_task_summary(t))
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 5: Write a function called 'update_task_status' that takes:
#           task_list, task_id, new_status
#         It should find the task with the matching id, update its status,
#         and return True if found and updated, False if not found.
# HINT: def update_task_status(task_list, task_id, new_status):
#           for task in task_list:
#               if task["id"] == task_id:
#                   task["status"] = new_status
#                   return True
#           return False
#
# Test it: success = update_task_status(tasks, 3, "IN_PROGRESS")
#          print(f"Update success: {success}")
#          print(filter_tasks_by_status(tasks, "IN_PROGRESS"))
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 6: Write a function called 'count_tasks_by_status' that takes task_list
#         and returns a dict mapping each status to a count.
#         Use a loop, not a library function.
# HINT: def count_tasks_by_status(task_list):
#           counts = {}
#           for task in task_list:
#               status = task["status"]
#               counts[status] = counts.get(status, 0) + 1
#           return counts
#
# Test it: print(count_tasks_by_status(tasks))
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 7: Write a function called 'print_project_report' that takes:
#           *task_dicts  (accept any number of task dicts as positional args)
#           **options    (optional: title="Project Report", show_assignee=True)
#         It prints a formatted report header then each task summary.
# HINT:
#   def print_project_report(*task_dicts, title="Project Report", show_assignee=True):
#       print(f"\n=== {title} ===")
#       for task in task_dicts:
#           line = get_task_summary(task) if show_assignee else f"[{task['priority']}] {task['title']} ({task['status']})"
#           print(f"  {line}")
#       print(f"  Total: {len(task_dicts)} tasks")
#
# Test it: print_project_report(*tasks, title="PROJ Board", show_assignee=True)
# =============================================================================

# YOUR CODE HERE


print("\nFunctions exercise complete!")
