# API Contract: Console Todo Application

## Overview
This document defines the API contracts for the in-memory Python console todo application. Since this is a console application, the "API" refers to the internal interfaces between components and the command-line interface.

## Component Interfaces

### Task Model Interface
The Task class defines the structure and behavior of individual todo items.

#### Properties
```python
id: str          # Unique identifier (UUID)
title: str       # Task title (required)
description: str # Task description (optional)
status: str      # Task status ('pending' or 'complete')
created_at: datetime  # Creation timestamp
```

#### Methods
```python
def __init__(self, title: str, description: str = "", status: str = "pending"):
    """Initialize a new Task instance"""

def to_dict(self) -> dict:
    """Convert task to dictionary representation"""

@classmethod
def from_dict(cls, data: dict) -> Task:
    """Create task from dictionary representation"""

def is_complete(self) -> bool:
    """Return True if task status is 'complete'"""

def toggle_status(self):
    """Toggle task status between 'pending' and 'complete'"""
```

### TodoManager Interface
The TodoManager class handles all business logic for task operations.

#### Methods
```python
def __init__(self):
    """Initialize TodoManager with empty task list"""

def add_task(self, title: str, description: str = "") -> Task:
    """Add a new task and return the created Task object"""

def get_task(self, task_id: str) -> Optional[Task]:
    """Retrieve a task by its ID, return None if not found"""

def get_all_tasks(self) -> List[Task]:
    """Return all tasks in the collection"""

def update_task(self, task_id: str, title: str = None, description: str = None) -> bool:
    """Update task properties, return True if successful, False if task not found"""

def delete_task(self, task_id: str) -> bool:
    """Delete a task by ID, return True if successful, False if task not found"""

def toggle_task_status(self, task_id: str) -> bool:
    """Toggle task status, return True if successful, False if task not found"""

def get_tasks_by_status(self, status: str) -> List[Task]:
    """Return tasks filtered by status"""
```

## Command-Line Interface

### Command Structure
The application accepts commands in the following format:

#### Interactive Mode Commands
```
add <title> [description]         # Add a new task
list                             # List all tasks
update <id> --title [title] --description [description]  # Update a task
delete <id>                      # Delete a task
complete <id>                    # Mark task as complete
pending <id>                     # Mark task as pending
help                             # Show help information
exit                             # Exit the application
```

#### Command-Line Argument Mode
```
python main.py add --title <title> --description [description]
python main.py list
python main.py update --id <id> --title [title] --description [description]
python main.py delete --id <id>
python main.py complete --id <id>
python main.py pending --id <id>
python main.py --help
```

### Command Parameters

#### Add Command
- `title`: Required string, the task title
- `description`: Optional string, additional task details

#### Update Command
- `id`: Required string, the task ID
- `--title`: Optional string, new title
- `--description`: Optional string, new description

#### Delete, Complete, Pending Commands
- `id`: Required string, the task ID

## Error Handling Contract

### Error Types
The application defines the following error types:

```python
class TaskNotFoundError(Exception):
    """Raised when a task with the specified ID is not found"""

class InvalidTaskDataError(Exception):
    """Raised when task data is invalid"""

class ValidationError(Exception):
    """Raised when input validation fails"""
```

### Error Responses
All operations that can fail should return appropriate error messages:

- `add_task()` raises `InvalidTaskDataError` if title is empty
- `get_task()`, `update_task()`, `delete_task()`, `toggle_task_status()` raise `TaskNotFoundError` if task ID not found
- Methods return boolean values to indicate success/failure where appropriate

## Return Types

### Success Responses
- `add_task()`: Returns the created `Task` object
- `get_task()`: Returns the `Task` object or `None`
- `get_all_tasks()`: Returns `List[Task]`
- `get_tasks_by_status()`: Returns `List[Task]`
- Boolean methods: Return `True` for success, `False` for failure

### Error Responses
- Raise appropriate exceptions as defined above
- Display user-friendly error messages in the CLI layer

## Validation Rules

### Task Creation
- Title must be a non-empty string (1-255 characters)
- Description can be empty or up to 1000 characters
- Status must be either 'pending' or 'complete'

### Task Updates
- ID must exist in the collection
- Updated title must conform to creation rules if provided
- Other fields remain unchanged if not specified

### Task Deletion
- ID must exist in the collection
- Operation succeeds silently if successful