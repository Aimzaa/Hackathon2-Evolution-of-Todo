import sys
import os
import io
import pytest
from unittest.mock import patch, MagicMock
from main import main, interactive_mode, display_tasks, parse_command_line
from todo_manager import TodoManager


class TestCLI:
    """Test cases for the CLI functionality"""

    def test_display_tasks_with_empty_list(self):
        """Test that display_tasks shows message when no tasks exist"""
        captured_output = io.StringIO()

        with patch('sys.stdout', new=captured_output):
            display_tasks([])

        output = captured_output.getvalue().strip()
        assert "No tasks found." in output

    def test_display_tasks_shows_task_info(self):
        """Test that display_tasks shows task information correctly"""
        manager = TodoManager()
        task = manager.add_task("Test Title", "Test Description")
        tasks = [task]

        captured_output = io.StringIO()

        with patch('sys.stdout', new=captured_output):
            display_tasks(tasks)

        output = captured_output.getvalue()
        assert "Test Title" in output
        assert "Test Description" in output
        assert "[ ]" in output  # pending status indicator

    def test_display_tasks_shows_completed_status(self):
        """Test that display_tasks shows completed status correctly"""
        manager = TodoManager()
        task = manager.add_task("Test Title", status="complete")
        tasks = [task]

        captured_output = io.StringIO()

        with patch('sys.stdout', new=captured_output):
            display_tasks(tasks)

        output = captured_output.getvalue()
        assert "Test Title" in output
        assert "[x]" in output  # complete status indicator

    def test_interactive_mode_handles_add_command(self):
        """Test that interactive mode handles add command correctly"""
        manager = TodoManager()

        inputs = iter([
            "add Test Task Test Description",
            "view",
            "exit"
        ])

        captured_output = io.StringIO()

        with patch('builtins.input', lambda _: next(inputs)):
            with patch('sys.stdout', new=captured_output):
                try:
                    interactive_mode(manager)
                except StopIteration:
                    # Expected when inputs are exhausted
                    pass

        output = captured_output.getvalue()
        assert "Added task: Test Task" in output
        assert "Test Task" in output  # shown in view command

    def test_interactive_mode_handles_view_command(self):
        """Test that interactive mode handles view command correctly"""
        manager = TodoManager()
        manager.add_task("Test Task", "Test Description")

        inputs = iter([
            "view",
            "exit"
        ])

        captured_output = io.StringIO()

        with patch('builtins.input', lambda _: next(inputs)):
            with patch('sys.stdout', new=captured_output):
                try:
                    interactive_mode(manager)
                except StopIteration:
                    # Expected when inputs are exhausted
                    pass

        output = captured_output.getvalue()
        assert "Test Task" in output
        assert "Test Description" in output

    def test_interactive_mode_handles_done_command(self):
        """Test that interactive mode handles done command correctly"""
        manager = TodoManager()
        task = manager.add_task("Test Task", status="pending")

        inputs = iter([
            f"done {task.id}",
            "view",
            "exit"
        ])

        captured_output = io.StringIO()

        with patch('builtins.input', lambda _: next(inputs)):
            with patch('sys.stdout', new=captured_output):
                try:
                    interactive_mode(manager)
                except StopIteration:
                    # Expected when inputs are exhausted
                    pass

        output = captured_output.getvalue()
        assert "Marked task with ID" in output
        assert "[x]" in output  # task should now show as complete

    def test_interactive_mode_handles_delete_command(self):
        """Test that interactive mode handles delete command correctly"""
        manager = TodoManager()
        task = manager.add_task("Test Task", "Test Description")

        inputs = iter([
            f"delete {task.id}",
            "view",
            "exit"
        ])

        captured_output = io.StringIO()

        with patch('builtins.input', lambda _: next(inputs)):
            with patch('sys.stdout', new=captured_output):
                try:
                    interactive_mode(manager)
                except StopIteration:
                    # Expected when inputs are exhausted
                    pass

        output = captured_output.getvalue()
        assert "Deleted task with ID" in output
        assert "No tasks found." in output  # after deletion

    def test_interactive_mode_handles_unknown_command(self):
        """Test that interactive mode handles unknown commands gracefully"""
        manager = TodoManager()

        inputs = iter([
            "unknowncommand",
            "exit"
        ])

        captured_output = io.StringIO()

        with patch('builtins.input', lambda _: next(inputs)):
            with patch('sys.stdout', new=captured_output):
                try:
                    interactive_mode(manager)
                except StopIteration:
                    # Expected when inputs are exhausted
                    pass

        output = captured_output.getvalue()
        assert "Unknown command:" in output

    def test_interactive_mode_handles_help_command(self):
        """Test that interactive mode handles help command correctly"""
        manager = TodoManager()

        inputs = iter([
            "help",
            "exit"
        ])

        captured_output = io.StringIO()

        with patch('builtins.input', lambda _: next(inputs)):
            with patch('sys.stdout', new=captured_output):
                try:
                    interactive_mode(manager)
                except StopIteration:
                    # Expected when inputs are exhausted
                    pass

        output = captured_output.getvalue()
        assert "Available commands:" in output
        assert "add" in output
        assert "view" in output
        assert "update" in output
        assert "done" in output
        assert "delete" in output
        assert "exit" in output