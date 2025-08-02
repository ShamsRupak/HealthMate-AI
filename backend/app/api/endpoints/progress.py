"""
Progress tracking endpoints
"""

from fastapi import APIRouter, Depends
from typing import Any
from app.api.endpoints.auth import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("/")
async def get_progress(
    current_user: User = Depends(get_current_user)
) -> Any:
    """Get user progress data"""
    return {
        "message": "Progress data",
        "user_id": str(current_user.id)
    }
