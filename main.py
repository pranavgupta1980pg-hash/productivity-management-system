"""
main.py
Productivity Management System - a menu-driven Python application.

Run this file to start the program:
    python main.py
"""

from task_manager import (
    add_task,
    view_tasks,
    update_task,
    delete_task,
    search_tasks,
    load_tasks,
)


def show_menu():
    print("\n====================================")
    print("     PRODUCTIVITY MANAGEMENT SYSTEM")
    print("====================================")
    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. View Productivity Report")
    print("7. Generate Charts")
    print("8. Exit")


def show_report(tasks):
    """Import analysis only when it is needed."""
    try:
        from analysis import productivity_report
    except ImportError:
        print("\nPandas is not installed. Run: pip install -r requirements.txt")
        return
    productivity_report(tasks)


def show_charts(tasks):
    """Import analysis only when it is needed."""
    try:
        from analysis import generate_charts
    except ImportError:
        print("\nPandas and Matplotlib are required. Run: pip install -r requirements.txt")
        return
    generate_charts(tasks)


def main():
    print("Welcome to the Productivity Management System!")
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            search_tasks(tasks)
        elif choice == "6":
            show_report(tasks)
        elif choice == "7":
            show_charts(tasks)
        elif choice == "8":
            print("\nThank you for using the Productivity Management System. Goodbye!")
            break
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram stopped by the user. Goodbye!")
    except EOFError:
        print("\n\nInput ended. Goodbye!")
