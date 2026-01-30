# Data Model: Todo Management System

## Entities

### Todo
- **Fields**:
  - id: UUID (primary key) - Unique identifier for the todo
  - title: string (required) - The main text of the todo
  - description: string (optional) - Additional details about the todo
  - completed: boolean - Whether the todo is completed or not
  - owner_id: UUID (foreign key) - Reference to the user who owns this todo
  - created_at: DateTime - Timestamp when the todo was created
  - updated_at: DateTime - Timestamp when the todo was last updated

- **Validation rules**:
  - Title must be between 1 and 255 characters
  - Owner ID must reference an existing user
  - Created at and updated at must be valid timestamps
  - Completed must be a boolean value (true/false)

- **Relationships**:
  - Belongs to one User (owner)
  - Each user can have many Todos

- **Constraints**:
  - Foreign key constraint on owner_id to users table
  - Index on owner_id for efficient querying by user
  - Index on completed for efficient filtering

## Database Schema (SQLModel)

```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime
import uuid

if TYPE_CHECKING:
    from backend.src.models.user import User

class TodoBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)

class Todo(TodoBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    owner_id: uuid.UUID = Field(foreign_key="user.id", nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to user
    owner: "User" = Relationship(back_populates="todos")

class TodoCreate(TodoBase):
    pass

class TodoRead(TodoBase):
    id: uuid.UUID
    owner_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

class TodoUpdate(SQLModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: Optional[bool] = None
```

## Access Control

### Ownership Rules
- Users can only access todos where owner_id matches their user ID
- Users cannot access other users' todos
- All todo operations require authentication and ownership verification
- Backend must extract user ID from JWT and verify ownership before any operation

## Indexing Strategy
- Primary key index on id (auto-generated)
- Foreign key index on owner_id for efficient user-based queries
- Composite index on (owner_id, completed) for efficient filtering by user and status