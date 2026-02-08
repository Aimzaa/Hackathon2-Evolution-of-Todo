# Console Todo Application

A simple in-memory console todo application built with Python 3.13.

## Features

- Add, view, update, delete, and mark tasks as complete
- Interactive command-line interface
- Command-line arguments support
- In-memory storage (data is lost when the app exits)

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Navigate to the project directory:
   ```bash
   cd phase-1-console
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Usage

### Interactive Mode

Run the application without arguments to start the interactive mode:

```bash
uv run main.py
```

Then use the following commands:
- `add [title] [description]` - Add a new task
- `view` - List all tasks
- `update [id] [new_title] [new_desc]` - Update a task
- `done [id]` - Mark task as complete
- `pending [id]` - Mark task as pending
- `delete [id]` - Delete a task
- `help` - Show available commands
- `exit` - Exit the application

### Command-Line Arguments Mode

Use command-line arguments to perform operations directly:

```bash
# Add a task
uv run main.py add --title "My Task" --description "Task details"

# List all tasks
uv run main.py list

# Update a task
uv run main.py update --id <task-id> --title "New Title"

# Delete a task
uv run main.py delete --id <task-id>

# Mark task as complete
uv run main.py complete --id <task-id>

# Mark task as pending
uv run main.py pending --id <task-id>
```

## Development

### Running Tests

To run the tests:

```bash
uv run pytest tests/
```

### Project Structure

```
phase-1-console/
├── pyproject.toml       # Project configuration and dependencies
├── main.py              # App entry point and CLI logic
├── todo_manager.py      # Business logic for CRUD operations
├── models.py            # Task data structure definition
└── tests/
    ├── test_models.py   # Unit tests for Task model
    ├── test_todo_manager.py  # Unit tests for TodoManager
    └── test_cli.py      # Integration tests for CLI functionality
```

## Architecture

The application follows a simplified Controller-Service-Repository pattern:

- **main.py**: Handles CLI input/output and user interaction (Controller)
- **todo_manager.py**: Contains business logic for task operations (Service)
- **models.py**: Defines the Task data structure (Model)