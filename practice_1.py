# ============================================
# Lesson 3 - Class Variables vs Instance Variables
# ============================================

class Project:

    # ── Class Variables ──────────────────────
    # Defined OUTSIDE __init__, directly inside the class.
    # SHARED by all objects of this class.
    # Access with ClassName.variable (Project.total_projects)
    total_projects = 0                                  # counts every project created
    valid_statuses = ["active", "completed", "on_hold"] # allowed statuses, same for all

    def __init__(self, name, description, status):
        # __init__ runs automatically when an object is created.
        # self = the object being created.

        # ── Instance Variables ───────────────
        # Defined INSIDE __init__ with self.
        # UNIQUE to each object.
        self.name = name                # each project has its own name
        self.description = description  # each project has its own description

        # ── Validation ───────────────────────
        # Check that status is one of the allowed values.
        # "in" checks if a value exists inside a list.
        if status in Project.valid_statuses:
            self.status = status        # valid, so use it
        else:
            print("Invalid status! Setting default to 'active'")
            self.status = "active"      # invalid, so use the default

        # ── Update Class Variable ────────────
        # Use Project.total_projects (not self) so the SHARED counter changes.
        # Runs once per object, so the count goes up each time.
        Project.total_projects += 1

    def __str__(self):
        # Called by print(project). Clean, readable output for users.
        return f"Project Name: {self.name} | Status: {self.status}"

    def __repr__(self):
        # Called by repr(project). Detailed output for developers.
        # !r adds quotes around strings, which helps debugging.
        return (f"Project(name={self.name!r}, description={self.description!r}, "
                f"status={self.status!r})")


# ============================================
# Testing
# ============================================

# Each call runs __init__ and creates a separate object
project1 = Project("Task Manager", "A CLI based task management tool", "active")
project2 = Project("Website Redesign", "Redesign the company website", "completed")
project3 = Project("Mobile App", "Develop a mobile app for our services", "on_hold")

print(project1)  # Project Name: Task Manager | Status: active
print(project2)  # Project Name: Website Redesign | Status: completed
print(project3)  # Project Name: Mobile App | Status: on_hold

# 4th project with a WRONG status, so validation kicks in
project4 = Project("Blog", "A personal blog", "wrong_status")
# Prints: Invalid status! Setting default to 'active'
print(project4)  # Project Name: Blog | Status: active

# Print the total AFTER all 4 objects are created
print(f"\nTotal Projects: {Project.total_projects}")  # Total Projects: 4