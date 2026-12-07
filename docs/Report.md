# Productivity Management System – Final Report

## 1. Objective

The objective of this project was to build one complete Python application that
helps a student manage daily tasks and understand productivity. The application
allows the user to add, view, search, update and delete tasks, saves the records
in a CSV file, analyses the data with Pandas, and creates charts with Matplotlib.

The project was completed in five phases as described in the project brief.

---

## 2. Tools and Python Concepts Used

| Tool / Concept | Use in the project |
|---|---|
| Python 3 | Main programming language |
| `csv` module | Reading and writing task records |
| `datetime` module | Checking dates and recording completion dates |
| Lists and dictionaries | Storing tasks in memory |
| Functions | Dividing the program into small modules |
| Loops and conditions | Menu, validation and repeated input |
| `try` / `except` | Handling file, date and permission errors |
| Pandas | Calculating the productivity report |
| Matplotlib | Drawing and saving charts |
| Git and GitHub | Version control and submission |

The code uses only beginner-level concepts. There are no classes, databases or
web frameworks.

---

## 3. Phase 1 – Planning

The planning document is in `docs/Phase1_Plan.md`. The main decisions were:

- Each task stores an ID, name, description, category, priority, due date,
  status and completion date.
- Categories are **Academic, Personal, Project and Other**.
- Priorities are **High, Medium and Low**.
- Statuses are **Pending, In Progress and Completed**.
- Records are stored in `data/tasks.csv` because CSV is simple, readable and
  supported by both the `csv` module and Pandas.
- The program follows a menu-driven flow so that the user can complete every
  operation from one place.

The task ID is generated automatically. When a task is marked as completed, the
completion date is saved. This date is used later for the completion trend chart.

---

## 4. Phase 2 – Implementation

The application is divided into three Python files:

| File | Responsibility |
|---|---|
| `main.py` | Shows the menu and calls the correct function |
| `task_manager.py` | Add, view, search, update, delete and CSV storage |
| `analysis.py` | Pandas report and Matplotlib charts |

### Main features

- **Add Task** collects all task details and validates each answer.
- **View All Tasks** prints a formatted table with ID, name, category, priority,
  due date, status and completion date.
- **Search Task** checks the name, description, category, priority, status, date
  and ID.
- **Update Task** lets the user change one field at a time and save the change.
- **Delete Task** asks for confirmation before removing a record.
- **Save** happens automatically after every add, update or delete.

### Input validation

- Task name cannot be empty.
- Category must be Academic, Personal, Project or Other.
- Priority must be High, Medium or Low.
- Status must be Pending, In Progress or Completed.
- Dates must be real dates in `YYYY-MM-DD` format.
- Task IDs must be numbers and must exist before update or delete.

### File handling

If `data/tasks.csv` is missing, the program creates it with the correct header.
If the file has wrong columns, the program reports the missing columns and starts
with an empty list. If individual rows are corrupt, those rows are skipped with a
warning and the valid rows still load. If the file cannot be saved, the program
shows a permission message and undoes the change in memory.

---

## 5. Phase 3 – Productivity Analysis and Charts

The sample file contains 10 tasks: 5 Academic, 3 Personal and 2 Project tasks.
Four tasks are completed, four are pending and two are in progress.

The report gives a completion rate of **40%**. It also finds:

- 4 High priority, 3 Medium priority and 3 Low priority tasks.
- 3 High priority tasks are not completed.
- 1 task is overdue: *Prepare for Maths test*.
- The Academic category has the most tasks.

The program creates four charts:

### 5.1 Completed vs pending tasks

![Completed vs pending tasks](../charts/status_pie.png)

The pie chart shows the share of completed, pending and in-progress tasks. It
makes the overall progress easy to see at a glance.

### 5.2 Category-wise tasks

![Category-wise tasks](../charts/category_bar.png)

Academic work is the largest category. This is expected for a student project,
but it also shows that personal and project work should not be ignored.

### 5.3 Priority-wise tasks

![Priority-wise tasks](../charts/priority_bar.png)

The priority chart shows how much high-priority work the student has. In the
sample data, High is the largest group, which means the student should focus on
finishing those tasks first.

