"""
API Client for communicating with Phase 2 Todo API
"""
import os
import requests
from typing import Dict, Any, Optional
import json

# Configuration
PHASE2_API_BASE_URL = os.getenv("PHASE2_API_BASE_URL", "http://localhost:8000")
PHASE2_API_PREFIX = os.getenv("PHASE2_API_PREFIX", "/api")


class Phase2APIClient:
    """Client to communicate with Phase 2 Todo API"""

    def __init__(self):
        self.base_url = f"{PHASE2_API_BASE_URL}{PHASE2_API_PREFIX}"

    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, user_token: Optional[str] = None):
        """
        Make a request to the Phase 2 API with proper authentication
        """
        url = f"{self.base_url}{endpoint}"

        headers = {
            'Content-Type': 'application/json'
        }

        # Add authorization header if user token is provided
        if user_token:
            headers['Authorization'] = f'Bearer {user_token}'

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

            # Try to parse JSON response
            try:
                response_data = response.json()
            except json.JSONDecodeError:
                response_data = {"message": response.text}

            return {
                "success": 200 <= response.status_code < 300,
                "status_code": response.status_code,
                "data": response_data,
                "headers": dict(response.headers)
            }

        except requests.exceptions.ConnectionError:
            return {
                "success": False,
                "status_code": 503,
                "data": {"error": "Connection failed - Phase 2 API is not accessible"},
                "headers": {}
            }
        except requests.exceptions.Timeout:
            return {
                "success": False,
                "status_code": 408,
                "data": {"error": "Request timeout - Phase 2 API took too long to respond"},
                "headers": {}
            }
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "status_code": 500,
                "data": {"error": f"Request failed: {str(e)}"},
                "headers": {}
            }

    def get_user_todos(self, user_token: str, status_filter: str = "all"):
        """Get todos for the authenticated user"""
        endpoint = "/todos"
        if status_filter != "all":
            endpoint += f"?status={status_filter}"

        return self._make_request("GET", endpoint, None, user_token)

    def create_todo(self, user_token: str, title: str, description: str = "", priority: str = "medium"):
        """Create a new todo for the authenticated user"""
        todo_data = {
            "title": title,
            "description": description,
            "priority": priority
        }
        return self._make_request("POST", "/todos", todo_data, user_token)

    def update_todo(self, user_token: str, todo_id: int, **updates):
        """Update a todo for the authenticated user"""
        return self._make_request("PUT", f"/todos/{todo_id}", updates, user_token)

    def delete_todo(self, user_token: str, todo_id: int):
        """Delete a todo for the authenticated user"""
        return self._make_request("DELETE", f"/todos/{todo_id}", None, user_token)


# Global API client instance
api_client = Phase2APIClient()