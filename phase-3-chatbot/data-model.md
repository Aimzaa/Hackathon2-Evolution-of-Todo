# Data Model: AI Chatbot Agent for Todo Management

## 1. Entity Definitions

### 1.1 User
**Description**: Represents a user in the system
**Fields**:
- `id` (integer): Unique identifier
- `username` (string): User's chosen name
- `email` (string): User's email address
- `created_at` (datetime): Account creation timestamp
- `updated_at` (datetime): Last update timestamp

**Validation Rules**:
- Username must be unique
- Email must be valid format
- Email must be unique

### 1.2 Task
**Description**: Represents a todo item
**Fields**:
- `id` (integer): Unique identifier
- `title` (string): Task title/description
- `description` (string): Detailed description
- `completed` (boolean): Completion status
- `priority` (string): Priority level (low, medium, high)
- `due_date` (datetime): Deadline for task
- `category` (string): Task category
- `user_id` (integer): Owner of the task
- `created_at` (datetime): Creation timestamp
- `updated_at` (datetime): Last update timestamp

**Validation Rules**:
- Title is required
- Priority must be one of low, medium, high
- User_id must reference valid user

**State Transitions**:
- `pending` → `completed` (via complete_task tool)
- `completed` → `pending` (via update_task tool)

### 1.3 Conversation
**Description**: Represents a user's conversation with the AI agent
**Fields**:
- `id` (integer): Unique identifier
- `user_id` (integer): Associated user
- `created_at` (datetime): Conversation start time
- `updated_at` (datetime): Last activity time
- `context` (json): Conversation context data

**Validation Rules**:
- User_id must reference valid user

### 1.4 Message
**Description**: Represents a message in a conversation
**Fields**:
- `id` (integer): Unique identifier
- `conversation_id` (integer): Associated conversation
- `role` (string): Message sender (user, ai)
- `content` (string): Message content
- `timestamp` (datetime): When message was sent

**Validation Rules**:
- Role must be 'user' or 'ai'
- Conversation_id must reference valid conversation

## 2. Relationships

### 2.1 User and Task
- One user can have many tasks (one-to-many)
- User.id → Task.user_id (foreign key)

### 2.2 User and Conversation
- One user can have many conversations (one-to-many)
- User.id → Conversation.user_id (foreign key)

### 2.3 Conversation and Message
- One conversation can have many messages (one-to-many)
- Conversation.id → Message.conversation_id (foreign key)

## 3. MCP Tool Data Structures

### 3.1 add_todo Input
- `title` (string, required): Task title
- `description` (string, optional): Detailed description
- `priority` (string, optional): Priority level (default: medium)

### 3.2 list_todos Input
- `status_filter` (string, optional): Filter by status (all, pending, completed)

### 3.3 complete_todo Input
- `task_id` (integer, required): ID of task to complete

### 3.4 delete_todo Input
- `task_id` (integer, required): ID of task to delete

### 3.5 Tool Response Structures
- Success: `{ "success": true, "result": { ... } }`
- Error: `{ "success": false, "error": "error message" }`