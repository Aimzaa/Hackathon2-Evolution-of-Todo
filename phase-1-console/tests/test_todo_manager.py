import pytest
from todo_manager import TodoManager
from models import Task, InvalidTaskDataError


class TestTodoManager:
    """Test cases for the TodoManager class"""

    def test_initial_state(self):
        """Test that TodoManager starts with an empty task list"""
        manager = TodoManager()

        assert len(manager.get_all_tasks()) == 0

    def test_add_task_creates_new_task(self):
        """Test that adding a task creates a new task"""
        manager = TodoManager()

        task = manager.add_task("Test Title", "Test Description")

        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.status == "pending"
        assert len(manager.get_all_tasks()) == 1

    def test_get_all_tasks_returns_all_added_tasks(self):
        """Test that get_all_tasks returns all added tasks"""
        manager = TodoManager()

        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")

        tasks = manager.get_all_tasks()

        assert len(tasks) == 3

    def test_get_task_by_id_returns_correct_task(self):
        """Test that get_task returns the correct task by ID"""
        manager = TodoManager()

        task = manager.add_task("Test Title")
        retrieved_task = manager.get_task(task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title

    def test_get_task_by_nonexistent_id_returns_none(self):
        """Test that get_task returns None for non-existent IDs"""
        manager = TodoManager()

        retrieved_task = manager.get_task("non-existent-id")

        assert retrieved_task is None

    def test_update_existing_task_modifies_properties(self):
        """Test that updating an existing task modifies its properties"""
        manager = TodoManager()

        task = manager.add_task("Original Title", "Original Description")
        success = manager.update_task(task.id, "New Title", "New Description")

        assert success is True
        updated_task = manager.get_task(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task_returns_false(self):
        """Test that updating a non-existent task returns False"""
        manager = TodoManager()

        success = manager.update_task("non-existent-id", "New Title")

        assert success is False

    def test_update_task_with_invalid_data_raises_error(self):
        """Test that updating a task with invalid data raises an error"""
        manager = TodoManager()

        task = manager.add_task("Original Title")

        with pytest.raises(InvalidTaskDataError):
            manager.update_task(task.id, "")

    def test_delete_existing_task_removes_it(self):
        """Test that deleting an existing task removes it"""
        manager = TodoManager()

        task = manager.add_task("Test Title")
        success = manager.delete_task(task.id)

        assert success is True
        assert len(manager.get_all_tasks()) == 0
        assert manager.get_task(task.id) is None

    def test_delete_nonexistent_task_returns_false(self):
        """Test that deleting a non-existent task returns False"""
        manager = TodoManager()

        success = manager.delete_task("non-existent-id")

        assert success is False

    def test_toggle_task_status_changes_status(self):
        """Test that toggling task status changes the status"""
        manager = TodoManager()

        task = manager.add_task("Test Title", status="pending")
        success = manager.toggle_task_status(task.id)

        assert success is True
        toggled_task = manager.get_task(task.id)
        assert toggled_task.status == "complete"

    def test_toggle_nonexistent_task_returns_false(self):
        """Test that toggling a non-existent task returns False"""
        manager = TodoManager()

        success = manager.toggle_task_status("non-existent-id")

        assert success is False

    def test_get_tasks_by_status_filters_correctly(self):
        """Test that get_tasks_by_status filters tasks correctly"""
        manager = TodoManager()

        pending_task = manager.add_task("Pending Task", status="pending")
        complete_task1 = manager.add_task("Complete Task 1", status="complete")
        complete_task2 = manager.add_task("Complete Task 2", status="complete")

        pending_tasks = manager.get_tasks_by_status("pending")
        complete_tasks = manager.get_tasks_by_status("complete")

        assert len(pending_tasks) == 1
        assert len(complete_tasks) == 2
        assert pending_tasks[0].id == pending_task.id
        assert {task.id for task in complete_tasks} == {complete_task1.id, complete_task2.id}