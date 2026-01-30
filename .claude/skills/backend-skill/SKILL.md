---
name: backend-skill
description: Build FastAPI backend routes, handle requests/responses, and manage database connections using SQLModel and Neon Serverless PostgreSQL.
---

# Backend Skill – FastAPI, Routes, Requests, and Database

## Instructions

1. **FastAPI Route Generation**
   - Define RESTful API endpoints using FastAPI clearly
   - Separate route handlers, services, and database logic
   - Handle path parameters, query parameters, and request validation safely

2. **Request & Response Handling**
   - Validate incoming request payloads using Pydantic/SQLModel models
   - Structure responses consistently
   - Handle errors gracefully and securely
   - Apply authentication and authorization where required
   - Include proper HTTP status codes and messages

3. **Database Connection**
   - Connect to **Neon Serverless PostgreSQL** safely
   - Use **SQLModel** for defining database models and queries
   - Manage database sessions or connection pooling efficiently
   - Use prepared statements or ORM queries to prevent SQL injection
   - Ensure transactional safety and integrity where needed

4. **Service Layer**
   - Implement a service layer to handle business logic
   - Keep route handlers minimal and focused on request/response
   - Ensure database operations are performed securely and efficiently

## Best Practices

- Follow clean separation of concerns (routes, services, data models)
- Validate all incoming requests and sanitize inputs
- Use environment variables for database credentials
- Handle exceptions consistently across routes
- Prefer minimal, maintainable code patterns
- Document API endpoints and expected responses clearly
- Optimize queries and models for performance on Neon Serverless Postgres
- Keep FastAPI app modular (routers, dependencies, middleware)
- Apply security best practices (JWT auth, rate limiting, input validation)

## Example Structure

```python
# FastAPI + SQLModel + Neon Serverless PostgreSQL example
from fastapi import FastAPI, APIRouter, HTTPException
from sqlmodel import SQLModel, Field, Session, select
from database import get_session

app = FastAPI()
router = APIRouter()

class User(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    email: str
    password_hash: str

@router.get("/user/{user_id}")
async def read_user(user_id: int):
    with Session(get_session()) as session:
        user = session.exec(select(User).where(User.id == user_id)).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return {"id": user.id, "email": user.email}

app.include_router(router)
