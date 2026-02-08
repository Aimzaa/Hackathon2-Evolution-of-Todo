# Todo MCP Server

The Todo MCP (Model Context Protocol) Server acts as a bridge between the AI agent and the Phase 2 Todo API. It exposes Todo management functions as tools that the AI can call to perform operations.

## Features

- `add_todo`: Add a new todo task
- `list_todos`: List todos with optional filtering
- `complete_todo`: Mark a todo as completed
- `delete_todo`: Delete a todo task

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Running the Server

```bash
cd /phase-3-chatbot/mcp-server
python main.py
```

The server will run on `http://localhost:8080` by default.

### Environment Variables

- `PHASE2_API_BASE_URL`: Base URL for the Phase 2 Todo API (default: `http://localhost:8000`)
- `PHASE2_API_PREFIX`: API prefix (default: `/api`)
- `JWT_SECRET`: Secret key for verifying user tokens (default: `dev_secret_key_for_testing`)
- `MCP_SERVER_PORT`: Port for the MCP server (default: `8080`)

## Endpoints

- `POST /mcp/add_todo`: Add a new todo
- `POST /mcp/list_todos`: List todos with optional filtering
- `POST /mcp/complete_todo`: Complete a todo
- `POST /mcp/delete_todo`: Delete a todo
- `GET /health`: Health check

All endpoints require a valid JWT token in the Authorization header.

## Architecture

The server follows these patterns:
- Authentication via JWT tokens
- Translation of AI tool calls to API requests
- Proper error handling and response formatting
- Secure communication with the Phase 2 API