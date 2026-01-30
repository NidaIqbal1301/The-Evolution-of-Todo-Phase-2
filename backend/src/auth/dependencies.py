from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from .utils import verify_token
from jose import JWTError
from pydantic import BaseModel

class TokenData(BaseModel):
    username: Optional[str] = None

# Security scheme for API docs
security_scheme = HTTPBearer()

def get_current_user_optional(credentials: HTTPAuthorizationCredentials = Depends(security_scheme)) -> Optional[TokenData]:
    """
    Optional dependency to get the current user from JWT token.
    Returns None if no token is provided or if token is invalid.
    """
    try:
        if not credentials or not credentials.credentials:
            return None

        payload = verify_token(credentials.credentials)

        if payload is None:
            return None

        username: str = payload.get("sub")
        if username is None:
            return None

        token_data = TokenData(username=username)
        return token_data
    except JWTError:
        return None

def get_current_active_user(current_user: Optional[TokenData] = Depends(get_current_user_optional)):
    """
    Dependency to get the current active user.
    Raises 401 if no valid user is found.
    """
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return current_user