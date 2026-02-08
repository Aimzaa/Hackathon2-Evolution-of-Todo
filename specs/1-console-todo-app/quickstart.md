# Quickstart Guide: Console Todo Application

## Prerequisites
- Python 3.13 or higher
- UV package manager installed
- Basic command line familiarity

## Setup Instructions

### 1. Clone or Navigate to Project Directory
```bash
cd /path/to/Evolution-of-Todo
```

### 2. Install Dependencies
```bash
cd phase-1-console
uv init
uv add # Add any required dependencies if needed
```

### 3. Verify Installation
```bash
python main.py --help
```

## Basic Usage

### Running the Application
The application supports both command-line arguments and interactive mode:

#### Interactive Mode
```bash
python main.py
```
This will start the interactive console where you can enter commands.

#### Command-Line Arguments Mode
```bash
python main.py add --title "My Task" --description "Task details"
python main.py list
python main.py complete --id <task-id>
python main.py delete --id <task-id>
```

## Available Commands

### Add a New Task
```bash
# Interactive mode
add "Task Title" "Optional Description"

# Command-line mode
python main.py add --title "Task Title" --description "Optional Description"
```

### List All Tasks
```bash
# Interactive mode
list

# Command-line mode
python main.py list
```

### Update a Task
```bash
# Interactive mode
update <task-id> --title "New Title" --description "New Description"

# Command-line mode
python main.py update --id <task-id> --title "New Title" --description "New Description"
```

### Delete a Task
```bash
# Interactive mode
delete <task-id>

# Command-line mode
python main.py delete --id <task-id>
```

### Mark Task as Complete
```bash
# Interactive mode
complete <task-id>

# Command-line mode
python main.py complete --id <task-id>
```

### Mark Task as Pending
```bash
# Interactive mode
pending <task-id>

# Command-line mode
python main.py pending --id <task-id>
```

### Exit the Application
```bash
# Interactive mode
exit
```

## Example Workflow

### 1. Start the Application
```bash
python main.py
```

### 2. Add Some Tasks
```
add "Buy groceries" "Need to buy milk and bread"
add "Finish report" "Complete the quarterly report"
add "Call dentist" "Schedule appointment for next week"
```

### 3. View All Tasks
```
list
```
Expected output:
```
Tasks:
1. [ ] Buy groceries - Need to buy milk and bread
2. [ ] Finish report - Complete the quarterly report
3. [ ] Call dentist - Schedule appointment for next week
```

### 4. Mark a Task as Complete
```
complete 1
```

### 5. View Updated List
```
list
```
Expected output:
```
Tasks:
1. [x] Buy groceries - Need to buy milk and bread
2. [ ] Finish report - Complete the quarterly report
3. [ ] Call dentist - Schedule appointment for next week
```

### 6. Update a Task
```
update 2 --title "Submit quarterly report"
```

### 7. Delete a Task
```
delete 3
```

### 8. Exit
```
exit
```

## Troubleshooting

### Common Issues

#### Issue: Python 3.13 not found
**Solution**: Install Python 3.13 or higher from python.org

#### Issue: UV not installed
**Solution**: Install UV with pip:
```bash
pip install uv
```

#### Issue: Command not recognized
**Solution**: Ensure you're in the phase-1-console directory when running commands

#### Issue: Invalid task ID
**Solution**: Use `list` command to see valid task IDs before performing operations

## Development Mode

### Running Tests
```bash
cd phase-1-console
python -m pytest tests/
```

### Adding New Features
1. Create feature branch: `git checkout -b feature/new-feature`
2. Implement changes following the existing architecture
3. Add tests for new functionality
4. Submit pull request for review

## Architecture Overview

The application follows a simple Controller-Service-Repository pattern:

- **main.py**: Handles CLI input/output and user interaction
- **todo_manager.py**: Contains business logic for task operations
- **models.py**: Defines the Task data structure
- **tests/**: Contains unit and integration tests

## Configuration

The application has no external configuration files. All settings are managed through the code structure. The in-memory storage means data is not persisted between application runs.