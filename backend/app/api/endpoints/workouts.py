"""
Workout recommendation and management endpoints
"""

from fastapi import APIRouter, Depends
from typing import Any
from app.api.endpoints.auth import get_current_user
from app.models.user import User
from app.db.mongodb import get_database
from models.workout_classifier import WorkoutClassifier

router = APIRouter()
workout_classifier = WorkoutClassifier()


@router.get("/recommendations")
async def get_workout_recommendations(
    current_user: User = Depends(get_current_user)
) -> Any:
    """Get personalized workout recommendations"""
    # Prepare user data for ML model
    user_data = current_user.dict()
    
    # Get recommendations from ML model
    recommendations = workout_classifier.predict(user_data)
    
    return recommendations


@router.get("/plan")
async def get_workout_plan(
    current_user: User = Depends(get_current_user)
) -> Any:
    """Get current workout plan"""
    db = await get_database()
    
    # Get user's active workout plan
    workout_plan = await db.workout_plans.find_one({
        "user_id": current_user.id,
        "is_active": True
    })
    
    return workout_plan or {"message": "No active workout plan found"}
