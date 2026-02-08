# Data Model: Console Todo Application

## Overview
This document defines the data structures and relationships for the in-memory Python console todo application.

## Primary Entities

### Task Entity
The Task entity represents a single todo item in the application.

#### Attributes
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | String (UUID) | Yes | Unique identifier for the task |
| title | String | Yes | The title/description of the task |
| description | String | No | Optional detailed description of the task |
| status | String | Yes | Current status of the task ('pending', 'complete') |
| created_at | DateTime | Yes | Timestamp when the task was created |

#### Validation Rules
- **id**: Must be a valid UUID string
- **title**: Must be non-empty string, max length 255 characters
- **description**: Optional, max length 1000 characters
- **status**: Must be one of ['pending', 'complete']
- **created_at**: Must be a valid datetime object

#### State Transitions
- **Initial State**: 'pending' (default when created)
- **Transitions**:
  - 'pending' → 'complete' (when marked as done)
  - 'complete' → 'pending' (when unmarked)

#### Methods
- `to_dict()`: Convert task to dictionary representation
- `from_dict(data)`: Create task from dictionary representation
- `is_complete()`: Return boolean indicating completion status

### TodoList Collection
The TodoList represents the collection of all tasks in the application.

#### Attributes
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| tasks | List[Task] | Yes | Collection of Task objects |
| next_id | Integer | Yes | Counter for generating sequential IDs (alternative approach) |

#### Operations
- `add_task(task)`: Add a new task to the collection
- `get_task_by_id(task_id)`: Retrieve a task by its ID
- `get_all_tasks()`: Retrieve all tasks in the collection
- `update_task(task_id, updates)`: Update a task's properties
- `delete_task(task_id)`: Remove a task from the collection
- `toggle_task_status(task_id)`: Toggle a task between pending/complete

## Relationships

### Task Containment
- **Relationship**: TodoList contains 0..* Tasks
- **Cardinality**: One TodoList to Many Tasks
- **Multiplicity**: Each Task belongs to exactly one TodoList

## Data Access Patterns

### Query Patterns
1. **Get all tasks**: Retrieve entire task list for display
2. **Get task by ID**: Retrieve specific task for update/delete
3. **Filter by status**: Get only pending or complete tasks

### Modification Patterns
1. **Create task**: Add new task to collection
2. **Update task**: Modify existing task properties
3. **Delete task**: Remove task from collection
4. **Toggle status**: Change task completion status

## Serialization Format

### Internal Representation
Tasks are stored internally as Task class instances with the following structure:
```python
{
    "id": "uuid-string",
    "title": "task title",
    "description": "optional description",
    "status": "pending|complete",
    "created_at": "datetime-object"
}
```

### Display Format
When displaying tasks to the user, the following format is used:
```
[ID] Title [Status Indicator]
Description (if available)
```

## Constraints and Business Rules

### Uniqueness
- Each task must have a unique ID within the TodoList
- No two tasks may share the same ID

### Completeness
- Every task must have a title
- Every task must have a status ('pending' or 'complete')
- Every task must have a creation timestamp

### Consistency
- Task status can only be 'pending' or 'complete'
- Task IDs cannot be modified after creation
- Deleted tasks are permanently removed from the collection

## Performance Considerations

### Time Complexity
- **Add Task**: O(1) - append to list
- **Get Task by ID**: O(n) - linear search through list
- **Update Task**: O(n) - find by ID then update
- **Delete Task**: O(n) - find by ID then remove
- **Get All Tasks**: O(1) - return entire list

### Memory Usage
- Memory scales linearly with number of tasks
- Estimated ~1KB per task with typical data
- No additional indexing for in-memory implementation