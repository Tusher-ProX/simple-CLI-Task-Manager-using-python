# Task Manager (CLI)

A simple command-line Task Manager built with Python and Pydantic. Tasks are stored persistently in a local `task.json` file.

## Features

- Add a task (title, optional description, status)
- Update an existing task
- Delete a task
- Mark a task's status (Done / In Progress / NOT Done)
- List all tasks
- List only Completed / In Progress / Uncompleted tasks

## Project Structure

```
.
├── main.py                 # Entry point - menu loop
├── tasks.py                # Task operations (add, update, delete, list, mark)
├── database_manage.py      # Reads/writes task.json
├── task_model.py           # Pydantic models (Task, TaskStatus, TaskID)
├── utils.py                 # User input helpers
├── task.json                # Local task storage (auto-created)
└── config.py, __init__.py   # Placeholders
```

## Requirements

- Python 3.10+
- `pydantic`

Install dependency:
```bash
pip install pydantic
```

## Running

```bash
python main.py
```

You'll see a menu:
```
1. Add Task
2. Update Task
3. Delete Task
4. Mark Task
5. List of Task
6. Completed Tasks
7. In Progress Tasks
8. Uncomplete Tasks
9. Exit Programe
```

Enter a number and follow the prompts. The program loops back to the menu after every action until you choose `9` to exit.

## Data Storage

All tasks are saved in `task.json` in the same folder, in the form:
```json
{
    "1": {
        "title": "Buy Milk",
        "description": "2 Liter",
        "status": "NOT Done"
    }
}
```
Tasks persist across runs — the file is only rewritten when you add, update, delete, or mark a task.

## How It Works

- **Add**: `create_task()` inserts a task under a fresh ID (from `get_maxID()`), without requiring the ID to already exist.
- **Update / Mark / Delete**: `dump_task()` requires the given ID to already exist in `task.json`; if not, it prints `Task doesn't Exit` and does nothing.
- **List**: `print_task()` reads all tasks and filters by status when needed.
- **ID input**: `input_id()` validates the entered Task ID through the `TaskID` Pydantic model, retrying once on invalid (non-numeric) input.

## Known Limitations

- If the Task ID is invalid twice in a row (non-numeric both times), the program will crash — there's only one retry.
- `config.py` and `__init__.py` are currently empty placeholders with no functionality wired in.
