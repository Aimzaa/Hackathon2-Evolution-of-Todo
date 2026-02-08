# API Contracts: Full-Stack Web App with Persistence

## Overview
This document defines the API contracts for the full-stack web application with persistent storage and authentication.

## Authentication Endpoints

### POST /auth/register
Register a new user account.

#### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Response - 201 Created
```json
{
  "id": "uuid-string",
  "email": "user@example.com",
  "created_at": "2026-01-30T10:00:00Z"
}
```

#### Response - 400 Bad Request
```json
{
  "detail": "Email already registered"
}
```

#### Response - 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "Value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

### POST /auth/login
Authenticate user and return JWT token.

#### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Response - 200 OK
```json
{
  "access_token": "jwt-token-string",
  "token_type": "bearer"
}
```

#### Response - 401 Unauthorized
```json
{
  "detail": "Incorrect email or password"
}
```

### POST /auth/logout
Logout user and invalidate session.

#### Headers
```
Authorization: Bearer {jwt-token}
```

#### Response - 200 OK
```json
{
  "message": "Successfully logged out"
}
```

## Todo Management Endpoints

### GET /todos
Retrieve all todos for the authenticated user.

#### Headers
```
Authorization: Bearer {jwt-token}
```

#### Query Parameters
- `status` (optional): Filter by status ('pending', 'completed')
- `priority` (optional): Filter by priority ('low', 'medium', 'high')
- `limit` (optional): Maximum number of results (default: 50)
- `offset` (optional): Number of results to skip (default: 0)

#### Response - 200 OK
```json
[
  {
    "id": "uuid-string",
    "title": "Task title",
    "description": "Task description",
    "status": "pending",
    "priority": "high",
    "user_id": "user-uuid-string",
    "created_at": "2026-01-30T10:00:00Z",
    "updated_at": "2026-01-30T10:00:00Z"
  }
]
```

### POST /todos
Create a new todo for the authenticated user.

#### Headers
```
Authorization: Bearer {jwt-token}
Content-Type: application/json
```

#### Request
```json
{
  "title": "New task",
  "description": "Task description",
  "status": "pending",
  "priority": "medium"
}
```

#### Response - 201 Created
```json
{
  "id": "uuid-string",
  "title": "New task",
  "description": "Task description",
  "status": "pending",
  "priority": "medium",
  "user_id": "user-uuid-string",
  "created_at": "2026-01-30T10:00:00Z",
  "updated_at": "2026-01-30T10:00:00Z"
}
```

#### Response - 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "Field required",
      "type": "value_error.missing"
    }
  ]
}
```

### GET /todos/{id}
Retrieve a specific todo by ID.

#### Headers
```
Authorization: Bearer {jwt-token}
```

#### Path Parameters
- `id`: UUID of the todo to retrieve

#### Response - 200 OK
```json
{
  "id": "uuid-string",
  "title": "Task title",
  "description": "Task description",
  "status": "pending",
  "priority": "high",
  "user_id": "user-uuid-string",
  "created_at": "2026-01-30T10:00:00Z",
  "updated_at": "2026-01-30T10:00:00Z"
}
```

#### Response - 404 Not Found
```json
{
  "detail": "Todo not found"
}
```

#### Response - 403 Forbidden
```json
{
  "detail": "Not authorized to access this todo"
}
```

### PUT /todos/{id}
Update an existing todo.

#### Headers
```
Authorization: Bearer {jwt-token}
Content-Type: application/json
```

#### Path Parameters
- `id`: UUID of the todo to update

#### Request
```json
{
  "title": "Updated task title",
  "description": "Updated description",
  "status": "completed",
  "priority": "high"
}
```

#### Response - 200 OK
```json
{
  "id": "uuid-string",
  "title": "Updated task title",
  "description": "Updated description",
  "status": "completed",
  "priority": "high",
  "user_id": "user-uuid-string",
  "created_at": "2026-01-30T10:00:00Z",
  "updated_at": "2026-01-30T11:00:00Z"
}
```

### PATCH /todos/{id}
Partially update an existing todo.

#### Headers
```
Authorization: Bearer {jwt-token}
Content-Type: application/json
```

#### Path Parameters
- `id`: UUID of the todo to update

#### Request
```json
{
  "status": "completed"
}
```

#### Response - 200 OK
```json
{
  "id": "uuid-string",
  "title": "Original task title",
  "description": "Original description",
  "status": "completed",
  "priority": "medium",
  "user_id": "user-uuid-string",
  "created_at": "2026-01-30T10:00:00Z",
  "updated_at": "2026-01-30T11:00:00Z"
}
```

### DELETE /todos/{id}
Delete a specific todo.

#### Headers
```
Authorization: Bearer {jwt-token}
```

#### Path Parameters
- `id`: UUID of the todo to delete

#### Response - 204 No Content

#### Response - 404 Not Found
```json
{
  "detail": "Todo not found"
}
```

#### Response - 403 Forbidden
```json
{
  "detail": "Not authorized to delete this todo"
}
```

## Error Handling Contract

### Standard Error Format
All error responses follow this format:
```json
{
  "detail": "Error message explaining what went wrong"
}
```

### HTTP Status Codes
- `200 OK`: Successful GET, PUT, PATCH requests
- `201 Created`: Successful POST requests
- `204 No Content`: Successful DELETE requests
- `400 Bad Request`: Invalid request format or parameters
- `401 Unauthorized`: Missing or invalid authentication
- `403 Forbidden`: Valid authentication but insufficient permissions
- `404 Not Found`: Requested resource does not exist
- `422 Unprocessable Entity`: Validation errors in request body
- `500 Internal Server Error`: Unexpected server error

## Authentication Requirements
- All `/todos/*` endpoints require valid JWT token in Authorization header
- Authentication tokens expire after 24 hours
- Refresh token mechanism not implemented (users must re-login after token expiration)

## Rate Limiting
- All endpoints are limited to 100 requests per minute per IP address
- Exceeding limits results in 429 Too Many Requests response

## Request Size Limits
- Request body maximum size: 10MB
- Individual field maximum lengths:
  - Email: 255 characters
  - Title: 255 characters
  - Description: 1000 characters