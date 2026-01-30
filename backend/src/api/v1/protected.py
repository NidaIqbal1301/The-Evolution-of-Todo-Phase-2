from fastapi import APIRouter, Depends, HTTPException, status
from typing import Optional
from ...auth.middleware import get_current_user
from ...auth.dependencies import get_current_active_user
from ...models.user import TokenData
from ...logging_config import log_auth_event, log_security_event
import uuid

router = APIRouter()

@router.get("/resource")
async def get_protected_resource(current_user: TokenData = Depends(get_current_active_user)):
    """
    Example of a protected endpoint that requires a valid JWT token.
    Only authenticated users can access this resource.
    """
    # Log access to protected resource
    log_auth_event(
        event_type="resource_access",
        user_email=current_user.username,
        success=True,
        details={"resource": "protected_resource", "method": "GET"}
    )

    return {
        "message": f"Hello {current_user.username}, this is a protected resource!",
        "user_info": {
            "email": current_user.username
        },
        "data": [
            {"id": 1, "name": "Sample data 1"},
            {"id": 2, "name": "Sample data 2"}
        ]
    }

@router.get("/profile")
async def get_user_profile(current_user: TokenData = Depends(get_current_active_user)):
    """
    Get the profile of the currently authenticated user.
    User isolation: Only the authenticated user can access their own profile.
    """
    # Log profile access
    log_auth_event(
        event_type="profile_access",
        user_email=current_user.username,
        success=True,
        details={"requested_user": current_user.username, "method": "GET"}
    )

    return {
        "id": current_user.username,  # In a real implementation, this would come from the database
        "email": current_user.username,
        "message": "This is your protected profile information"
    }

@router.post("/resource")
async def create_protected_resource(
    data: dict,
    current_user: TokenData = Depends(get_current_active_user)
):
    """
    Example of creating a protected resource that requires authentication.
    """
    # In a real implementation, you would validate the data and create the resource
    # Log resource creation
    log_auth_event(
        event_type="resource_creation",
        user_email=current_user.username,
        success=True,
        details={"resource_data": data, "method": "POST"}
    )

    return {
        "message": "Resource created successfully",
        "data": data,
        "created_by": current_user.username
    }

# Example of an endpoint that demonstrates user isolation
@router.get("/user/{requested_user_id}")
async def get_specific_user(
    requested_user_id: str,
    current_user: TokenData = Depends(get_current_active_user)
):
    """
    Example of user isolation enforcement.
    In a real implementation, this would check if the current user has permission
    to access the requested user's data.
    """
    # For demonstration, we'll only allow users to access their own data
    # In a real implementation, you would have a more sophisticated permission system

    # Log the access attempt
    log_auth_event(
        event_type="user_data_access",
        user_email=current_user.username,
        success=False if requested_user_id != "self" else True,
        details={
            "requested_user_id": requested_user_id,
            "authenticated_user": current_user.username,
            "method": "GET"
        }
    )

    # For demo purposes, only allow access to "self"
    if requested_user_id != "self":
        log_security_event(
            event_type="unauthorized_user_access_attempt",
            user_email=current_user.username,
            severity="high",
            details={
                "requested_user_id": requested_user_id,
                "authenticated_user": current_user.username
            }
        )

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access to other users' data is not allowed"
        )

    # Return the authenticated user's data
    return {
        "id": current_user.username,
        "email": current_user.username,
        "message": "This is your own user data"
    }