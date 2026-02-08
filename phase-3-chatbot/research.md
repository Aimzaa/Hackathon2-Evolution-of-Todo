# Research Findings: AI Chatbot Agent for Todo Management

## 1. API Endpoint Discovery

### Decision: Identified Phase 2 Todo API endpoints
**Rationale**: Located the existing FastAPI endpoints from Phase 2
**Alternatives considered**: N/A - using existing API

**Endpoints found**:
- `GET /api/todos` - List user's todos
- `POST /api/todos` - Create a new todo
- `PUT /api/todos/{id}` - Update a todo (to mark as complete)
- `DELETE /api/todos/{id}` - Delete a todo

## 2. Authentication Mechanism

### Decision: Use existing auth token from browser session
**Rationale**: Phase 2 already implements JWT authentication that can be passed to backend services
**Alternatives considered**:
- Separate authentication system for MCP server (rejected - would create security complexity)

**Implementation approach**:
- Extract auth token from frontend
- Pass token in Authorization header to MCP server
- MCP server forwards token to Phase 2 API

## 3. AI Platform Selection

### Decision: Use OpenAI GPT-4o as specified in requirements
**Rationale**: Feature specification explicitly states "OpenAI GPT-4o or Claude 3.5 Sonnet", with OpenAI first
**Alternatives considered**: Claude 3.5 Sonnet (would require different SDK)

## 4. MCP SDK Setup

### Decision: Install Python MCP SDK
**Rationale**: Will enable creation of MCP server to bridge AI and Todo API
**Alternatives considered**: Building custom API bridge (rejected - MCP is standard protocol)

**Installation command**: `pip install mcp`

## 5. Integration Patterns

### Decision: WebSocket connection between Next.js and AI agent
**Rationale**: Enables real-time streaming responses for chat interface
**Alternatives considered**: Polling API (rejected - would cause delays)

**Approach**:
- Frontend establishes WebSocket connection
- Messages sent to backend AI handler
- AI agent processes with tools and streams response back

## 6. Security Considerations

### Decision: Implement authentication passthrough
**Rationale**: MCP server needs to make authenticated calls to Phase 2 API on behalf of user
**Alternatives considered**: Service-level authentication (rejected - would require storing user credentials)

**Implementation**:
- MCP server will receive user's JWT token
- Token forwarded to Phase 2 API with each request
- MCP server validates token before forwarding