"""
User profile management endpoints
"""

from fastapi import APIRouter, Depends, HTTPException
from typing import Any
from app.api.endpoints.auth import get_current_user
from app.models.user import User
from app.db.mongodb import get_database

router = APIRouter()


@router.get("/profile")
async def get_profile(current_user: User = Depends(get_current_user)) -> Any:
    """Get current user profile"""
    return current_user


@router.put("/profile")
async def update_profile(
    profile_update: dict,
    current_user: User = Depends(get_current_user)
) -> Any:
    """Update user profile"""
    db = await get_database()
    
    # Update user profile
    await db.users.update_one(
        {"_id": current_user.id},
        {"$set": profile_update}
    )
    
    # Get updated user
    updated_user = await db.users.find_one({"_id": current_user.id})
    return User(**updated_user)
