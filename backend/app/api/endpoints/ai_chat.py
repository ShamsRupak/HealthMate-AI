"""
AI chat endpoints
"""

from fastapi import APIRouter, Depends
from typing import Any
from app.api.endpoints.auth import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/chat")
async def chat_with_ai(
    message: dict,
    current_user: User = Depends(get_current_user)
) -> Any:
    """Chat with AI health assistant"""
    return {
        "response": "AI response placeholder",
        "user_id": str(current_user.id)
    }
