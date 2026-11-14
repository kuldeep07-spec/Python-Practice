# ============================================
# Lesson 1 & 2 - Classes, Objects, __str__ and __repr__
# ============================================

# A CLASS is a blueprint. An OBJECT is a real thing built from it.
class Project:

    def __init__(self, name, description, status):
        # __init__ = constructor. Runs automatically when an object is created.
        # self = the object being created.
        self.name = name                # store name on THIS object
        self.description = description  # store description on THIS object
        self.status = status            # store status on THIS object

    # __str__ → for USERS. Called by print(project).
    # Gives clean, readable output.
    def __str__(self):
        return f"Project Name: {self.name} | Status: {self.status}"

    # __repr__ → for DEVELOPERS. Called by repr(project).
    # Gives exact details, useful when debugging.
    # !r adds quotes around strings, so you can tell 'text' from a variable.
    def __repr__(self):
        return (f"Project(name={self.name!r}, description={self.description!r}, "
                f"status={self.status!r})")


# ── Notes on !r ───────────────────────────────
# name = "Task Manager"
# print(f"{name}")    # Without !r → Task Manager
# print(f"{name!r}")  # With !r    → 'Task Manager'  (quotes added)

# ── Notes on __str__ vs __repr__ ──────────────
# __str__ defined  → print() uses __str__
# __str__ missing  → print() falls back to __repr__
# __repr__ stays independent: only repr() uses it
# Neither defined  → ugly output like <__main__.Project object at 0x...>


# ============================================
# Testing
# ============================================

# Create an object. Calling Project(...) runs __init__
project1 = Project(
    name="Task Manager",
    description="A CLI based task management tool",
    status="active"
)

print(project1)
# Output: Project Name: Task Manager | Status: active   (from __str__)

print(repr(project1))
# Output: Project(name='Task Manager', description='A CLI based task management tool', status='active')   (from __repr__)