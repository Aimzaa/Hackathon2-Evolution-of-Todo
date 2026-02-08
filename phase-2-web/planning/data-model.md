# Data Model for Phase 2: Full-Stack Web App

## User Entity
- **Fields**:
  - id: Integer (Primary Key, Auto-increment)
  - email: String (Unique, Required, Max 255 chars)
  - hashed_password: String (Required, Max 255 chars)
  - created_at: DateTime (Default: current timestamp)
  - updated_at: DateTime (Default: current timestamp, Updates on change)

- **Validation Rules**:
  - Email must be valid email format
  - Email must be unique across all users
  - Password must be properly hashed

## Todo Entity
- **Fields**:
  - id: Integer (Primary Key, Auto-increment)
  - user_id: Integer (Foreign Key to User.id, Required)
  - title: String (Required, Max 255 chars)
  - description: Text (Optional)
  - status: String (Enum: 'pending', 'completed', 'archived', Default: 'pending')
  - priority: String (Enum: 'low', 'medium', 'high', Default: 'medium')
  - created_at: DateTime (Default: current timestamp)
  - updated_at: DateTime (Default: current timestamp, Updates on change)

- **Validation Rules**:
  - Title must not be empty
  - Status must be one of the allowed values
  - Priority must be one of the allowed values
  - User_id must reference an existing user

## Relationships
- User (1) <---> (Many) Todo
  - One user can have many todos
  - Todos are deleted when user is deleted (CASCADE)

## State Transitions
- Todo Status:
  - pending -> completed (when user marks as done)
  - completed -> pending (when user unmarks as done)
  - pending -> archived (when user archives)
  - completed -> archived (when user archives completed task)
  - archived -> pending (when user restores)