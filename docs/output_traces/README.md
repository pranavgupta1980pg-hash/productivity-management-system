# Output Traces

This folder contains the real terminal output of the application for each
feature and each error case. The tests were run by sending the lines from
`docs/demo_inputs/` into `python main.py`.

Because the input was piped from a file, the typed values are **not echoed** in
the output. In a normal terminal the typed value appears after each prompt.
Open the matching input file to see exactly what was entered.

| Trace | What it shows |
|---|---|
| `01_add_task.txt` | Adding a valid task |
| `02_view_all_tasks.txt` | Viewing all 10 sample tasks |
| `03_search_task.txt` | Searching for an existing task and a missing task |
| `04_update_task.txt` | Updating a task status to Completed |
| `05_delete_task.txt` | Deleting a task with confirmation |
| `06_productivity_report.txt` | Full Pandas productivity report |
| `07_generate_charts.txt` | Generating the four chart images |
| `08_invalid_inputs.txt` | Invalid menu, empty name, bad category, bad priority, bad date |
| `09_missing_file.txt` | Missing data file and empty report |
| `10_corrupt_file.txt` | Corrupt rows are skipped with warnings |
| `11_boundary_inputs.txt` | Due date today, blank completion date, non-numeric ID |
| `12_delete_cancel.txt` | Delete cancelled by the user |
| `13_wrong_columns.txt` | CSV file with the wrong header |
| `14_permission_error.txt` | Read-only data file; save fails safely |
| `15_keyboard_interrupt.txt` | Ctrl+C stops the program without a traceback |
