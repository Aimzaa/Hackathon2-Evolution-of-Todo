"""
Main FastAPI application for the MCP server
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer
import os
from typing import Dict, Any, Optional

from mcp_server import (
    handle_add_todo, handle_list_todos, handle_complete_todo, handle_delete_todo,
    verify_token
)

app = FastAPI(title="Todo MCP Server", version="1.0.0")

# Security
security = HTTPBearer()


def get_current_user(credentials=Depends(security)) -> Optional[Dict[str, Any]]:
    """Get current user from JWT token"""
    token = credentials.credentials
    user_data = verify_token(token)

    if not user_data:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    return user_data


@app.post("/mcp/add_todo")
async def add_todo_endpoint(
    title: str,
    description: str = "",
    priority: str = "medium",
    current_user=Depends(get_current_user)
):
    """Endpoint to add a new todo"""
    try:
        result = handle_add_todo(
            {"title": title, "description": description, "priority": priority},
            current_user.get("token")  # Pass the token for API calls
        )

        if result["success"]:
            return result
        else:
            raise HTTPException(status_code=400, detail=result.get("error", "Failed to add todo"))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/mcp/list_todos")
async def list_todos_endpoint(
    status_filter: str = "all",
    current_user=Depends(get_current_user)
):
    """Endpoint to list todos"""
    try:
        result = handle_list_todos({"status_filter": status_filter}, current_user.get("token"))

        if result["success"]:
            return result
        else:
            raise HTTPException(status_code=400, detail=result.get("error", "Failed to list todos"))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/mcp/complete_todo")
async def complete_todo_endpoint(
    task_id: int,
    current_user=Depends(get_current_user)
):
    """Endpoint to complete a todo"""
    try:
        result = handle_complete_todo({"task_id": task_id}, current_user.get("token"))

        if result["success"]:
            return result
        else:
            raise HTTPException(status_code=400, detail=result.get("error", "Failed to complete todo"))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/mcp/delete_todo")
async def delete_todo_endpoint(
    task_id: int,
    current_user=Depends(get_current_user)
):
    """Endpoint to delete a todo"""
    try:
        result = handle_delete_todo({"task_id": task_id}, current_user.get("token"))

        if result["success"]:
            return result
        else:
            raise HTTPException(status_code=400, detail=result.get("error", "Failed to delete todo"))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "todo-mcp-server"}


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("MCP_SERVER_PORT", "8080"))
    uvicorn.run(app, host="0.0.0.0", port=port)