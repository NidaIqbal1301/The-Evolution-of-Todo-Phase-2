# Todo API Documentation

## Overview

This API provides authenticated todo management with full CRUD operations and completion status toggling. All endpoints require JWT authentication.

## Authentication

All endpoints require a valid JWT token in the Authorization header:

```
Authorization: Bearer <jwt-token>
```

The JWT token should contain the user ID in the `sub` claim.

## Endpoints

### Create Todo

```
POST /api/v1/todos
```

Create a new todo item associated with the authenticated user.

**Request Body:**
```json
{
  "title": "string (required, max 255 chars)",
  "description": "string (optional, max 1000 chars)",
  "completed": "boolean (default: false)"
}
```

**Response:**
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "owner_id": "uuid",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### Get All Todos

```
GET /api/v1/todos
```

Retrieve all todos for the authenticated user.

**Query Parameters:**
- `skip`: number of records to skip (default: 0)
- `limit`: maximum number of records to return (default: 100)

**Response:**
```json
[
  {
    "id": "uuid",
    "title": "string",
    "description": "string or null",
    "completed": "boolean",
    "owner_id": "uuid",
    "created_at": "datetime",
    "updated_at": "datetime"
  }
]
```

### Get Specific Todo

```
GET /api/v1/todos/{todo_id}
```

Retrieve a specific todo by ID.

**Path Parameters:**
- `todo_id`: UUID of the todo to retrieve

**Response:**
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "owner_id": "uuid",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### Update Todo

```
PATCH /api/v1/todos/{todo_id}
```

Partially update a todo by ID.

**Path Parameters:**
- `todo_id`: UUID of the todo to update

**Request Body:**
```json
{
  "title": "string (optional)",
  "description": "string (optional)",
  "completed": "boolean (optional)"
}
```

**Response:**
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string or null",
  "completed": "boolean",
  "owner_id": "uuid",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### Delete Todo

```
DELETE /api/v1/todos/{todo_id}
```

Delete a specific todo by ID.

**Path Parameters:**
- `todo_id`: UUID of the todo to delete

**Response:**
- Status: 204 No Content

## Error Responses

### 401 Unauthorized
When the JWT token is missing or invalid.

### 403 Forbidden
When the user doesn't have permission to access the requested resource (e.g., trying to access another user's todo).

### 404 Not Found
When the requested todo doesn't exist.

## Security Measures

- All endpoints require JWT authentication
- Users can only access their own todos
- Input validation on all fields
- Rate limiting on all endpoints
- SQL injection protection through ORM usage
- Cross-site request forgery protection through JWT usage