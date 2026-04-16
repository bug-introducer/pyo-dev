# =============================================================================
# LEARN: Lists and Dictionaries
# =============================================================================
# Lists hold ordered sequences of items. You can add, remove, and loop over them.
#   my_list = [1, 2, 3]
#   my_list.append(4)
#   my_list[0]  # first element
#
# Dicts (dictionaries) store key-value pairs — like a lookup table.
#   task = {"title": "Fix bug", "status": "TODO"}
#   task["title"]          # "Fix bug"
#   task.get("priority")   # None (safe — no KeyError if key missing)
#
# List comprehensions create new lists concisely:
#   [item for item in my_list if condition]
# =============================================================================

# --- Example: A task represented as a dictionary ---
example_task = {
    "id": 1,
    "title": "Fix login bug",
    "status": "TODO",
    "priority": "HIGH",
    "assignee": "alice",
}

print("Example task:", example_task)
print("Title:", example_task["title"])
print("Status:", example_task.get("status"))
print("Due date:", example_task.get("due_date", "Not set"))  # default value if key missing
print()

# =============================================================================
# TODO 1: Create a list called 'task_statuses' containing the four valid
#         statuses: "TODO", "IN_PROGRESS", "IN_REVIEW", "DONE"
#         Then print the list and print the number of statuses using len().
# HINT: task_statuses = ["TODO", "IN_PROGRESS", "IN_REVIEW", "DONE"]
#       print(len(task_statuses))
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 2: Create a list called 'tasks' with at least 4 task dictionaries.
#         Each task dict should have: id, title, status, priority, assignee.
#         Use a mix of statuses and priorities.
# HINT:
#   tasks = [
#       {"id": 1, "title": "Set up database", "status": "DONE", "priority": "HIGH", "assignee": "alice"},
#       {"id": 2, "title": "Build login API", "status": "IN_PROGRESS", "priority": "HIGH", "assignee": "bob"},
#       ...
#   ]
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 3: Loop over your 'tasks' list and print each task's title and status.
#         Format: "- [STATUS] title"
#         Example output: "- [DONE] Set up database"
# HINT: for task in tasks:
#           print(f"- [{task['status']}] {task['title']}")
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 4: Use a list comprehension to create 'todo_tasks' — a list containing
#         only the tasks whose status is "TODO".
#         Then print how many TODO tasks there are.
# HINT: todo_tasks = [task for task in tasks if task["status"] == "TODO"]
#       print(f"TODO tasks: {len(todo_tasks)}")
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 5: Use a list comprehension to create 'high_priority_titles' — a list
#         of just the TITLES of tasks where priority is "HIGH" or "CRITICAL".
#         Print the list.
# HINT: high_priority_titles = [task["title"] for task in tasks
#                               if task["priority"] in ("HIGH", "CRITICAL")]
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 6: Create a dictionary called 'task_counts' that maps each status to
#         the number of tasks with that status. Print it.
#         Expected shape: {"TODO": 1, "IN_PROGRESS": 2, "IN_REVIEW": 0, "DONE": 1}
# HINT: Start with a dict of zeros, then loop:
#       task_counts = {"TODO": 0, "IN_PROGRESS": 0, "IN_REVIEW": 0, "DONE": 0}
#       for task in tasks:
#           task_counts[task["status"]] += 1
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 7: Add a new task to the 'tasks' list using .append().
#         The task should have status "TODO" and priority "MEDIUM".
#         After appending, print the total number of tasks.
# HINT: tasks.append({"id": 5, "title": "Write tests", "status": "TODO",
#                     "priority": "MEDIUM", "assignee": None})
#       print(f"Total tasks: {len(tasks)}")
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 8 (Bonus): Sort the tasks list by priority.
#         Priority order (lowest to highest): LOW, MEDIUM, HIGH, CRITICAL
#         Use a priority_order dict to map each priority to a sort number.
# HINT: priority_order = {"LOW": 1, "MEDIUM": 2, "HIGH": 3, "CRITICAL": 4}
#       sorted_tasks = sorted(tasks, key=lambda t: priority_order.get(t["priority"], 0), reverse=True)
#       for t in sorted_tasks:
#           print(f"{t['priority']}: {t['title']}")
# =============================================================================

# YOUR CODE HERE


print("\nLists and dicts complete!")
