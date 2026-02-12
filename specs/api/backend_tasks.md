# Backend Tasks API Specification

## Purpose
This document specifies the task management API endpoints for the Todo Full-Stack Web Application backend. It defines the interface contracts for creating, retrieving, updating, and deleting user tasks with strict ownership enforcement.

## Base Path
```
/api/tasks
```

## Authentication Method
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Common Response Structure

### Success Response
```json
{
  "success": true,
  "data": { /* endpoint-specific data */ }
}
```

### Error Response
```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": {}
  }
}
```

## Data Models

### Task Object
```json
{
  "id": "string",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "owner_id": "string",
  "created_at": "timestamp",
  "updated_at": "timestamp"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| id | string | Yes | Unique identifier for the task |
| title | string | Yes | Task title (max 255 chars) |
| description | string | No | Task description (max 1000 chars) |
| completed | boolean | Yes | Completion status |
| owner_id | string | Yes | ID of the task owner |
| created_at | timestamp | Yes | Creation timestamp |
| updated_at | timestamp | Yes | Last update timestamp |

## Endpoints

### GET /api/tasks
Retrieve all tasks owned by the authenticated user.

#### Headers
| Name | Type | Required | Description |
|------|------|----------|-------------|
| Authorization | string | Yes | Bearer token: "Bearer {jwt_token}" |

#### Query Parameters
| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| completed | boolean | No | null | Filter by completion status (true/false) |
| limit | integer | No | 50 | Maximum number of tasks to return |
| offset | integer | No | 0 | Number of tasks to skip for pagination |

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "tasks": [
      {
        "id": "string",
        "title": "string",
        "description": "string",
        "completed": "boolean",
        "owner_id": "string",
        "created_at": "timestamp",
        "updated_at": "timestamp"
      }
    ],
    "total": "integer",
    "limit": "integer",
    "offset": "integer"
  }
}
```

#### Error Responses
- **401 Unauthorized**: Invalid or missing JWT token

#### Example Request
```
GET /api/tasks?completed=false&limit=10
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

#### Example Response
```json
{
  "success": true,
  "data": {
    "tasks": [
      {
        "id": "task-123",
        "title": "Complete project proposal",
        "description": "Finish the project proposal document",
        "completed": false,
        "owner_id": "user-456",
        "created_at": "2023-10-15T10:30:00Z",
        "updated_at": "2023-10-15T10:30:00Z"
      }
    ],
    "total": 1,
    "limit": 10,
    "offset": 0
  }
}
```

### POST /api/tasks
Create a new task for the authenticated user.

#### Headers
| Name | Type | Required | Description |
|------|------|----------|-------------|
| Authorization | string | Yes | Bearer token: "Bearer {jwt_token}" |
| Content-Type | string | Yes | application/json |

#### Request Body
```json
{
  "title": "string",
  "description": "string"
}
```

#### Request Schema
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| title | string | Yes | Max 255 characters, non-empty |
| description | string | No | Max 1000 characters |

#### Success Response (201 Created)
```json
{
  "success": true,
  "data": {
    "id": "string",
    "title": "string",
    "description": "string",
    "completed": "boolean",
    "owner_id": "string",
    "created_at": "timestamp",
    "updated_at": "timestamp"
  }
}
```

#### Error Responses
- **400 Bad Request**: Invalid request body
- **401 Unauthorized**: Invalid or missing JWT token
- **422 Unprocessable Entity**: Validation errors

#### Example Request
```
POST /api/tasks
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "title": "Buy groceries",
  "description": "Milk, eggs, bread, and fruits"
}
```

#### Example Response
```json
{
  "success": true,
  "data": {
    "id": "task-789",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread, and fruits",
    "completed": false,
    "owner_id": "user-456",
    "created_at": "2023-10-15T11:00:00Z",
    "updated_at": "2023-10-15T11:00:00Z"
  }
}
```

### PUT /api/tasks/{id}
Update an existing task owned by the authenticated user.

#### Path Parameters
| Name | Type | Required | Description |
|------|------|----------|-------------|
| id | string | Yes | Task identifier |

#### Headers
| Name | Type | Required | Description |
|------|------|----------|-------------|
| Authorization | string | Yes | Bearer token: "Bearer {jwt_token}" |
| Content-Type | string | Yes | application/json |

#### Request Body
```json
{
  "title": "string",
  "description": "string",
  "completed": "boolean"
}
```

#### Request Schema
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| title | string | Yes | Max 255 characters, non-empty |
| description | string | No | Max 1000 characters |
| completed | boolean | No | Boolean value for completion status |

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "id": "string",
    "title": "string",
    "description": "string",
    "completed": "boolean",
    "owner_id": "string",
    "created_at": "timestamp",
    "updated_at": "timestamp"
  }
}
```

#### Error Responses
- **400 Bad Request**: Invalid request body
- **401 Unauthorized**: Invalid or missing JWT token
- **404 Not Found**: Task not found or not owned by user
- **422 Unprocessable Entity**: Validation errors

#### Example Request
```
PUT /api/tasks/task-789
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "title": "Buy groceries for dinner party",
  "description": "Milk, eggs, bread, fruits, and vegetables",
  "completed": true
}
```

