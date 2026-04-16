# =============================================================================
# LEARN: Classes and Object-Oriented Programming (OOP)
# =============================================================================
# A class is a blueprint for creating objects. Each object (instance) has its
# own data (attributes) and behavior (methods).
#
#   class MyClass:
#       def __init__(self, name):   # constructor — runs when you create an instance
#           self.name = name        # instance attribute
#
#       def greet(self):            # method — a function that belongs to the class
#           return f"Hello, {self.name}"
#
#   obj = MyClass("Alice")          # creating an instance
#   obj.greet()                     # calling a method
#
# Special methods (dunder methods):
#   __str__   — called by print() and str()
#   __repr__  — called in the REPL, useful for debugging
#
# Inheritance lets a child class reuse and extend a parent class:
#   class Child(Parent):
#       def __init__(self):
#           super().__init__()   # call parent constructor
# =============================================================================

import datetime

# =============================================================================
# TODO 1: Create a class called 'Task' with:
#   Attributes (set in __init__):
#     id, title, description, status, priority, assignee, created_at
#   Defaults:
#     status="TODO", priority="MEDIUM", assignee=None
#     created_at = datetime.datetime.now()
#   Methods:
#     __str__  — return "[STATUS] title (priority)"
#                Example: "[TODO] Fix login bug (HIGH)"
#     __repr__ — return "Task(id=1, title='Fix login bug')"
#     assign(self, username) — set self.assignee = username, print a message
#     transition(self, new_status) — set self.status = new_status
#
# HINT:
#   class Task:
#       def __init__(self, id, title, description="", status="TODO",
#                    priority="MEDIUM", assignee=None):
#           self.id = id
#           self.title = title
#           self.description = description
#           self.status = status
#           self.priority = priority
#           self.assignee = assignee
#           self.created_at = datetime.datetime.now()
#
#       def __str__(self):
#           return f"[{self.status}] {self.title} ({self.priority})"
#
#       def __repr__(self):
#           return f"Task(id={self.id}, title='{self.title}')"
#
#       def assign(self, username):
#           self.assignee = username
#           print(f"Task '{self.title}' assigned to {username}")
#
#       def transition(self, new_status):
#           old = self.status
#           self.status = new_status
#           print(f"Task '{self.title}': {old} → {new_status}")
# =============================================================================

# YOUR CODE HERE


# Test your Task class:
# t1 = Task(1, "Fix login bug", description="Login fails with special chars", priority="HIGH")
# t2 = Task(2, "Write tests", priority="MEDIUM")
# print(t1)
# print(repr(t2))
# t1.assign("alice")
# t1.transition("IN_PROGRESS")


# =============================================================================
# TODO 2: Create a class called 'User' with:
#   Attributes: id, username, email, created_at (= datetime.datetime.now())
#   Methods:
#     __str__  — return "username (email)"
#     __repr__ — return "User(id=1, username='alice')"
# HINT:
#   class User:
#       def __init__(self, id, username, email):
#           self.id = id
#           self.username = username
#           self.email = email
#           self.created_at = datetime.datetime.now()
#
#       def __str__(self):
#           return f"{self.username} ({self.email})"
#
#       def __repr__(self):
#           return f"User(id={self.id}, username='{self.username}')"
# =============================================================================

# YOUR CODE HERE


# Test: alice = User(1, "alice", "alice@example.com")
#       print(alice)
#       print(repr(alice))


# =============================================================================
# TODO 3: Create a class called 'Project' with:
#   Attributes: id, key, name, owner (a User instance), tasks (empty list)
#   Methods:
#     __str__  — return "[KEY] name"
#     add_task(self, task) — append task to self.tasks, print confirmation
#     get_tasks_by_status(self, status) — return list of tasks with that status
#     summary(self) — print a summary: project name, owner, task count by status
#
# HINT for add_task:
#   def add_task(self, task):
#       self.tasks.append(task)
#       print(f"Task '{task.title}' added to project {self.key}")
#
# HINT for get_tasks_by_status:
#   def get_tasks_by_status(self, status):
#       return [t for t in self.tasks if t.status == status]
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 4: Create a class called 'Comment' with:
#   Attributes: id, content, task (a Task instance), author (a User instance),
#               created_at (= datetime.datetime.now())
#   Methods:
#     __str__  — return "author.username: content (truncated to 50 chars)"
# HINT:
#   def __str__(self):
#       preview = self.content[:50] + "..." if len(self.content) > 50 else self.content
#       return f"{self.author.username}: {preview}"
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 5: Now wire it all together. Create:
#   - Two User instances (alice and bob)
#   - One Project instance owned by alice
#   - Three Task instances
#   - Add the tasks to the project using add_task()
#   - Assign task 1 to alice, task 2 to bob
#   - Transition task 1 to "IN_PROGRESS"
#   - Create a Comment on task 1 from bob
#   - Call project.summary()
#
# HINT: Build on the classes you created above. This should work once
#       all four TODO classes are complete.
# =============================================================================

# YOUR CODE HERE


# =============================================================================
# TODO 6 (Bonus): Create a subclass of Task called 'BugReport' that adds:
#   Attributes: severity ("LOW"/"MEDIUM"/"HIGH"), steps_to_reproduce=""
#   Override __str__ to include severity: "[BUG-HIGH] title (priority)"
#
# HINT:
#   class BugReport(Task):
#       def __init__(self, id, title, severity="MEDIUM", steps_to_reproduce="", **kwargs):
#           super().__init__(id, title, **kwargs)
#           self.severity = severity
#           self.steps_to_reproduce = steps_to_reproduce
#
#       def __str__(self):
#           return f"[BUG-{self.severity}] {self.title} ({self.priority})"
# =============================================================================

# YOUR CODE HERE


print("\nOOP exercise complete!")
