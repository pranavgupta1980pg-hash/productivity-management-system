# Phase 4 – Test Cases and Results

All tests were run from the project folder with `python main.py`.
The input files are in `docs/demo_inputs/` and the real terminal output is in
`docs/output_traces/`.

| ID | Test | Input Used | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC01 | Add a valid task | Name, description, Academic, High, `2026-12-15`, Pending | Task is added with ID 11 and saved | "Task added successfully. Task ID: 11" | Pass |
| TC02 | Add a task with an empty name | Press Enter for task name, then a valid name | Error message and ask again | "This field cannot be empty. Please try again." | Pass |
| TC03 | Enter an invalid category | `WrongCategory`, then `Personal` | Error message and ask again | "Invalid choice..." then accepted `Personal` | Pass |
| TC04 | Enter an invalid priority | `Urgent`, then `Low` | Error message and ask again | "Invalid choice..." then accepted `Low` | Pass |
| TC05 | Enter an invalid date | `2026-13-40`, then `2026-12-20` | Date error and ask again | "Invalid date. Please use YYYY-MM-DD..." | Pass |
| TC06 | Enter an invalid menu choice | `abc` | Error message and show menu again | "Invalid menu choice. Please enter a number from 1 to 8." | Pass |
| TC07 | Enter an out-of-range menu choice | `9` | Error message and show menu again | Same invalid choice message | Pass |
| TC08 | Search for an existing task | `Python` | Matching task is displayed | 1 matching task shown | Pass |
| TC09 | Search for a missing task | `zzz` | "No tasks found" message | "No tasks found for 'zzz'." | Pass |
| TC10 | Update a task status | Task ID `2`, new status `Completed`, blank completion date | Status changes and today's date is saved | "Task updated successfully." | Pass |
| TC11 | Delete a task and confirm | Task ID `10`, answer `y` | Task is removed and saved | "Task deleted successfully." | Pass |
| TC12 | Cancel a delete | Task ID `4`, answer `n` | Task is not deleted | "Delete cancelled." and task remains | Pass |
| TC13 | Enter a non-numeric task ID | `abc`, then blank | Warning and cancel update | "Task ID must be a number." then "Update cancelled." | Pass |
| TC14 | Run when the data file is missing | Delete `data/tasks.csv`, then view tasks and report | New file is created; no crash | "Task file not found. A new empty data file will be created." | Pass |
| TC15 | Load a file with corrupt rows | A file with a bad priority, bad date and bad ID | Bad rows are skipped; good rows load | 3 warnings, 2 valid tasks loaded | Pass |
| TC16 | View report with no tasks | Empty task list, choose report | Friendly message, no crash | "No tasks found. Add some tasks first." | Pass |
| TC17 | Boundary date: due date today | `2026-12-07` | Date is accepted | Task added successfully | Pass |
| TC18 | Boundary: Completed with blank completion date | Status `Completed`, blank date | Today's date is filled in | Completed On = `2026-12-07` | Pass |
| TC19 | Data file has wrong columns | Header with only `id,name,priority` | Missing columns are reported; program starts empty | Missing columns listed, 0 tasks loaded | Pass |
| TC20 | Data file is read-only | Make `tasks.csv` read-only, add a task | Permission error; task is not saved | "permission denied while saving" and task rolled back | Pass |
| TC21 | Press Ctrl+C while running | Ctrl+C at the menu | Program exits without a traceback | "Program stopped by the user. Goodbye!" | Pass |

## Boundary and Invalid Inputs Covered

- Empty text where text is required
- Wrong category spelling
- Wrong priority spelling
- Impossible date (`2026-13-40`, `2026-02-30`)
- Non-numeric task ID
- Out-of-range menu number
- Empty task list
- Missing data file
- Wrong CSV header
- Corrupt CSV rows
- Read-only data file
- Blank completion date (auto-filled with today)

## Test Evidence

| Test(s) | Trace file |
|---|---|
| TC01 | `docs/output_traces/01_add_task.txt` |
| TC02–TC07, TC17–TC18 | `docs/output_traces/08_invalid_inputs.txt`, `11_boundary_inputs.txt` |
| TC08–TC09 | `docs/output_traces/03_search_task.txt` |
| TC10 | `docs/output_traces/04_update_task.txt` |
| TC11–TC12 | `docs/output_traces/05_delete_task.txt`, `12_delete_cancel.txt` |
| TC13–TC18 | `docs/output_traces/11_boundary_inputs.txt` |
| TC14, TC16 | `docs/output_traces/09_missing_file.txt` |
| TC15 | `docs/output_traces/10_corrupt_file.txt` |
| TC19 | `docs/output_traces/13_wrong_columns.txt` |
| TC20 | `docs/output_traces/14_permission_error.txt` |
| TC21 | `docs/output_traces/15_keyboard_interrupt.txt` |
