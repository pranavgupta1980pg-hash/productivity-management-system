# Productivity Management System

A simple menu-driven Python project for **BCA Semester 1**. It helps a student
manage daily tasks, save them in a CSV file, analyse productivity with Pandas,
and generate charts with Matplotlib.

This is one complete application. All features run from `main.py`.

---

## Features

1. **Add New Task** – task name, description, category, priority, due date and status.
2. **View All Tasks** – shows every task in a neat table.
3. **Update Task** – change the name, description, category, priority, due date or status.
4. **Delete Task** – delete a task after a yes/no confirmation.
5. **Search Task** – search by name, category, priority, status or task ID.
6. **View Productivity Report** – total, completed, pending and in-progress tasks,
   completion rate, category counts, priority counts, overdue tasks and short insights.
7. **Generate Charts** – saves four labelled charts as PNG files.
8. **Exit** – closes the application safely.

The application also validates input and handles missing files, wrong file
columns, corrupt rows, invalid dates, invalid menu choices and permission errors.

---

## Project Structure

```
productivity-management-system/
├── main.py                  # menu and program flow
├── task_manager.py          # task operations and CSV file handling
├── analysis.py              # Pandas report and Matplotlib charts
├── data/
│   └── tasks.csv            # sample task records
├── charts/                  # generated chart images
├── docs/
│   ├── Phase1_Plan.md       # planning document
│   ├── Test_Cases.md        # test cases and results
│   ├── Report.md            # final project report (Markdown)
│   ├── Report.pdf           # printable PDF version with charts
│   ├── Screenshots.md       # all code and output screenshots
│   ├── screenshots/         # code and terminal screenshots
│   ├── demo_inputs/         # inputs used for each demo
│   └── output_traces/       # real terminal output for each feature
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Requirements

- Python 3.10 or newer
- Pandas
- Matplotlib

Install the libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Open a terminal in the project folder and run:

```bash
python main.py
```

On Windows, if `python` does not work, try:

```bash
py main.py
```

The menu appears in the terminal. Type a number from `1` to `8` and press Enter.

```
====================================
     PRODUCTIVITY MANAGEMENT SYSTEM
====================================
1. Add New Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Search Task
6. View Productivity Report
7. Generate Charts
8. Exit
Enter your choice (1-8):
```

---

## Task Fields

| Field | Example | Rule |
|---|---|---|
| Task ID | `1` | Generated automatically |
| Task Name | `Complete Python assignment` | Cannot be empty |
| Description | `Submit the file handling assignment.` | Optional |
| Category | `Academic` | Academic, Personal, Project or Other |
| Priority | `High` | High, Medium or Low |
| Due Date | `2026-12-05` | Valid date in `YYYY-MM-DD` format |
| Status | `Completed` | Pending, In Progress or Completed |
| Completed On | `2026-12-04` | Added when the task is completed |

The 10 sample tasks are stored in [`data/tasks.csv`](data/tasks.csv).

---

## Sample Productivity Report

This is the real output from the sample data:

```
========= PRODUCTIVITY REPORT =========
Total Tasks       : 10
Completed Tasks   : 4
Pending Tasks     : 4
In Progress       : 2
Completion Rate   : 40.0%

Category-wise Tasks:
  Academic    : 5
  Personal    : 3
  Project     : 2

Priority-wise Tasks:
  High        : 4
  Medium      : 3
  Low         : 3

Overdue Tasks     : 1
Overdue task names:
  - Prepare for Maths test

Insights:
  - Most tasks are in the 'Academic' category.
  - High priority tasks not completed: 3
  - Average progress. Try to finish pending tasks.
=======================================
```

---

## Charts

Select option **7** to create these charts. They are saved in the `charts/` folder.

### Completed vs pending tasks

![Completed vs pending tasks](charts/status_pie.png)

### Tasks in each category

![Tasks in each category](charts/category_bar.png)

### High, medium and low priority tasks

![Priority-wise tasks](charts/priority_bar.png)

### Task completion over time

![Task completion over time](charts/completion_trend.png)

---

## Screenshots

### Main menu and program loop

![Main menu loop](docs/screenshots/code_01_main.png)

### Add task code

![Add task function](docs/screenshots/code_02_add_task.png)

### View all tasks output

![View all tasks output](docs/screenshots/output_01_view_tasks.png)

### Productivity report output

![Productivity report output](docs/screenshots/output_02_report.png)

All code and output screenshots are available in
[`docs/Screenshots.md`](docs/Screenshots.md).

---

## Testing and Error Handling

The application was tested with valid, invalid and boundary inputs.
The full table is in [`docs/Test_Cases.md`](docs/Test_Cases.md).

| Situation | How the program handles it |
|---|---|
| Empty task name | Shows a message and asks again |
| Wrong category or priority | Shows the valid options and asks again |
| Invalid date (`2026-13-40`) | Shows the correct date format and asks again |
| Invalid menu choice (`abc` or `9`) | Shows an error and displays the menu again |
| Non-numeric task ID | Says the ID must be a number |
| Data file is missing | Creates a new file with the correct columns |
| Data file has wrong columns | Displays the missing columns and starts empty |
| Data row is corrupt | Skips that row and shows a warning |
| File cannot be saved | Shows a permission message and undoes the change |
| User presses Ctrl+C | Exits without a traceback |

Real terminal output for all of these cases is saved in
[`docs/output_traces/`](docs/output_traces/).
The matching inputs are in [`docs/demo_inputs/`](docs/demo_inputs/).
When input is piped into the program, the typed text is not echoed, so read the
input file next to each output trace to see what was entered.

---

## Phase-wise Work

| Phase | Work Done | Evidence |
|---|---|---|
| Phase 1 – Planning | Task fields, categories, priority rules, storage design and expected output | [`docs/Phase1_Plan.md`](docs/Phase1_Plan.md) |
| Phase 2 – Implementation | Add, view, search, update, delete and CSV save/load | `main.py`, `task_manager.py`, traces 01–05 |
| Phase 3 – Analysis | Pandas summary, insights and four Matplotlib charts | `analysis.py`, `charts/`, traces 06–07 |
| Phase 4 – Testing | Valid, invalid and boundary tests with exception handling | [`docs/Test_Cases.md`](docs/Test_Cases.md), traces 08–14 |
| Phase 5 – Final | README, report, sample records, charts and output traces | [`docs/Report.md`](docs/Report.md), [`docs/Report.pdf`](docs/Report.pdf) |

---

## Report

The final report is available in two formats:

- [Report.md](docs/Report.md) – easy to read on GitHub
- [Report.pdf](docs/Report.pdf) – printable version with page numbers and charts

---

## Limitations

- It is a single-user application and stores data only on the local computer.
- Due dates must be typed in `YYYY-MM-DD` format.
- Priority is selected by the user; it is not calculated automatically.
- Charts are saved as image files instead of opening in a window.
- There is no login system or database.

## Future Improvements

- Add a graphical interface with Tkinter.
- Add reminders for tasks that are due soon.
- Store data in SQLite for larger task lists.
- Add weekly and monthly productivity summaries.
- Export reports to PDF.