#### Example Response
```json
{
  "success": true,
  "data": {
    "id": "task-789",
    "title": "Buy groceries for dinner party",
    "description": "Milk, eggs, bread, fruits, and vegetables",
    "completed": true,
    "owner_id": "user-456",
    "created_at": "2023-10-15T11:00:00Z",
    "updated_at": "2023-10-15T12:30:00Z"
  }
}
```

### PATCH /api/tasks/{id}/complete
Toggle the completion status of a task owned by the authenticated user.

#### Path Parameters
| Name | Type | Required | Description |
|------|------|----------|-------------|
| id | string | Yes | Task identifier |

#### Headers
| Name | Type | Required | Description |
|------|------|----------|-------------|
| Authorization | string | Yes | Bearer token: "Bearer {jwt_token}" |
| Content-Type | string | No | application/json (optional) |

#### Request Body (Optional)
```json
{
  "completed": "boolean"
}
```

#### Request Schema
| Field | Type | Required | Validation |
|-------|------|----------|------------|
| completed | boolean | No | Boolean value to set completion status |

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "id": "string",
    "title": "string",
    "description": "string",
    "completed": "boolean",
    "owner_id": "string",
    "created_at": "timestamp",
    "updated_at": "timestamp"
  }
}
```

#### Error Responses
- **400 Bad Request**: Invalid request body
- **401 Unauthorized**: Invalid or missing JWT token
- **404 Not Found**: Task not found or not owned by user
- **422 Unprocessable Entity**: Validation errors

#### Example Request
```
PATCH /api/tasks/task-789/complete
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "completed": false
}
```

#### Example Response
```json
{
  "success": true,
  "data": {
    "id": "task-789",
    "title": "Buy groceries for dinner party",
    "description": "Milk, eggs, bread, fruits, and vegetables",
    "completed": false,
    "owner_id": "user-456",
    "created_at": "2023-10-15T11:00:00Z",
    "updated_at": "2023-10-15T12:45:00Z"
  }
}
```

### DELETE /api/tasks/{id}
Delete a task owned by the authenticated user.

#### Path Parameters
| Name | Type | Required | Description |
|------|------|----------|-------------|
| id | string | Yes | Task identifier |

#### Headers
| Name | Type | Required | Description |
|------|------|----------|-------------|
| Authorization | string | Yes | Bearer token: "Bearer {jwt_token}" |

#### Success Response (200 OK)
```json
{
  "success": true,
  "data": {
    "message": "Task deleted successfully"
  }
}
```

#### Error Responses
- **401 Unauthorized**: Invalid or missing JWT token
- **404 Not Found**: Task not found or not owned by user

#### Example Request
```
DELETE /api/tasks/task-789
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

#### Example Response
```json
{
  "success": true,
  "data": {
    "message": "Task deleted successfully"
  }
}
```

## Common Error Codes

| Code | HTTP Status | Description |
|------|-------------|-------------|
| TASK_001 | 401 | Missing authorization header |
| TASK_002 | 401 | Invalid authorization header format |
| TASK_003 | 401 | Invalid JWT token |
| TASK_004 | 404 | Task not found or not owned by user |
| TASK_005 | 400 | Malformed request body |
| TASK_006 | 422 | Validation error in request data |
| TASK_007 | 409 | Conflict with current task state |
| TASK_008 | 500 | Internal task service error |

## Security Requirements

### SR 1: Ownership Enforcement
- All operations must verify the task belongs to the authenticated user
- The user ID must come exclusively from the verified JWT claims
- Return 404 for tasks that don't belong to the authenticated user
- Never reveal that a task exists if it's owned by another user

### SR 2: Input Validation
- Title must be 1-255 characters
- Description must be 0-1000 characters
- Validate data types for all fields
- Sanitize inputs to prevent injection attacks

### SR 3: Information Disclosure
- Don't reveal specific reasons for 404 responses
- Generic error messages for security
- Detailed logs kept server-side for debugging
- Prevent enumeration of other users' tasks

## Validation Rules

### VR 1: Task Creation
- Title is required and must be 1-255 characters
- Description is optional and must be 0-1000 characters
- Completed defaults to false if not provided
- Owner ID is automatically set from JWT claims

### VR 2: Task Updates
- Title must be 1-255 characters if provided
- Description must be 0-1000 characters if provided
- Completed must be a boolean if provided
- Other fields remain unchanged if not specified

### VR 3: Task ID Validation
- Task ID must be a valid identifier format
- Task must exist and be owned by the authenticated user
- Return 404 if task doesn't exist or isn't owned by user
- No special characters validation beyond identifier format

## Rate Limiting
- Task endpoints should implement rate limiting
- Limit: 60 requests per minute per authenticated user
- Separate limits for different operation types if needed
- Exponential backoff after repeated failures

## CORS Policy
- Allow requests from configured frontend origins only
- Include credentials in allowed headers
- Preflight requests should be handled appropriately
- Origin validation to prevent cross-site request forgery

## Logging Requirements
- Log all task operations (create, read, update, delete)
- Include timestamp, user ID, and operation type
- Track performance metrics for each endpoint
- Flag unusual patterns of activity