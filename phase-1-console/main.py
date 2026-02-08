#!/usr/bin/env python3
"""
Console Todo Application

A simple in-memory todo application that allows users to manage tasks through
an interactive CLI or command-line arguments.
"""

import sys
import argparse
from typing import List, Optional
from todo_manager import TodoManager
from models import Task


def display_tasks(tasks: List[Task]):
    """
    Display tasks in a user-friendly format

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("No tasks found.")
        return

    print("\nTasks:")
    for task in tasks:
        status_indicator = "[x]" if task.is_complete() else "[ ]"
        print(f"{task.id[:8]} {status_indicator} {task.title}")
        if task.description:
            print(f"         {task.description}")
    print()


def parse_command_line():
    """
    Parse command line arguments

    Returns:
        argparse.Namespace with parsed arguments
    """
    parser = argparse.ArgumentParser(description='Console Todo Application')

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('--title', required=True, help='Task title')
    add_parser.add_argument('--description', help='Task description')

    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('--id', required=True, help='Task ID')
    update_parser.add_argument('--title', help='New task title')
    update_parser.add_argument('--description', help='New task description')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('--id', required=True, help='Task ID')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark task as complete')
    complete_parser.add_argument('--id', required=True, help='Task ID')

    # Pending command
    pending_parser = subparsers.add_parser('pending', help='Mark task as pending')
    pending_parser.add_argument('--id', required=True, help='Task ID')

    return parser.parse_args()


def handle_add_command(todo_manager: TodoManager, args) -> bool:
    """
    Handle the add command

    Args:
        todo_manager: TodoManager instance
        args: Parsed command line arguments

    Returns:
        True if successful, False otherwise
    """
    try:
        description = args.description if args.description else ""
        task = todo_manager.add_task(args.title, description)
        print(f"Added task: {task.title} (ID: {task.id[:8]})")
        return True
    except Exception as e:
        print(f"Error adding task: {e}")
        return False


def handle_list_command(todo_manager: TodoManager, args) -> bool:
    """
    Handle the list command

    Args:
        todo_manager: TodoManager instance
        args: Parsed command line arguments

    Returns:
        True if successful, False otherwise
    """
    tasks = todo_manager.get_all_tasks()
    display_tasks(tasks)
    return True


def handle_update_command(todo_manager: TodoManager, args) -> bool:
    """
    Handle the update command

    Args:
        todo_manager: TodoManager instance
        args: Parsed command line arguments

    Returns:
        True if successful, False otherwise
    """
    try:
        title = args.title if hasattr(args, 'title') and args.title else None
        description = args.description if hasattr(args, 'description') and args.description else None

        success = todo_manager.update_task(args.id, title, description)
        if success:
            print(f"Updated task with ID: {args.id[:8]}")
        else:
            print(f"Error: Task with ID {args.id[:8]} not found")
        return success
    except Exception as e:
        print(f"Error updating task: {e}")
        return False


def handle_delete_command(todo_manager: TodoManager, args) -> bool:
    """
    Handle the delete command

    Args:
        todo_manager: TodoManager instance
        args: Parsed command line arguments

    Returns:
        True if successful, False otherwise
    """
    success = todo_manager.delete_task(args.id)
    if success:
        print(f"Deleted task with ID: {args.id[:8]}")
    else:
        print(f"Error: Task with ID {args.id[:8]} not found")
    return success


def handle_complete_command(todo_manager: TodoManager, args) -> bool:
    """
    Handle the complete command

    Args:
        todo_manager: TodoManager instance
        args: Parsed command line arguments

    Returns:
        True if successful, False otherwise
    """
    success = todo_manager.toggle_task_status(args.id)
    if success:
        print(f"Marked task with ID {args.id[:8]} as complete")
    else:
        print(f"Error: Task with ID {args.id[:8]} not found")
    return success


def handle_pending_command(todo_manager: TodoManager, args) -> bool:
    """
    Handle the pending command

    Args:
        todo_manager: TodoManager instance
        args: Parsed command line arguments

    Returns:
        True if successful, False otherwise
    """
    success = todo_manager.toggle_task_status(args.id)
    if success:
        print(f"Marked task with ID {args.id[:8]} as pending")
    else:
        print(f"Error: Task with ID {args.id[:8]} not found")
    return success


def interactive_mode(todo_manager: TodoManager):
    """
    Run the interactive CLI mode

    Args:
        todo_manager: TodoManager instance
    """
    print("Console Todo Application")
    print("Commands: add, view, update, done, delete, exit")
    print("Type 'help' for more information")

    while True:
        try:
            user_input = input("\n> ").strip()

            if not user_input:
                continue

            parts = user_input.split()
            command = parts[0].lower()

            if command == 'exit':
                print("Goodbye!")
                break
            elif command == 'help':
                print("\nAvailable commands:")
                print("  add [title] [description]    - Add a new task")
                print("  view                         - List all tasks")
                print("  update [id] [new_title] [new_desc] - Update a task")
                print("  done [id]                    - Mark task as complete")
                print("  pending [id]                 - Mark task as pending")
                print("  delete [id]                  - Delete a task")
                print("  exit                         - Exit the application")
                print("  help                         - Show this help message")
            elif command == 'add':
                if len(parts) < 2:
                    print("Usage: add [title] [description]")
                    continue

                title = parts[1]
                description = ' '.join(parts[2:]) if len(parts) > 2 else ""

                try:
                    task = todo_manager.add_task(title, description)
                    print(f"Added task: {task.title} (ID: {task.id[:8]})")
                except Exception as e:
                    print(f"Error adding task: {e}")
            elif command == 'view':
                tasks = todo_manager.get_all_tasks()
                display_tasks(tasks)
            elif command == 'update':
                if len(parts) < 3:
                    print("Usage: update [id] [new_title] [new_desc]")
                    continue

                task_id = parts[1]
                new_title = parts[2] if len(parts) > 2 else None
                new_desc = ' '.join(parts[3:]) if len(parts) > 3 else ""

                if new_title == "[no-change]":
                    new_title = None

                try:
                    success = todo_manager.update_task(task_id, new_title, new_desc if new_desc else None)
                    if success:
                        print(f"Updated task with ID: {task_id[:8]}")
                    else:
                        print(f"Error: Task with ID {task_id[:8]} not found")
                except Exception as e:
                    print(f"Error updating task: {e}")
            elif command == 'done':
                if len(parts) < 2:
                    print("Usage: done [id]")
                    continue

                task_id = parts[1]
                success = todo_manager.toggle_task_status(task_id)
                if success:
                    print(f"Marked task with ID {task_id[:8]} as complete")
                else:
                    print(f"Error: Task with ID {task_id[:8]} not found")
            elif command == 'pending':
                if len(parts) < 2:
                    print("Usage: pending [id]")
                    continue

                task_id = parts[1]
                success = todo_manager.toggle_task_status(task_id)
                if success:
                    print(f"Marked task with ID {task_id[:8]} as pending")
                else:
                    print(f"Error: Task with ID {task_id[:8]} not found")
            elif command == 'delete':
                if len(parts) < 2:
                    print("Usage: delete [id]")
                    continue

                task_id = parts[1]
                success = todo_manager.delete_task(task_id)
                if success:
                    print(f"Deleted task with ID: {task_id[:8]}")
                else:
                    print(f"Error: Task with ID {task_id[:8]} not found")
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break


def main():
    """
    Main entry point for the application
    """
    todo_manager = TodoManager()

    # Check if command line arguments were provided
    if len(sys.argv) > 1:
        # Use command line mode
        args = parse_command_line()

        # Map commands to handlers
        command_handlers = {
            'add': handle_add_command,
            'list': handle_list_command,
            'update': handle_update_command,
            'delete': handle_delete_command,
            'complete': handle_complete_command,
            'pending': handle_pending_command
        }

        if args.command in command_handlers:
            command_handlers[args.command](todo_manager, args)
        else:
            print("No command provided. Starting interactive mode...")
            interactive_mode(todo_manager)
    else:
        # Start interactive mode
        interactive_mode(todo_manager)


if __name__ == "__main__":
    main()