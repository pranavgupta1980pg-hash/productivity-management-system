# Screenshots

These screenshots were generated from the actual source files and the real
terminal output traces in `docs/output_traces/`.

## Code Screenshots

### Main menu loop - `main.py`

![Main menu loop](screenshots/code_01_main.png)

The `main()` function loads the saved tasks, shows the menu and calls the
correct function for the user's choice.

### Add task - `task_manager.py`

![Add task function](screenshots/code_02_add_task.png)

The `add_task()` function asks for each field, validates the input and saves
the new record to the CSV file.

### Loading tasks and handling file errors - `task_manager.py`

![Load tasks function](screenshots/code_03_load_tasks.png)

The `load_tasks()` function creates a missing file, checks the columns and
skips corrupt rows with a warning.

### Productivity report - `analysis.py`

![Productivity report function](screenshots/code_04_report.png)

The `productivity_report()` function uses Pandas to calculate task counts,
category totals, priority totals, overdue tasks and short insights.

### Generating charts - `analysis.py`

![Generate charts function](screenshots/code_05_charts.png)

The `generate_charts()` function creates the status pie chart, category bar
chart, priority bar chart and completion trend line chart.

## Output Screenshots

### View all tasks

![View all tasks output](screenshots/output_01_view_tasks.png)

The table shows the task ID, name, category, priority, due date, status and
completion date.

### Productivity report

![Productivity report output](screenshots/output_02_report.png)

The report shows 10 tasks with a 40% completion rate and the category and
priority breakdowns.

### Invalid input handling

![Invalid input handling output](screenshots/output_03_invalid_inputs.png)

The program shows clear messages for an invalid menu choice, an empty task
name, a wrong category, a wrong priority and an invalid date.
