import pytest
from models import Task, InvalidTaskDataError


class TestTask:
    """Test cases for the Task model"""

    def test_create_task_with_valid_data(self):
        """Test creating a task with valid data"""
        task = Task("Test Title", "Test Description")

        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.status == "pending"
        assert task.id is not None
        assert len(task.id) > 0
        assert not task.is_complete()

    def test_create_task_with_default_values(self):
        """Test creating a task with minimal data"""
        task = Task("Test Title")

        assert task.title == "Test Title"
        assert task.description == ""
        assert task.status == "pending"

    def test_create_task_without_title_raises_error(self):
        """Test that creating a task without a title raises an error"""
        with pytest.raises(InvalidTaskDataError):
            Task("")

    def test_create_task_with_empty_title_raises_error(self):
        """Test that creating a task with an empty title raises an error"""
        with pytest.raises(InvalidTaskDataError):
            Task("   ")

    def test_create_task_with_long_title_raises_error(self):
        """Test that creating a task with a too-long title raises an error"""
        long_title = "t" * 256
        with pytest.raises(InvalidTaskDataError):
            Task(long_title)

    def test_create_task_with_invalid_status_raises_error(self):
        """Test that creating a task with an invalid status raises an error"""
        with pytest.raises(InvalidTaskDataError):
            Task("Test Title", "Test Description", "invalid_status")

    def test_toggle_status_changes_pending_to_complete(self):
        """Test that toggling status changes pending to complete"""
        task = Task("Test Title")

        assert task.status == "pending"
        task.toggle_status()
        assert task.status == "complete"

    def test_toggle_status_changes_complete_to_pending(self):
        """Test that toggling status changes complete to pending"""
        task = Task("Test Title", status="complete")

        assert task.status == "complete"
        task.toggle_status()
        assert task.status == "pending"

    def test_is_complete_returns_true_for_complete_tasks(self):
        """Test that is_complete returns True for complete tasks"""
        task = Task("Test Title", status="complete")

        assert task.is_complete()

    def test_is_complete_returns_false_for_pending_tasks(self):
        """Test that is_complete returns False for pending tasks"""
        task = Task("Test Title", status="pending")

        assert not task.is_complete()

    def test_to_dict_returns_correct_format(self):
        """Test that to_dict returns the correct format"""
        task = Task("Test Title", "Test Description")
        task_dict = task.to_dict()

        assert isinstance(task_dict, dict)
        assert "id" in task_dict
        assert "title" in task_dict
        assert "description" in task_dict
        assert "status" in task_dict
        assert "created_at" in task_dict

        assert task_dict["title"] == "Test Title"
        assert task_dict["description"] == "Test Description"
        assert task_dict["status"] == "pending"

    def test_from_dict_creates_correct_task(self):
        """Test that from_dict creates a correct task"""
        original_task = Task("Test Title", "Test Description")
        task_dict = original_task.to_dict()
        new_task = Task.from_dict(task_dict)

        assert new_task.title == original_task.title
        assert new_task.description == original_task.description
        assert new_task.status == original_task.status
        assert new_task.id == original_task.id