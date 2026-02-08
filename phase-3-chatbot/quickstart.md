# Quickstart Guide: AI Chatbot Agent for Todo Management

## Overview
This guide provides the essential information to set up and run the AI Chatbot Agent that enables natural language interaction with your Todo list.

## Prerequisites
- Python 3.8+
- Node.js 18+
- OpenAI API key
- Access to Phase 2 Todo API

## Setup Instructions

### 1. Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Update the following values in .env:
OPENAI_API_KEY=your_openai_api_key
PHASE2_API_BASE_URL=http://localhost:8000
PHASE2_API_PREFIX=/api
MCP_SERVER_PORT=8080
FRONTEND_PORT=3000
```

### 2. MCP Server Setup
```bash
cd /phase-3-chatbot/mcp-server
pip install -r requirements.txt
python mcp_server.py
```

### 3. Agent Logic Setup
```bash
cd /phase-3-chatbot/agent-logic
pip install -r requirements.txt
python agent_handler.py
```

### 4. Frontend Integration
```bash
cd /phase-3-chatbot/chat-ui
npm install
npm run dev
```

## Usage Examples

### Starting the AI Chatbot
1. Ensure Phase 2 API is running
2. Start the MCP server on port 8080
3. Start the AI agent service
4. Launch the Next.js application
5. Access the chat interface (typically available as a sidebar)

### Sample Interactions
- "Add a meeting with the architect for tomorrow"
- "What tasks do I have?"
- "Mark my shopping task as complete"
- "Delete task #5"

## API Endpoints

### MCP Server
- `POST /mcp/add_todo` - Create a new todo
- `POST /mcp/list_todos` - Retrieve todos
- `POST /mcp/complete_todo` - Complete a todo
- `POST /mcp/delete_todo` - Delete a todo

### Frontend Communication
- `POST /api/chat` - Send message to AI agent
- `GET /api/chat/history` - Retrieve conversation history

## Troubleshooting

### Common Issues
- **API Connection Failure**: Verify Phase 2 API is running and accessible
- **Authentication Errors**: Check that auth tokens are properly passed
- **MCP Server Unreachable**: Ensure MCP server is running and port is correct
- **AI Service Timeout**: Verify OpenAI API key is valid and service is accessible

### Testing the System
```bash
# Test MCP server connectivity
curl -X POST http://localhost:8080/mcp/list_todos \
  -H "Content-Type: application/json" \
  -d '{"status_filter": "all"}'
```

## Development

### Adding New Tools
1. Define the new tool in the MCP server
2. Update the OpenAPI contract
3. Register the tool with the AI agent
4. Update the agent's system prompt if needed

### Modifying the Chat UI
- UI components located in `/chat-ui/components`
- State management in `/chat-ui/store`
- API communication in `/chat-ui/lib/api.js`