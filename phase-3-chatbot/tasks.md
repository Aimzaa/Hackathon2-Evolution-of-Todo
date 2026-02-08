# Implementation Tasks: AI Chatbot Agent for Todo Management

## FEATURE OVERVIEW

Enable users to manage their Todo list through a natural language interface using an AI Agent that can call tools to interact with the Phase 2 API.

## PHASE 1: SETUP

**Goal**: Initialize project structure and install required dependencies.

- [X] T001 Create project directory structure: /phase-3-chatbot/mcp-server, /phase-3-chatbot/agent-logic, /phase-3-chatbot/chat-ui
- [ ] T002 [P] Initialize Python virtual environment for MCP server in /phase-3-chatbot/mcp-server
- [ ] T003 [P] Initialize Python virtual environment for Agent Logic in /phase-3-chatbot/agent-logic
- [ ] T004 Install MCP SDK in MCP server environment
- [ ] T005 Install OpenAI Agents SDK in Agent Logic environment
- [X] T006 [P] Create requirements.txt files for both MCP server and Agent Logic
- [ ] T007 Set up environment variables for API keys and Phase 2 API endpoint

## PHASE 2: FOUNDATIONAL COMPONENTS

**Goal**: Build foundational components that are required for all user stories.

- [X] T008 [P] Create base MCP server structure in /phase-3-chatbot/mcp-server/mcp_server.py
- [X] T009 [P] Create base Agent Logic structure in /phase-3-chatbot/agent-logic/agent_handler.py
- [X] T010 Implement API client to communicate with Phase 2 backend
- [X] T011 [P] Create authentication helper to handle JWT tokens
- [X] T012 Create configuration module for API endpoints and settings
- [ ] T013 [P] Implement error handling and logging framework
- [X] T014 Set up FastAPI server for agent endpoint at /api/chat

## PHASE 3: MCP SERVER DEVELOPMENT

**Goal**: Implement MCP server with all required tools for Todo management.

**Independent Test Criteria**: MCP tools can be called and return appropriate responses to the AI agent.

- [X] T015 [US1] Initialize MCP server with basic configuration in /phase-3-chatbot/mcp-server/mcp_server.py
- [X] T016 [US1] Implement 'list_todos' tool that calls Phase 2 GET /tasks
- [X] T017 [US1] Implement 'add_todo' tool that calls Phase 2 POST /tasks
- [X] T018 [US1] Implement 'complete_todo' tool that calls Phase 2 PUT /tasks/{id}
- [X] T019 [US1] Implement 'delete_todo' tool that calls Phase 2 DELETE /tasks/{id}
- [X] T020 [US1] Add error handling for API call failures in all tools
- [X] T021 [US1] Add authentication header to all API calls from MCP server
- [ ] T022 [US1] Test MCP tools using MCP Inspector for correct API interaction
- [X] T023 [US1] Create documentation for MCP tools in /phase-3-chatbot/mcp-server/README.md

## PHASE 4: AGENT LOGIC IMPLEMENTATION

**Goal**: Set up OpenAI agent that can interact with MCP tools to manage Todo items.

**Independent Test Criteria**: Agent can understand natural language requests and call appropriate MCP tools.

- [X] T024 [US2] Setup OpenAI Agents SDK configuration in /phase-3-chatbot/agent-logic/agent_handler.py
- [X] T025 [US2] Define the 'TodoAgent' with system prompt: 'You are a helpful Task Manager. Use tools to manage the user's todo list. If information is missing, ask for it.'
- [X] T026 [US2] Bind MCP tools to the TodoAgent for tool usage
- [X] T027 [US2] Implement FastAPI POST /chat endpoint to handle agent turns
- [X] T028 [US2] Add JWT token handling to pass user authentication to MCP server
- [ ] T029 [US2] Implement conversation context management
- [ ] T030 [US2] Add error handling for tool call failures
- [ ] T031 [US2] Create agent testing utilities for validation

## PHASE 5: CHAT UI DEVELOPMENT

**Goal**: Create user interface for chatting with the AI agent.

**Independent Test Criteria**: User can type messages and receive responses from the AI agent.

- [X] T032 [US3] Create Chat side-panel component in /phase-2-web/frontend/components/ChatPanel.tsx
- [X] T033 [US3] Implement chat message display functionality
- [X] T034 [US3] Implement chat input field and submit functionality
- [X] T035 [US3] Add loading states and 'AI is thinking' indicators
- [X] T036 [US3] Connect UI to the /chat endpoint with proper error handling
- [X] T037 [US3] Implement JWT token passing from frontend auth to chat endpoint
- [X] T038 [US3] Style chat UI components to match existing application design
- [X] T039 [US3] Add scroll functionality for long chat histories

## PHASE 6: INTEGRATION & REFINEMENT

**Goal**: Connect all components and implement multi-turn conversation logic.

**Independent Test Criteria**: Complete end-to-end flow from user input to AI response with appropriate tool calls.

- [X] T040 [US4] Implement JWT token passing from Phase 2 Auth to MCP server for authorized API calls
- [X] T041 [US4] Add multi-turn conversation logic handling (e.g., follow-up questions)
- [ ] T042 [US4] Test multi-turn scenarios: 'Add a task' -> Agent: 'What is the title?' -> 'Meeting'
- [X] T043 [US4] Implement conversation persistence and session management
- [X] T044 [US4] Add comprehensive error handling for disconnected services
- [X] T045 [US4] Conduct end-to-end integration testing
- [ ] T046 [US4] Optimize performance and responsiveness
- [ ] T047 [US4] Final verification of complete conversational flow
- [X] T048 [US4] Create deployment configuration for all components

## DEPENDENCIES

- User Story 1 (MCP Server) must be completed before User Story 2 (Agent Logic)
- User Story 2 (Agent Logic) must be completed before User Story 3 (Chat UI)
- User Story 3 (Chat UI) must be completed before User Story 4 (Integration)

## PARALLEL EXECUTION OPPORTUNITIES

- T002, T003: Python environments can be set up in parallel
- T008, T009: Base structures for MCP server and Agent Logic can be created in parallel
- T016-T019: MCP tools can be implemented in parallel once base structure is ready
- T032-T039: Chat UI components can be developed in parallel with backend work

## IMPLEMENTATION STRATEGY

**MVP Scope**: Implement User Story 1 (MCP Server) and User Story 2 (Agent Logic) to create a functional AI agent that can respond to natural language and call tools.

**Incremental Delivery**:
1. Phase 1-2: Complete setup and foundational components
2. Phase 3: MCP server with basic tools working
3. Phase 4: AI agent that can call tools
4. Phase 5: UI for user interaction
5. Phase 6: Complete integration and refinement