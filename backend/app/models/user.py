"""
User model for MongoDB
"""

from datetime import datetime
from typing import Optional, List, Dict
from pydantic import BaseModel, EmailStr, Field
from bson import ObjectId


class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")


class HealthMetrics(BaseModel):
    """User health metrics"""
    height: float  # in cm
    weight: float  # in kg
    bmi: Optional[float] = None
    body_fat_percentage: Optional[float] = None
    muscle_mass: Optional[float] = None
    resting_heart_rate: Optional[int] = None
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None


class FitnessGoals(BaseModel):
    """User fitness goals"""
    primary_goal: str  # weight_loss, muscle_gain, endurance, general_fitness
    target_weight: Optional[float] = None
    target_body_fat: Optional[float] = None
    weekly_workout_days: int = 3
    preferred_workout_time: Optional[str] = None  # morning, afternoon, evening
    workout_duration_minutes: int = 45


class DietaryInfo(BaseModel):
    """User dietary information"""
    dietary_restrictions: List[str] = []  # vegetarian, vegan, gluten_free, etc.
    allergies: List[str] = []
    daily_calorie_target: Optional[int] = None
    meals_per_day: int = 3
    water_intake_goal_ml: int = 2000


class User(BaseModel):
    """User model"""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    email: EmailStr
    username: str
    full_name: str
    hashed_password: str
    
    # Profile information
    date_of_birth: datetime
    gender: str  # male, female, other
    activity_level: str  # sedentary, lightly_active, moderately_active, very_active
    
    # Health and fitness data
    health_metrics: HealthMetrics
    fitness_goals: FitnessGoals
    dietary_info: DietaryInfo
    
    # Tracking
    fitness_level: Optional[str] = "beginner"  # beginner, intermediate, advanced
    user_cluster: Optional[int] = None  # ML clustering result
    
    # Metadata
    is_active: bool = True
    is_superuser: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None
    
    # Preferences
    notification_preferences: Dict[str, bool] = {
        "workout_reminders": True,
        "meal_reminders": True,
        "progress_updates": True,
        "tips_and_insights": True,
    }
    
    # Integration
    connected_devices: List[str] = []  # fitbit, apple_health, etc.
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}
        schema_extra = {
            "example": {
                "email": "user@example.com",
                "username": "johndoe",
                "full_name": "John Doe",
                "date_of_birth": "1990-01-01T00:00:00",
                "gender": "male",
                "activity_level": "moderately_active",
                "health_metrics": {
                    "height": 180,
                    "weight": 80,
                    "bmi": 24.7,
                },
                "fitness_goals": {
                    "primary_goal": "muscle_gain",
                    "weekly_workout_days": 4,
                    "workout_duration_minutes": 60,
                },
                "dietary_info": {
                    "dietary_restrictions": ["vegetarian"],
                    "allergies": ["nuts"],
                    "daily_calorie_target": 2500,
                },
            }
        }
