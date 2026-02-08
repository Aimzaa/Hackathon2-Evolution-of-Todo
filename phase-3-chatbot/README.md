# Phase 3: AI Chatbot Agent for Todo Management

This phase implements an AI-powered chatbot agent that allows users to manage their Todo lists through natural language commands.

## Overview

The AI Chatbot Agent provides a conversational interface where users can:
- Add new tasks using natural language
- List existing tasks
- Complete tasks
- Delete tasks
- Update task details

The system utilizes an AI agent (OpenAI GPT-4) connected to a Model Context Protocol (MCP) server that acts as a bridge between the AI and the Phase 2 Todo API.

## Architecture

### Components

1. **MCP Server** (`/mcp-server`): Python-based server implementing MCP protocol that exposes Todo API functions as tools
2. **Agent Logic** (`/agent-logic`): AI agent configuration and conversation management using OpenAI Agents SDK
3. **Chat UI** (`/chat-ui` and `/app/ai-assistant`): Next.js components for conversational interface

### Data Flow

1. User inputs natural language command via the Chat Panel
2. AI agent processes input and selects appropriate tool
3. MCP server translates tool call to API request with proper authentication
4. Phase 2 API processes request and returns result
5. MCP server returns result to AI agent
6. AI agent generates natural language response
7. Chat UI displays response to user

## Setup and Configuration

### Prerequisites

- Python 3.8+
- Node.js 18+
- OpenAI API key
- Access to Phase 2 Todo API

### Environment Configuration

Create a `.env` file with the following values:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key

# Phase 2 API Configuration
PHASE2_API_BASE_URL=http://localhost:8000
PHASE2_API_PREFIX=/api

# JWT Configuration
JWT_SECRET=your_jwt_secret

# Server Ports
MCP_SERVER_PORT=8080
AGENT_SERVER_PORT=8001
```

### MCP Server Setup

```bash
cd /phase-3-chatbot/mcp-server
pip install -r requirements.txt
python main.py
```

### Agent Logic Setup

```bash
cd /phase-3-chatbot/agent-logic
pip install -r requirements.txt
python -c "from agent_handler import app; import uvicorn; uvicorn.run(app, host='0.0.0.0', port=8001)"
```

## Features

### Natural Language Processing

The AI agent understands commands such as:
- "Add a meeting with the architect for tomorrow"
- "What tasks do I have?"
- "Mark my shopping task as complete"
- "Delete task #5"

### Multi-turn Conversations

The agent handles ambiguous requests by asking clarifying questions when needed.

### Authentication

Secure authentication is maintained throughout the flow using JWT tokens.

## Usage

Access the AI assistant at `/ai-assistant` in the frontend application after logging in.

### Sample Interactions

- "Add a meeting with John at 3pm"
- "Show me my high priority tasks"
- "Mark the grocery task as complete"
- "Delete task #3"

## Security

- API requests are authenticated using JWT tokens
- Input validation prevents injection attacks
- Rate limiting and error handling prevent abuse

## Development

### Adding New Tools

1. Define the new tool in the MCP server
2. Update the OpenAPI contract
3. Register the tool with the AI agent
4. Update the agent's system prompt if needed

### Modifying the Chat UI

- UI components located in `/components/ChatPanel.tsx`
- State management handled in the component
- API communication in `/app/api/chat/route.ts`

## Testing

### Unit Testing

Individual MCP server tools can be tested independently.

### Integration Testing

Full end-to-end testing of the natural language flow is supported.

### Multi-turn Logic

Testing for follow-up questions and conversation continuity.