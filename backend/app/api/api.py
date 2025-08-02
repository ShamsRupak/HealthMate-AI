"""
Main API Router
"""

from fastapi import APIRouter
from app.api.endpoints import auth, users, workouts, meals, ai_chat, progress

api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(workouts.router, prefix="/workouts", tags=["Workouts"])
api_router.include_router(meals.router, prefix="/meals", tags=["Meals"])
api_router.include_router(ai_chat.router, prefix="/ai", tags=["AI Chat"])
api_router.include_router(progress.router, prefix="/progress", tags=["Progress Tracking"])
