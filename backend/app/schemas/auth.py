"""
Authentication schemas
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, validator
from app.models.user import User, HealthMetrics, FitnessGoals, DietaryInfo


class Token(BaseModel):
    """Token response"""
    access_token: str
    token_type: str
    user: Optional[User] = None


class TokenData(BaseModel):
    """Token data"""
    username: Optional[str] = None


class UserCreate(BaseModel):
    """User registration schema"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=8)
    full_name: str
    date_of_birth: datetime
    gender: str = Field(..., regex="^(male|female|other)$")
    activity_level: str = Field(..., regex="^(sedentary|lightly_active|moderately_active|very_active)$")
    health_metrics: HealthMetrics
    fitness_goals: FitnessGoals
    dietary_info: DietaryInfo
    
    @validator('username')
    def username_alphanumeric(cls, v):
        assert v.replace('_', '').isalnum(), 'Username must be alphanumeric'
        return v
    
    @validator('date_of_birth')
    def validate_age(cls, v):
        age = (datetime.now() - v).days / 365.25
        if age < 13 or age > 120:
            raise ValueError('Age must be between 13 and 120 years')
        return v


class UserLogin(BaseModel):
    """User login schema"""
    username: str
    password: str