### 5.4 Completion over time

![Completion over time](../charts/completion_trend.png)

The line chart shows the cumulative number of completed tasks by completion
date. It helps the student see whether work is being finished regularly or only
at the last minute.

---

## 6. Phase 4 – Testing and Exception Handling

The application was tested with valid, invalid and boundary inputs. The full
table with 21 test cases is in `docs/Test_Cases.md`. The tests covered:

- Adding, viewing, searching, updating and deleting tasks.
- Empty task name.
- Invalid category and priority.
- Invalid dates such as `2026-13-40` and `2026-02-30`.
- Invalid and out-of-range menu choices.
- Non-numeric task IDs.
- Cancelling a delete.
- Missing data file.
- Corrupt rows in the CSV file.
- Wrong CSV columns.
- A read-only data file.
- Boundary cases such as a due date of today and a blank completion date.

All tests passed. The real terminal output for each case is saved in
`docs/output_traces/`. For example, the corrupt-file test shows three warnings
for three bad rows and still loads the two valid rows. The read-only test shows
the permission message and confirms that the task was not saved.

---

## 7. Phase 5 – Demonstration

To run the project:

```bash
pip install -r requirements.txt
python main.py
```

A short demonstration can follow this order:

1. Choose **2** to show the 10 sample tasks.
2. Choose **1** and add a new task.
3. Choose **3** and mark a pending task as completed.
4. Choose **5** and search for a task.
5. Choose **6** to show the productivity report.
6. Choose **7** to generate the four charts.
7. Choose **4** to delete a task and show the confirmation step.
8. Choose **8** to exit.

The repository contains:

- Source code: `main.py`, `task_manager.py`, `analysis.py`
- Sample records: `data/tasks.csv`
- Chart images: `charts/*.png`
- Code and output screenshots: `docs/screenshots/`
- Terminal evidence: `docs/output_traces/`
- Test inputs: `docs/demo_inputs/`
- Planning document: `docs/Phase1_Plan.md`
- Test cases: `docs/Test_Cases.md`
- This report: `docs/Report.md`

---

## 8. Results and Insights

The system works as one application and completes all six required features.
The sample run produced a 40% completion rate. The report and charts show that:

- The student has more Academic tasks than Personal or Project tasks.
- Three High priority tasks are still not completed.
- One task is overdue.
- Work was completed on 3, 4 and 6 December, which suggests that completion was
  not spread evenly across the week.

These insights can help the student plan the next day: finish the overdue Maths
test preparation first, then work on the remaining High priority tasks, and keep
some time for Personal tasks.

---

## 9. Limitations and Future Scope

The current version is intentionally simple. It stores data for one user in one
CSV file and does not include a login system. Dates must be typed in a fixed
format, and priority is selected manually.

In the future, the project can be improved by:

- Adding a Tkinter graphical interface.
- Sending reminders for tasks that are due soon.
- Using SQLite instead of CSV for a larger number of tasks.
- Adding weekly and monthly reports.
- Exporting the report as a PDF file.

---

## 10. Conclusion

The project meets the requirements of all five phases. It provides a complete
task-management flow, saves records safely, analyses productivity with Pandas,
and presents the results through clear Matplotlib charts. The error-handling
tests show that the application does not crash when the user enters bad data or
when the data file has a problem.

The project also helped in practising functions, dictionaries, loops, file
handling, date validation and basic data analysis in one connected application.

---

## Appendix A - Code Screenshots

### Main menu loop

![Main menu loop](screenshots/code_01_main.png)

The `main()` function loads the saved tasks, shows the menu and calls the
function selected by the user.

### Add task

![Add task function](screenshots/code_02_add_task.png)

The `add_task()` function asks for every field, validates the input and saves
the new record in the CSV file.

---

## Appendix B - Output Screenshots

### View all tasks

![View all tasks output](screenshots/output_01_view_tasks.png)

The task table shows the ID, name, category, priority, due date, status and
completion date for every record.

### Productivity report

![Productivity report output](screenshots/output_02_report.png)

The report shows 10 tasks, a 40% completion rate and the category and priority
breakdowns.
