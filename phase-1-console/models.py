import uuid
from datetime import datetime
from typing import Dict, Any, Optional


class TaskNotFoundError(Exception):
    """Raised when a task with the specified ID is not found"""
    pass


class InvalidTaskDataError(Exception):
    """Raised when task data is invalid"""
    pass


class ValidationError(Exception):
    """Raised when input validation fails"""
    pass


class Task:
    """
    Represents a single todo item in the application.

    Attributes:
        id: Unique identifier (UUID)
        title: Task title (required)
        description: Task description (optional)
        status: Task status ('pending' or 'complete')
        created_at: Creation timestamp
    """

    def __init__(self, title: str, description: str = "", status: str = "pending"):
        """
        Initialize a new Task instance

        Args:
            title: The task title (required)
            description: Additional task details (optional)
            status: Initial status, defaults to 'pending'

        Raises:
            InvalidTaskDataError: If title is empty or status is invalid
        """
        if not title or len(title.strip()) == 0:
            raise InvalidTaskDataError("Task title cannot be empty")

        if len(title) > 255:
            raise InvalidTaskDataError("Task title must be 255 characters or less")

        if status not in ['pending', 'complete']:
            raise InvalidTaskDataError("Status must be 'pending' or 'complete'")

        if len(description) > 1000:
            raise InvalidTaskDataError("Task description must be 1000 characters or less")

        self.id = str(uuid.uuid4())
        self.title = title.strip()
        self.description = description.strip() if description else ""
        self.status = status
        self.created_at = datetime.now()

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert task to dictionary representation

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """
        Create task from dictionary representation

        Args:
            data: Dictionary containing task data

        Returns:
            Task instance
        """
        task = cls.__new__(cls)
        task.id = data["id"]
        task.title = data["title"]
        task.description = data.get("description", "")
        task.status = data.get("status", "pending")
        task.created_at = datetime.fromisoformat(data["created_at"])
        return task

    def is_complete(self) -> bool:
        """
        Return True if task status is 'complete'

        Returns:
            True if task is complete, False otherwise
        """
        return self.status == 'complete'

    def toggle_status(self):
        """
        Toggle task status between 'pending' and 'complete'
        """
        if self.status == 'pending':
            self.status = 'complete'
        else:
            self.status = 'pending'