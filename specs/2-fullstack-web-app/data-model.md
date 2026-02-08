# Data Model: Full-Stack Web App with Persistence

## Overview
This document defines the data structures and relationships for the full-stack web application with persistent storage and authentication.

## Primary Entities

### User Entity
The User entity represents an authenticated user in the system.

#### Attributes
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | String (UUID) | Yes | Unique identifier for the user |
| email | String | Yes | User's email address (unique) |
| password_hash | String | Yes | Hashed password using bcrypt |
| created_at | DateTime | Yes | Timestamp when the user account was created |
| updated_at | DateTime | Yes | Timestamp when the user account was last updated |

#### Validation Rules
- **id**: Must be a valid UUID string
- **email**: Must be a valid email format and unique across all users
- **password_hash**: Must be a valid bcrypt hash (minimum length enforced by bcrypt)
- **created_at**: Must be a valid datetime object
- **updated_at**: Must be a valid datetime object

#### Methods
- `verify_password(plain_password)`: Verify a plaintext password against the stored hash
- `hash_password(plain_password)`: Create a bcrypt hash from a plaintext password

### Todo Entity
The Todo entity represents a single todo task in the application.

#### Attributes
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | String (UUID) | Yes | Unique identifier for the task |
| title | String | Yes | The title/description of the task |
| description | String | No | Optional detailed description of the task |
| status | String | Yes | Current status of the task ('pending', 'completed') |
| priority | String | Yes | Priority level ('low', 'medium', 'high') |
| user_id | String (UUID) | Yes | Foreign key linking to the user who owns the task |
| created_at | DateTime | Yes | Timestamp when the task was created |
| updated_at | DateTime | Yes | Timestamp when the task was last updated |

#### Validation Rules
- **id**: Must be a valid UUID string
- **title**: Must be non-empty string, max length 255 characters
- **description**: Optional, max length 1000 characters
- **status**: Must be one of ['pending', 'completed']
- **priority**: Must be one of ['low', 'medium', 'high']
- **user_id**: Must be a valid UUID referencing an existing user
- **created_at**: Must be a valid datetime object
- **updated_at**: Must be a valid datetime object

#### State Transitions
- **Initial State**: 'pending' (default when created)
- **Transitions**:
  - 'pending' → 'completed' (when marked as done)
  - 'completed' → 'pending' (when unmarked)

#### Methods
- `is_completed()`: Return boolean indicating completion status
- `is_high_priority()`: Return boolean indicating if task has high priority

### Session Entity
The Session entity represents an authenticated user session.

#### Attributes
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | String (UUID) | Yes | Unique identifier for the session |
| user_id | String (UUID) | Yes | Foreign key linking to the user |
| jwt_token | String | Yes | The JWT token for the session |
| expires_at | DateTime | Yes | Expiration timestamp for the token |
| created_at | DateTime | Yes | Timestamp when the session was created |

#### Validation Rules
- **id**: Must be a valid UUID string
- **user_id**: Must be a valid UUID referencing an existing user
- **jwt_token**: Must be a valid JWT format
- **expires_at**: Must be a future datetime object
- **created_at**: Must be a valid datetime object

#### Methods
- `is_expired()`: Return boolean indicating if the session has expired
- `extend_expiration()`: Extend the session expiration time

## Relationships

### User-Todo Relationship
- **Relationship**: One-to-Many (One User to Many Todos)
- **Cardinality**: One User to 0..* Todos
- **Multiplicity**: Each Todo belongs to exactly one User
- **Foreign Key**: Todo.user_id → User.id
- **Cascading**: Deleting a user deletes all their associated todos

### User-Session Relationship
- **Relationship**: One-to-Many (One User to Many Sessions)
- **Cardinality**: One User to 0..* Sessions
- **Multiplicity**: Each Session belongs to exactly one User
- **Foreign Key**: Session.user_id → User.id
- **Cascading**: When a user is deleted, their sessions are invalidated

## Data Access Patterns

### Query Patterns
1. **Get user's todos**: Retrieve all todos for a specific user
2. **Get todo by ID**: Retrieve specific todo by its ID and verify user ownership
3. **Filter todos**: Get todos by status, priority, or other criteria
4. **Validate session**: Check if a JWT token is valid and not expired

### Modification Patterns
1. **Create todo**: Add new todo associated with user
2. **Update todo**: Modify existing todo properties (verify user ownership)
3. **Delete todo**: Remove todo from collection (verify user ownership)
4. **Update status**: Change todo completion status
5. **Create session**: Register new user session after authentication
6. **Delete session**: Invalidate user session on logout

## Serialization Format

### Internal Representation
Entities are stored internally with the following structure:

**User:**
```python
{
    "id": "uuid-string",
    "email": "user@example.com",
    "password_hash": "bcrypt-hash-string",
    "created_at": "datetime-object",
    "updated_at": "datetime-object"
}
```

**Todo:**
```python
{
    "id": "uuid-string",
    "title": "task title",
    "description": "optional description",
    "status": "pending|completed",
    "priority": "low|medium|high",
    "user_id": "uuid-string",
    "created_at": "datetime-object",
    "updated_at": "datetime-object"
}
```

**Session:**
```python
{
    "id": "uuid-string",
    "user_id": "uuid-string",
    "jwt_token": "jwt-token-string",
    "expires_at": "datetime-object",
    "created_at": "datetime-object"
}
```

## Constraints and Business Rules

### Uniqueness
- Each user must have a unique email address
- Each session token should be unique and verifiable

### Completeness
- Every todo must have a title, status, and priority
- Every todo must be associated with a valid user
- Every user must have a valid email address

### Consistency
- Todo status can only be 'pending' or 'completed'
- Todo priority can only be 'low', 'medium', or 'high'
- User passwords must be properly hashed before storage
- Sessions must be tied to valid user accounts

## Performance Considerations

### Indexes
- **User.email**: Unique index for fast login lookups
- **Todo.user_id**: Index for efficient user todo retrieval
- **Todo.status**: Index for filtering by status
- **Todo.priority**: Index for sorting by priority
- **Session.jwt_token**: Index for fast session validation
- **Session.expires_at**: Index for efficient cleanup of expired sessions

### Time Complexity
- **Create User**: O(1) - insert into users table
- **Get User Todos**: O(log n + m) - indexed lookup where n is total todos and m is user's todos
- **Get Todo by ID**: O(log n) - indexed lookup
- **Update Todo**: O(log n) - indexed lookup and update
- **Delete Todo**: O(log n) - indexed lookup and deletion
- **Validate Session**: O(log n) - indexed lookup of token

### Memory Usage
- Memory usage scales with the number of users and their associated data
- Session storage requires additional memory for active user sessions
- Consider implementing session cleanup for expired tokens