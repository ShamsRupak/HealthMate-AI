"""
Meal recommendation endpoints
"""

from fastapi import APIRouter, Depends
from typing import Any
from app.api.endpoints.auth import get_current_user
from app.models.user import User

router = APIRouter()


@router.get("/recommendations")
async def get_meal_recommendations(
    current_user: User = Depends(get_current_user)
) -> Any:
    """Get personalized meal recommendations"""
    return {
        "message": "Meal recommendations",
        "user_id": str(current_user.id)
    }
