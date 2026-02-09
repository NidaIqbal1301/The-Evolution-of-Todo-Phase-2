from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlmodel import Session, select
from ...database.session import get_session
from ...core.security import get_current_user
from ...models.todo import Todo, TodoCreate, TodoRead, TodoUpdate
from datetime import datetime
import uuid

router = APIRouter()

@router.post("/", response_model=TodoRead, status_code=status.HTTP_201_CREATED)
async def create_todo(
    todo: TodoCreate,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Create a new todo item associated with the authenticated user.
    The owner_id is extracted from the JWT token, not from the request body.
    """
    # Create a new Todo instance with the authenticated user as owner
    db_todo = Todo(
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        owner_id=uuid.UUID(current_user_id) if isinstance(current_user_id, str) else current_user_id
    )

    # Add to session and commit
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo

@router.get("/", response_model=List[TodoRead])
async def read_todos(
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session),
    skip: int = 0,
    limit: int = 100
):
    """
    Retrieve a list of todos for the authenticated user.
    Only returns todos that belong to the authenticated user.
    """
    # Query for todos belonging to the current user
    statement = select(Todo).where(Todo.owner_id == current_user_id).offset(skip).limit(limit)
    todos = session.exec(statement).all()

    return todos

@router.get("/{todo_id}", response_model=TodoRead)
async def read_todo(
    todo_id: uuid.UUID,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Retrieve a specific todo by ID.
    Only succeeds if the todo belongs to the authenticated user.
    """
    # First check if the todo exists and belongs to the user
    statement = select(Todo).where(Todo.id == todo_id).where(Todo.owner_id == current_user_id)
    todo = session.exec(statement).first()

    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or you don't have permission to access it"
        )

    return todo

@router.patch("/{todo_id}", response_model=TodoRead)
async def update_todo(
    todo_id: uuid.UUID,
    todo_update: TodoUpdate,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Update a specific todo by ID.
    Only succeeds if the todo belongs to the authenticated user.
    """
    # First check if the todo exists and belongs to the user
    statement = select(Todo).where(Todo.id == todo_id).where(Todo.owner_id == current_user_id)
    db_todo = session.exec(statement).first()

    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or you don't have permission to update it"
        )

    # Update the todo with the provided fields
    update_data = todo_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if hasattr(db_todo, field) and field != "id" and field != "owner_id" and field != "created_at":
            setattr(db_todo, field, value)

    # Update the updated_at timestamp
    db_todo.updated_at = datetime.utcnow()

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo

@router.patch("/{todo_id}/toggle", response_model=TodoRead)
async def toggle_todo_completion(
    todo_id: uuid.UUID,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a specific todo by ID.
    Only succeeds if the todo belongs to the authenticated user.
    """
    # First check if the todo exists and belongs to the user
    statement = select(Todo).where(Todo.id == todo_id).where(Todo.owner_id == current_user_id)
    db_todo = session.exec(statement).first()

    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or you don't have permission to update it"
        )

    # Toggle the completion status
    db_todo.completed = not db_todo.completed
    db_todo.updated_at = datetime.utcnow()

    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)

    return db_todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(
    todo_id: uuid.UUID,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """
    Delete a specific todo by ID.
    Only succeeds if the todo belongs to the authenticated user.
    """
    # First check if the todo exists and belongs to the user
    statement = select(Todo).where(Todo.id == todo_id).where(Todo.owner_id == current_user_id)
    db_todo = session.exec(statement).first()

    if not db_todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Todo not found or you don't have permission to delete it"
        )

    session.delete(db_todo)
    session.commit()

    return