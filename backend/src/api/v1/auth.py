from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import timedelta
import uuid
from sqlmodel import Session, select
from ...models.user import UserCreate, User, UserRead
from ...auth.utils import get_password_hash, verify_password
from ...core.security import create_access_token
from ...auth.dependencies import security_scheme
from ...logging_config import log_auth_event, log_security_event
from ...database.session import get_session

router = APIRouter()

# Request and Response models
class UserRegisterRequest(BaseModel):
    email: EmailStr
    password: str

class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    email: EmailStr
    created_at: str
    updated_at: str
    is_active: bool

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

class AuthResponse(BaseModel):
    success: bool
    user: UserResponse
    token: TokenResponse

@router.post("/signup", response_model=AuthResponse)
async def register_user(user_data: UserRegisterRequest, session: Session = Depends(get_session)):
    """
    Register a new user with email and password.
    """
    # Check if user already exists
    existing_user = session.exec(select(User).where(User.email == user_data.email)).first()
    if existing_user:
        log_security_event(
            event_type="duplicate_registration_attempt",
            user_email=user_data.email,
            severity="medium",
            details={"attempted_registration": True}
        )
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists"
        )

    # Create new user
    hashed_password = get_password_hash(user_data.password)

    db_user = User(
        email=user_data.email,
        hashed_password=hashed_password,
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    # Create access token
    access_token_expires = timedelta(minutes=15)  # 15 minutes
    access_token = create_access_token(
        data={"sub": str(db_user.id), "user_email": user_data.email},
        expires_delta=access_token_expires
    )

    # Prepare response
    user_response = UserResponse(
        id=str(db_user.id),
        email=db_user.email,
        created_at=str(db_user.created_at),
        updated_at=str(db_user.updated_at),
        is_active=db_user.is_active
    )

    token_response = TokenResponse(
        access_token=access_token,
        token_type="bearer"
    )

    auth_response = AuthResponse(
        success=True,
        user=user_response,
        token=token_response
    )

    # Log successful registration
    log_auth_event(
        event_type="user_registration",
        user_email=user_data.email,
        success=True,
        details={"user_id": str(db_user.id)}
    )

    return auth_response

@router.post("/signin", response_model=AuthResponse)
async def login_user(login_data: UserLoginRequest, session: Session = Depends(get_session)):
    """
    Authenticate user with email and password.
    """
    # Retrieve user from database
    user_record = session.exec(select(User).where(User.email == login_data.email)).first()

    if not user_record or not verify_password(
        login_data.password,
        user_record.hashed_password
    ):
        # Log failed login attempt
        log_security_event(
            event_type="failed_login_attempt",
            user_email=login_data.email,
            severity="medium",
            details={"ip_address": "unknown"}  # In real app, get from request
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Check if user is active
    if not user_record.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Inactive user account",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token_expires = timedelta(minutes=15)  # 15 minutes
    access_token = create_access_token(
        data={"sub": str(user_record.id), "user_email": login_data.email},
        expires_delta=access_token_expires
    )

    # Prepare response
    user_response = UserResponse(
        id=str(user_record.id),
        email=user_record.email,
        created_at=str(user_record.created_at),
        updated_at=str(user_record.updated_at),
        is_active=user_record.is_active
    )

    token_response = TokenResponse(
        access_token=access_token,
        token_type="bearer"
    )

    auth_response = AuthResponse(
        success=True,
        user=user_response,
        token=token_response
    )

    # Log successful login
    log_auth_event(
        event_type="user_login",
        user_email=login_data.email,
        success=True,
        details={"user_id": str(user_record.id)}
    )

    return auth_response