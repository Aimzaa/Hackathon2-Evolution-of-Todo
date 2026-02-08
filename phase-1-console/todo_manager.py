from typing import List, Optional, Dict, Any
from models import Task, TaskNotFoundError, InvalidTaskDataError


class TodoManager:
    """
    Handles all business logic for task operations.
    """

    def __init__(self):
        """Initialize TodoManager with empty task list"""
        self.tasks: List[Task] = []

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task and return the created Task object

        Args:
            title: The task title
            description: Optional task description

        Returns:
            The newly created Task object

        Raises:
            InvalidTaskDataError: If title is invalid
        """
        task = Task(title=title, description=description)
        self.tasks.append(task)
        return task

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Retrieve a task by its ID, return None if not found

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """
        Return all tasks in the collection

        Returns:
            List of all Task objects
        """
        return self.tasks.copy()

    def update_task(self, task_id: str, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update task properties, return True if successful, False if task not found

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if update was successful, False if task not found
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        if title is not None:
            if not title or len(title.strip()) == 0:
                raise InvalidTaskDataError("Task title cannot be empty")
            if len(title) > 255:
                raise InvalidTaskDataError("Task title must be 255 characters or less")
            task.title = title.strip()

        if description is not None:
            if len(description) > 1000:
                raise InvalidTaskDataError("Task description must be 1000 characters or less")
            task.description = description.strip()

        return True

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by ID, return True if successful, False if task not found

        Args:
            task_id: ID of the task to delete

        Returns:
            True if deletion was successful, False if task not found
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False

    def toggle_task_status(self, task_id: str) -> bool:
        """
        Toggle task status, return True if successful, False if task not found

        Args:
            task_id: ID of the task to toggle

        Returns:
            True if toggle was successful, False if task not found
        """
        task = self.get_task(task_id)
        if task is None:
            return False

        task.toggle_status()
        return True

    def get_tasks_by_status(self, status: str) -> List[Task]:
        """
        Return tasks filtered by status

        Args:
            status: The status to filter by ('pending' or 'complete')

        Returns:
            List of Task objects with the specified status
        """
        if status not in ['pending', 'complete']:
            raise ValueError("Status must be 'pending' or 'complete'")

        return [task for task in self.tasks if task.status == status]