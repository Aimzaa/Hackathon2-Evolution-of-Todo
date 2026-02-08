"""
MCP Server for AI Chatbot Agent
Acts as a bridge between the AI agent and Phase 2 Todo API
"""
import os
import requests
import json
from typing import Dict, Any, Optional
from datetime import datetime
import jwt


# Configuration
PHASE2_API_BASE_URL = os.getenv("PHASE2_API_BASE_URL", "http://localhost:8000")
PHASE2_API_PREFIX = os.getenv("PHASE2_API_PREFIX", "/api")


class TodoAPIClient:
    """Client to interact with Phase 2 Todo API"""

    def __init__(self):
        self.base_url = f"{PHASE2_API_BASE_URL}{PHASE2_API_PREFIX}"

    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, headers: Optional[Dict] = None):
        """Make a request to the Phase 2 API with proper authentication"""
        url = f"{self.base_url}{endpoint}"

        if headers is None:
            headers = {}

        # Add content type if not already set
        if 'Content-Type' not in headers:
            headers['Content-Type'] = 'application/json'

        # Add authorization header if available
        if 'Authorization' not in headers:
            # We'll get the token from the incoming request later
            pass

        try:
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            elif method.upper() == 'POST':
                response = requests.post(url, json=data, headers=headers)
            elif method.upper() == 'PUT':
                response = requests.put(url, json=data, headers=headers)
            elif method.upper() == 'PATCH':
                response = requests.patch(url, json=data, headers=headers)
            elif method.upper() == 'DELETE':
                response = requests.delete(url, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")

            # Return response data
            try:
                response_data = response.json()
            except json.JSONDecodeError:
                response_data = {"message": response.text}

            return {
                "status_code": response.status_code,
                "data": response_data,
                "success": 200 <= response.status_code < 300
            }
        except requests.exceptions.RequestException as e:
            return {
                "status_code": 500,
                "data": {"error": f"Request failed: {str(e)}"},
                "success": False
            }


# Global API client instance
api_client = TodoAPIClient()


def add_todo(title: str, description: str = "", priority: str = "medium", user_token: str = None) -> Dict[str, Any]:
    """
    Add a new todo task
    Args:
        title: Task title
        description: Task description
        priority: Task priority (low, medium, high)
        user_token: User's JWT token for authentication
    Returns:
        Dictionary with success status and result
    """
    headers = {"Authorization": f"Bearer {user_token}"} if user_token else {}

    todo_data = {
        "title": title,
        "description": description,
        "priority": priority
    }

    result = api_client._make_request("POST", "/todos", todo_data, headers)

    if result["success"]:
        return {
            "success": True,
            "result": result["data"]
        }
    else:
        return {
            "success": False,
            "error": result["data"].get("detail", "Failed to add todo")
        }


def list_todos(status_filter: str = "all", user_token: str = None) -> Dict[str, Any]:
    """
    List todos with optional filtering
    Args:
        status_filter: Filter by status (all, pending, completed)
        user_token: User's JWT token for authentication
    Returns:
        Dictionary with success status and result
    """
    headers = {"Authorization": f"Bearer {user_token}"} if user_token else {}

    # Add query parameter for status filter if needed
    endpoint = "/todos"
    if status_filter != "all":
        endpoint += f"?status={status_filter}"

    result = api_client._make_request("GET", endpoint, headers=headers)

    if result["success"]:
        return {
            "success": True,
            "result": result["data"]
        }
    else:
        return {
            "success": False,
            "error": result["data"].get("detail", "Failed to list todos")
        }


def complete_todo(task_id: int, user_token: str = None) -> Dict[str, Any]:
    """
    Mark a todo as completed
    Args:
        task_id: ID of the task to complete
        user_token: User's JWT token for authentication
    Returns:
        Dictionary with success status and result
    """
    headers = {"Authorization": f"Bearer {user_token}"} if user_token else {}

    # Assuming the API uses a PATCH request to update the completed status
    update_data = {"completed": True}

    result = api_client._make_request("PATCH", f"/todos/{task_id}", update_data, headers)

    if result["success"]:
        return {
            "success": True,
            "result": result["data"]
        }
    else:
        return {
            "success": False,
            "error": result["data"].get("detail", "Failed to complete todo")
        }


def delete_todo(task_id: int, user_token: str = None) -> Dict[str, Any]:
    """
    Delete a todo
    Args:
        task_id: ID of the task to delete
        user_token: User's JWT token for authentication
    Returns:
        Dictionary with success status and result
    """
    headers = {"Authorization": f"Bearer {user_token}"} if user_token else {}

    result = api_client._make_request("DELETE", f"/todos/{task_id}", headers=headers)

    if result["success"]:
        return {
            "success": True,
            "result": {"message": f"Todo {task_id} deleted successfully"}
        }
    else:
        return {
            "success": False,
            "error": result["data"].get("detail", "Failed to delete todo")
        }


# Tool functions for MCP server
def handle_add_todo(params: Dict[str, Any], user_token: str = None) -> Dict[str, Any]:
    """Handle add_todo tool call from AI agent"""
    title = params.get("title")
    description = params.get("description", "")
    priority = params.get("priority", "medium")

    if not title:
        return {
            "success": False,
            "error": "Title is required to add a todo"
        }

    return add_todo(title, description, priority, user_token)


def handle_list_todos(params: Dict[str, Any], user_token: str = None) -> Dict[str, Any]:
    """Handle list_todos tool call from AI agent"""
    status_filter = params.get("status_filter", "all")

    return list_todos(status_filter, user_token)


def handle_complete_todo(params: Dict[str, Any], user_token: str = None) -> Dict[str, Any]:
    """Handle complete_todo tool call from AI agent"""
    task_id = params.get("task_id")

    if not task_id:
        return {
            "success": False,
            "error": "Task ID is required to complete a todo"
        }

    if not isinstance(task_id, int):
        try:
            task_id = int(task_id)
        except (ValueError, TypeError):
            return {
                "success": False,
                "error": "Task ID must be a number"
            }

    return complete_todo(task_id, user_token)


def handle_delete_todo(params: Dict[str, Any], user_token: str = None) -> Dict[str, Any]:
    """Handle delete_todo tool call from AI agent"""
    task_id = params.get("task_id")

    if not task_id:
        return {
            "success": False,
            "error": "Task ID is required to delete a todo"
        }

    if not isinstance(task_id, int):
        try:
            task_id = int(task_id)
        except (ValueError, TypeError):
            return {
                "success": False,
                "error": "Task ID must be a number"
            }

    return delete_todo(task_id, user_token)


def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """Verify JWT token and return user info"""
    try:
        # Get the secret from environment
        secret = os.getenv("JWT_SECRET", "dev_secret_key_for_testing")

        payload = jwt.decode(token, secret, algorithms=["HS256"])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None