# =============================================================================
# LEARN: Variables and Data Types
# =============================================================================
# Variables store data. Python is dynamically typed — you don't declare the type,
# Python figures it out automatically.
#
# Core types you will use constantly:
#   str   — text,          e.g.  "Fix login bug"
#   int   — whole numbers, e.g.  42
#   float — decimals,      e.g.  3.14
#   bool  — True / False
#   None  — represents "no value" (like null in other languages)
#
# Use type() to check what type a value is.
# Use f-strings to embed variables inside strings: f"Hello {name}"
# =============================================================================

# --- Example: Variables already set up for you ---
task_title = "Fix login bug"
priority = 3
is_complete = False
estimated_hours = 1.5
assignee = None  # not assigned yet

print("Example task:", task_title)
print("Priority:", priority)
print("Complete?", is_complete)
print("Assigned to:", assignee)
print()

# =============================================================================
# TODO 1: Create a variable called 'project_name' with the value "MyJira"
#         Then print it.
# HINT: project_name = "MyJira"
#       print(project_name)
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 2: Create a variable 'task_count' set to 0, then print it.
#         Then create 'max_tasks' set to 100 and print it.
# HINT: task_count = 0
#       print("Task count:", task_count)
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 3: Use type() to print the type of each variable below.
#         Expected output examples:
#           Type of task_title: <class 'str'>
#           Type of priority: <class 'int'>
# HINT: print("Type of task_title:", type(task_title))
# =============================================================================

# YOUR CODE HERE (check task_title, priority, is_complete, estimated_hours, assignee)


# =============================================================================
# TODO 4: Create these task-related variables and print them all:
#           status       = "TODO"
#           description  = "The login form fails when the password has special characters"
#           story_points = 3
#           is_blocked   = False
# HINT: Just assign each one, then use print() for each.
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 5: Build an f-string that produces this output (use your variables above):
#           "Task: Fix login bug | Status: TODO | Points: 3"
#         Store it in a variable called 'task_summary' and print it.
# HINT: task_summary = f"Task: {task_title} | Status: {status} | Points: {story_points}"
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 6: Do some arithmetic with task data:
#           a) Calculate total_hours = estimated_hours * story_points
#           b) Calculate tasks_remaining = max_tasks - task_count
#           c) Print both results using f-strings with descriptive labels.
# HINT: total_hours = estimated_hours * story_points
#       print(f"Estimated total hours: {total_hours}")
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 7 (Bonus): Python can convert between types using int(), str(), float().
#         a) Convert story_points (int) to a string and store as 'points_str'
#         b) Convert "42" (a string) to an integer and store as 'num'
#         c) Print both and use type() to confirm the types changed.
# HINT: points_str = str(story_points)
#       num = int("42")
# =============================================================================

# YOUR CODE HERE


print("\nAll done! Great work on variables and types.")
