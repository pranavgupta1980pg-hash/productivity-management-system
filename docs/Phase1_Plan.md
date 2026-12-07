# Phase 1 – Task Management Design and Planning

## 1. Aim

The aim of this project is to build a simple Productivity Management System for
a BCA student. The student can add daily academic and personal tasks, update
them, mark them as completed, and see how productive they have been.

The project is not only a to-do list. It also calculates a productivity summary
and draws charts from the saved task records.

## 2. User and Use Case

The main user is a college student who wants to manage:

- Assignments and lab records
- Test preparation
- Project work
- Personal work such as exercise and reading

The student opens the program, chooses an option from the menu, and the program
saves every change in a CSV file. When the student opens the program again, the
old tasks are loaded automatically.

## 3. Task Fields

Each task stores the following information:

| Field | Data Type | Example | Why it is needed |
|---|---|---|---|
| `task_id` | Integer | `1` | Identifies each task uniquely |
| `name` | Text | `Complete Python assignment` | Short title of the task |
| `description` | Text | `Submit the file handling assignment.` | Extra details |
| `category` | Text | `Academic` | Groups similar tasks |
| `priority` | Text | `High` | Shows which task is more important |
| `due_date` | Date | `2026-12-05` | Deadline for the task |
| `status` | Text | `Completed` | Shows the current progress |
| `completed_on` | Date or blank | `2026-12-04` | Used for the completion trend chart |

The task ID is generated automatically from the highest existing ID plus one.
The user does not type it.

## 4. Categories

| Category | Meaning |
|---|---|
| Academic | Assignments, tests, labs and revision |
| Personal | Exercise, reading, household work and other personal tasks |
| Project | Coding projects, portfolio work and group projects |
| Other | Any task that does not fit the above categories |

The user types a category name. The program accepts only the four categories
above (case-insensitive), so the saved data stays clean.

## 5. Priority Rules

| Priority | Rule used by the student |
|---|---|
| High | Important submission or deadline within two days. Do this first. |
| Medium | Should be finished this week but is not urgent today. |
| Low | Flexible task that can be moved to another day. |

The program does not calculate priority automatically. The student selects it,
and the value is checked against the three allowed options.

## 6. Status Rules

The status can be:

- **Pending** – not started yet
- **In Progress** – work has started but is not finished
- **Completed** – work is finished

When the student marks a task as Completed, the program asks for a completion
date. If the date is left blank, today's date is used. If a completed task is
changed back to Pending or In Progress, the completion date is cleared.

## 7. Storage Method

Task records are stored in a CSV file: `data/tasks.csv`.

CSV was chosen because:

- It is easy to read and edit.
- It can be opened in Excel.
- Python's `csv` module can read and write it without extra libraries.
- Pandas can load it directly for analysis.

### File format

```
task_id,name,description,category,priority,due_date,status,completed_on
1,Complete Python assignment,Submit the Python file handling assignment.,Academic,High,2026-12-05,Completed,2026-12-04
```

The first line is the header. Every other line is one task. If the file does not
exist, the program creates it with the correct header.

## 8. Application Flow

```
Start
  |
  v
Load data/tasks.csv
  |
  v
Show main menu
  |
  +--> 1. Add task --------> validate input -> save -> menu
  +--> 2. View tasks ------> display table -> menu
  +--> 3. Update task -----> choose ID and field -> save -> menu
  +--> 4. Delete task -----> confirm -> save -> menu
  +--> 5. Search task -----> show matches -> menu
  +--> 6. Report ----------> Pandas summary -> menu
  +--> 7. Charts ----------> save PNG files -> menu
  +--> 8. Exit ------------> close program
```

## 9. Expected Output

### Productivity report

The report should show:

- Total tasks
- Completed, pending and in-progress counts
- Completion percentage
- Category-wise task counts
- Priority-wise task counts
- Overdue tasks
- Two or three short insights

### Charts

1. Pie chart: completed vs pending vs in-progress tasks
2. Bar chart: tasks in each category
3. Bar chart: high, medium and low priority tasks
4. Line chart: cumulative task completion over time

All charts should have a title, axis labels and value labels where useful.

## 10. Error Cases to Handle

- User enters an invalid date.
- User enters an incorrect priority or category.
- User enters an invalid menu choice.
- User enters a non-numeric task ID.
- The data file does not exist.
- The data file has the wrong columns.
- A row in the data file has bad data.
- The data file cannot be saved because of a permission error.
- The user presses Ctrl+C to stop the program.

## 11. Scope and Assumptions

- The application is for one user on one computer.
- The date format is always `YYYY-MM-DD`.
- Task IDs are numbers and are generated by the program.
- The CSV file is the only storage; there is no database or login.
- Charts are saved as PNG files in the `charts/` folder.
