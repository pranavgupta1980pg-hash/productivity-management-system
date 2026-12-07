"""
task_manager.py
Handles task records: loading, saving, adding, viewing, searching,
updating and deleting tasks.
"""

import csv
import os
from datetime import datetime, date

# Columns stored in the CSV file
FIELDS = [
    "task_id",
    "name",
    "description",
    "category",
    "priority",
    "due_date",
    "status",
    "completed_on",
]

CATEGORIES = ["Academic", "Personal", "Project", "Other"]
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Pending", "In Progress", "Completed"]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "tasks.csv")


def short_text(value, width):
    """Cut long text so that the table stays neat."""
    value = str(value)
    if len(value) > width:
        return value[: width - 3] + "..."
    return value


def ask_text(prompt):
    """Ask for text and do not allow an empty answer."""
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("This field cannot be empty. Please try again.")


def ask_choice(prompt, options, allow_blank=False, default=""):
    """Ask the user to type one of the given options."""
    print("Options: " + ", ".join(options))
    while True:
        value = input(prompt + ": ").strip()
        if value == "" and allow_blank:
            return default
        for option in options:
            if value.lower() == option.lower():
                return option
        print("Invalid choice. Please type one of the options shown above.")


def ask_date(prompt, allow_blank=False):
    """Ask for a date in YYYY-MM-DD format and check it."""
    while True:
        value = input(prompt).strip()
        if value == "" and allow_blank:
            return ""
        try:
            parsed_date = datetime.strptime(value, "%Y-%m-%d")
            return parsed_date.strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD (example: 2026-12-10).")


def print_tasks(tasks):
    """Print tasks in a simple table."""
    if len(tasks) == 0:
        print("No tasks to display.")
        return

    header = (
        f"{'ID':<4} {'Task Name':<27} {'Category':<10} {'Priority':<9} "
        f"{'Due Date':<12} {'Status':<12} {'Completed':<12}"
    )
    line = "-" * len(header)
    print(line)
    print(header)
    print(line)

    for task in tasks:
        print(
            f"{task['task_id']:<4} "
            f"{short_text(task['name'], 27):<27} "
            f"{short_text(task['category'], 10):<10} "
            f"{short_text(task['priority'], 9):<9} "
            f"{task['due_date']:<12} "
            f"{short_text(task['status'], 12):<12} "
            f"{task['completed_on']:<12}"
        )
    print(line)


