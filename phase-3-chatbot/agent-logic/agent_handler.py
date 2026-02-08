"""
AI Agent Handler for Todo Management
Uses OpenAI Agents SDK to create a Task Manager agent
"""
import os
import json
import asyncio
from typing import Dict, Any, Optional, List
from datetime import datetime
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import openai
from pydantic import BaseModel
import requests

# Initialize OpenRouter client
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY") or os.getenv("open_rauter_api_key")
OPENROUTER_BASE_URL = os.getenv("OPENROUTER_BASE_URL") or os.getenv("OPENAI_BASE_URL", "https://openrouter.ai/api/v1")
MODEL_NAME = os.getenv("LLM_MODEL", "openai/gpt-3.5-turbo")

if OPENROUTER_API_KEY:
    client = openai.OpenAI(
        api_key=OPENROUTER_API_KEY,
        base_url=OPENROUTER_BASE_URL
    )
else:
    print("Warning: OPENROUTER_API_KEY not found in environment variables")

app = FastAPI(title="AI Todo Agent API", version="1.0.0")
security = HTTPBearer()


class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    message: str
    user_token: Optional[str] = None  # User's JWT token for authentication


class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    success: bool
    response: str
    conversation_id: Optional[str] = None


# Agent configuration
AGENT_NAME = "TodoManagerAgent"
ASSISTANT_INSTRUCTIONS = """
You are a helpful Task Manager. Use tools to manage the user's todo list.
If information is missing, ask for it. Be concise and helpful.
"""


from typing import Dict, List

# In-memory storage for conversation contexts (in production, use Redis or DB)
conversation_store: Dict[str, List[Dict[str, str]]] = {}


class TodoAgent:
    """AI Agent for managing todos"""

    def __init__(self):
        self.tools = self._define_tools()
        self.assistant = None

        # Create assistant if OpenRouter is available
        if OPENROUTER_API_KEY:
            try:
                # Create or retrieve assistant using OpenRouter model
                self.assistant = client.beta.assistants.create(
                    name=AGENT_NAME,
                    instructions=ASSISTANT_INSTRUCTIONS,
                    tools=self.tools,
                    model=os.getenv("LLM_MODEL", "openai/gpt-3.5-turbo")  # Using the specified model
                )
            except Exception as e:
                print(f"Warning: Could not create assistant: {e}")
                self.assistant = None

    def _define_tools(self) -> List[Dict[str, Any]]:
        """Define tools available to the agent"""
        return [
            {
                "type": "function",
                "function": {
                    "name": "add_todo",
                    "description": "Add a new todo task",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "title": {"type": "string", "description": "Title of the task"},
                            "description": {"type": "string", "description": "Detailed description of the task"},
                            "priority": {"type": "string", "description": "Priority level (low, medium, high)", "enum": ["low", "medium", "high"]}
                        },
                        "required": ["title"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "list_todos",
                    "description": "List todos with optional status filtering",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "status_filter": {"type": "string", "description": "Filter by status (all, pending, completed)", "enum": ["all", "pending", "completed"]}
                        }
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "complete_todo",
                    "description": "Mark a todo as completed",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_id": {"type": "integer", "description": "ID of the task to complete"}
                        },
                        "required": ["task_id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_todo",
                    "description": "Delete a todo task",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "task_id": {"type": "integer", "description": "ID of the task to delete"}
                        },
                        "required": ["task_id"]
                    }
                }
            }
        ]

    async def process_message(self, message: str, user_token: Optional[str] = None) -> str:
        """
        Process a user message and return agent response
        """
        if not OPENROUTER_API_KEY:
            # Fallback implementation without OpenRouter
            return self._fallback_process(message, user_token)

        try:
            # Create a thread for the conversation
            thread = client.beta.threads.create(
                messages=[
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            )

            # Run the assistant
            run = client.beta.threads.runs.create(
                thread_id=thread.id,
                assistant_id=self.assistant.id,
                # Pass user token if available for tool calls
                additional_instructions=f"User authentication token: {user_token}" if user_token else None
            )

            # Wait for the run to complete
            while run.status in ["queued", "in_progress"]:
                await asyncio.sleep(0.5)
                run = client.beta.threads.runs.retrieve(
                    thread_id=thread.id,
                    run_id=run.id
                )

            # Get the messages from the thread
            messages = client.beta.threads.messages.list(thread_id=thread.id)

            # Get the latest assistant message
            assistant_messages = [
                msg for msg in messages.data
                if msg.role == "assistant"
            ]

            if assistant_messages:
                # Extract text content from the first assistant message
                content = assistant_messages[0].content[0]
                if hasattr(content, 'text'):
                    return content.text.value
                else:
                    return str(content)
            else:
                return "I couldn't process your request. Please try again."

        except Exception as e:
            print(f"Error processing message: {e}")
            return "Sorry, I encountered an error processing your request. Please try again."

    def _fallback_process(self, message: str, user_token: Optional[str] = None) -> str:
        """
        Fallback processing when OpenAI is not available
        """
        # For demo purposes without OpenAI
        lower_msg = message.lower()

        if "add" in lower_msg or "create" in lower_msg:
            return "I would add a task for you. Please provide the task title and any details."
        elif "list" in lower_msg or "show" in lower_msg or "get" in lower_msg:
            return "I would list your tasks for you."
        elif "complete" in lower_msg or "done" in lower_msg:
            return "I would mark a task as complete. Which task would you like to mark as done?"
        elif "delete" in lower_msg or "remove" in lower_msg:
            return "I would delete a task for you. Which task would you like to remove?"
        else:
            return "I can help you manage your todo list. You can ask me to add, list, complete, or delete tasks."


# Global agent instance
todo_agent = TodoAgent()


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Chat endpoint to interact with the AI agent
    """
    try:
        response_text = await todo_agent.process_message(request.message, request.user_token)

        return ChatResponse(
            success=True,
            response=response_text
        )
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing your request: {str(e)}"
        )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "todo-agent-api"}


# Update the tasks file to mark T009 as complete