def normalize_row(row):
    """Check one CSV row and return a clean task dictionary."""
    for field in FIELDS:
        if row.get(field) is None:
            raise ValueError("missing column '" + field + "'")

    task_id_text = row["task_id"].strip()
    if not task_id_text.isdigit():
        raise ValueError("task ID is not a number")

    name = row["name"].strip()
    if name == "":
        raise ValueError("task name is empty")

    category = row["category"].strip()
    if category not in CATEGORIES:
        raise ValueError("unknown category '" + category + "'")

    priority = row["priority"].strip()
    if priority not in PRIORITIES:
        raise ValueError("unknown priority '" + priority + "'")

    status = row["status"].strip()
    if status not in STATUSES:
        raise ValueError("unknown status '" + status + "'")

    due_date = row["due_date"].strip()
    if due_date == "":
        raise ValueError("due date is missing")
    try:
        due_date = datetime.strptime(due_date, "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        raise ValueError("invalid due date '" + row["due_date"] + "'")

    completed_on = row["completed_on"].strip()
    if completed_on != "":
        try:
            completed_on = datetime.strptime(completed_on, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            raise ValueError("invalid completion date '" + completed_on + "'")

    return {
        "task_id": int(task_id_text),
        "name": name,
        "description": row["description"].strip(),
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status,
        "completed_on": completed_on,
    }


def load_tasks():
    """Read tasks from the CSV file. Bad rows are skipped safely."""
    tasks = []

    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

        if not os.path.exists(DATA_FILE):
            print("Task file not found. A new empty data file will be created.")
            with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
            return tasks

        with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                print("Warning: the data file is empty. Starting with no tasks.")
                return tasks

            missing = [field for field in FIELDS if field not in reader.fieldnames]
            if missing:
                print("Error: the data file has the wrong columns.")
                print("Missing columns: " + ", ".join(missing))
                print("Starting with an empty task list. Please check data/tasks.csv.")
                return tasks

            for line_number, row in enumerate(reader, start=2):
                try:
                    tasks.append(normalize_row(row))
                except ValueError as error:
                    print("Warning: skipped row " + str(line_number) +
                          " in the data file (" + str(error) + ").")

    except PermissionError:
        print("Error: permission denied while reading the task file.")
        print("Close data/tasks.csv if it is open in Excel and try again.")
    except (OSError, csv.Error, UnicodeDecodeError) as error:
        print("Error: could not read the task file (" + str(error) + ").")

    if len(tasks) > 0:
        print("Loaded " + str(len(tasks)) + " task(s) from data/tasks.csv.")

    return tasks


def save_tasks(tasks):
    """Write all tasks back to the CSV file."""
    try:
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(tasks)
        return True
    except PermissionError:
        print("Error: permission denied while saving.")
        print("Close data/tasks.csv if it is open in Excel and try again.")
    except OSError as error:
        print("Error: could not save the task file (" + str(error) + ").")
    return False


def next_task_id(tasks):
    """Return the next free task ID."""
    if len(tasks) == 0:
        return 1
    return max(task["task_id"] for task in tasks) + 1


def find_task(tasks, task_id):
    """Find a task by its ID."""
    for task in tasks:
        if task["task_id"] == task_id:
            return task
    return None


def ask_task_id(tasks):
    """Ask for an existing task ID. Blank input cancels."""
    while True:
        value = input("Enter Task ID (or press Enter to cancel): ").strip()
        if value == "":
            return None
        if not value.isdigit():
            print("Task ID must be a number.")
            continue
        task = find_task(tasks, int(value))
        if task is not None:
            return task
        print("No task found with that ID. Please try again.")


def add_task(tasks):
    """Ask for details and add a new task."""
    print("\n--- ADD NEW TASK ---")
    name = ask_text("Task name: ")
    description = input("Description (optional): ").strip()
    category = ask_choice("Category", CATEGORIES)
    priority = ask_choice("Priority", PRIORITIES)
    due_date = ask_date("Due date (YYYY-MM-DD): ")
    status = ask_choice("Status (blank = Pending)", STATUSES,
                        allow_blank=True, default="Pending")

    completed_on = ""
    if status == "Completed":
        completed_on = ask_date(
            "Completion date (YYYY-MM-DD, blank for today): ",
            allow_blank=True
        )
        if completed_on == "":
            completed_on = date.today().strftime("%Y-%m-%d")

    task = {
        "task_id": next_task_id(tasks),
        "name": name,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
        "status": status,
        "completed_on": completed_on,
    }

    tasks.append(task)
    if save_tasks(tasks):
        print("Task added successfully. Task ID: " + str(task["task_id"]))
    else:
        tasks.remove(task)
        print("Task was not added because the file could not be saved.")


def view_tasks(tasks):
    """Show all tasks."""
    print("\n--- ALL TASKS ---")
    print_tasks(tasks)
    if len(tasks) > 0:
        print("Total tasks: " + str(len(tasks)))


def search_tasks(tasks):
    """Search tasks using a keyword or an ID."""
    print("\n--- SEARCH TASK ---")
    if len(tasks) == 0:
        print("No tasks available to search.")
        return

    keyword = input("Enter a task name, category, status, priority or ID: ").strip()
    if keyword == "":
        print("Search keyword cannot be empty.")
        return

    keyword = keyword.lower()
    matches = []

    for task in tasks:
        searchable = " ".join([
            str(task["task_id"]),
            task["name"],
            task["description"],
            task["category"],
            task["priority"],
            task["status"],
            task["due_date"],
        ]).lower()
        if keyword in searchable:
            matches.append(task)

    if len(matches) == 0:
        print("No tasks found for '" + keyword + "'.")
    else:
        print("Found " + str(len(matches)) + " matching task(s):")
        print_tasks(matches)


def update_task(tasks):
    """Update one or more fields of an existing task."""
    print("\n--- UPDATE TASK ---")
    if len(tasks) == 0:
        print("No tasks available to update.")
        return

    print_tasks(tasks)
    task = ask_task_id(tasks)
    if task is None:
        print("Update cancelled.")
        return

    while True:
        print("\nSelected task:")
        print("  ID          : " + str(task["task_id"]))
        print("  Name        : " + task["name"])
        print("  Description : " + task["description"])
        print("  Category    : " + task["category"])
        print("  Priority    : " + task["priority"])
        print("  Due Date    : " + task["due_date"])
        print("  Status      : " + task["status"])
        print("  Completed On: " + (task["completed_on"] or "-"))

        print("\nWhat do you want to update?")
        print("1. Name")
        print("2. Description")
        print("3. Category")
        print("4. Priority")
        print("5. Due Date")
        print("6. Status")
        print("0. Cancel")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Update cancelled.")
            return
        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("Invalid choice. Please enter 0 to 6.")
            continue

        old_task = task.copy()

        if choice == "1":
            task["name"] = ask_text("New task name: ")
        elif choice == "2":
            task["description"] = input("New description: ").strip()
        elif choice == "3":
            task["category"] = ask_choice("New category", CATEGORIES)
        elif choice == "4":
            task["priority"] = ask_choice("New priority", PRIORITIES)
        elif choice == "5":
            task["due_date"] = ask_date("New due date (YYYY-MM-DD): ")
        elif choice == "6":
            task["status"] = ask_choice("New status", STATUSES)
            if task["status"] == "Completed":
                if task["completed_on"] == "":
                    completed = ask_date(
                        "Completion date (YYYY-MM-DD, blank for today): ",
                        allow_blank=True
                    )
                    if completed == "":
                        completed = date.today().strftime("%Y-%m-%d")
                    task["completed_on"] = completed
            else:
                task["completed_on"] = ""

        if save_tasks(tasks):
            print("Task updated successfully.")
        else:
            task.clear()
            task.update(old_task)
            print("Update could not be saved. The task was not changed.")
            return

        again = input("Update another field? (y/n): ").strip().lower()
        if again not in ["y", "yes"]:
            return


def delete_task(tasks):
    """Delete a task after asking for confirmation."""
    print("\n--- DELETE TASK ---")
    if len(tasks) == 0:
        print("No tasks available to delete.")
        return

    print_tasks(tasks)
    task = ask_task_id(tasks)
    if task is None:
        print("Delete cancelled.")
        return

    print("\nTask " + str(task["task_id"]) + ": " + task["name"])
    confirm = input("Are you sure you want to delete this task? (y/n): ").strip().lower()
    if confirm not in ["y", "yes"]:
        print("Delete cancelled.")
        return

    index = tasks.index(task)
    tasks.remove(task)

    if save_tasks(tasks):
        print("Task deleted successfully.")
    else:
        tasks.insert(index, task)
        print("Task was not deleted because the file could not be saved.")
