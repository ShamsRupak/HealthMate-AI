"""
Workout Classifier Model
Classifies and recommends workout types based on user profile and goals
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import joblib
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class WorkoutClassifier:
    """ML model for workout classification and recommendation"""
    
    def __init__(self):
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_names = [
            'age', 'bmi', 'fitness_level_encoded', 'activity_level_encoded',
            'weekly_workout_days', 'workout_duration_minutes',
            'is_weight_loss', 'is_muscle_gain', 'is_endurance', 'is_general_fitness'
        ]
        self.workout_types = [
            'strength_training',
            'cardio',
            'hiit',
            'yoga',
            'pilates',
            'crossfit',
            'swimming',
            'cycling',
            'running',
            'mixed_training'
        ]
        
    def prepare_features(self, user_data: Dict) -> np.ndarray:
        """Prepare features from user data"""
        from datetime import datetime
        
        # Calculate age
        birth_date = datetime.fromisoformat(user_data['date_of_birth'].replace('Z', '+00:00'))
        age = (datetime.now() - birth_date).days / 365.25
        
        # Encode categorical variables
        fitness_level_map = {'beginner': 0, 'intermediate': 1, 'advanced': 2}
        activity_level_map = {
            'sedentary': 0,
            'lightly_active': 1,
            'moderately_active': 2,
            'very_active': 3
        }
        
        # Create goal flags
        primary_goal = user_data['fitness_goals']['primary_goal']
        
        features = [
            age,
            user_data['health_metrics'].get('bmi', 25),  # Default BMI if not provided
            fitness_level_map.get(user_data.get('fitness_level', 'beginner'), 0),
            activity_level_map.get(user_data['activity_level'], 1),
            user_data['fitness_goals']['weekly_workout_days'],
            user_data['fitness_goals']['workout_duration_minutes'],
            1 if primary_goal == 'weight_loss' else 0,
            1 if primary_goal == 'muscle_gain' else 0,
            1 if primary_goal == 'endurance' else 0,
            1 if primary_goal == 'general_fitness' else 0
        ]
        
        return np.array(features).reshape(1, -1)
    
    def train(self, training_data_path: Optional[str] = None):
        """Train the model with sample data or provided dataset"""
        # Generate synthetic training data if no path provided
        if not training_data_path:
            X, y = self._generate_synthetic_data()
        else:
            # Load actual training data
            data = pd.read_csv(training_data_path)
            X = data[self.feature_names].values
            y = data['workout_type'].values
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        train_score = self.model.score(X_train_scaled, y_train)
        test_score = self.model.score(X_test_scaled, y_test)
        
        logger.info(f"Model trained - Train accuracy: {train_score:.2f}, Test accuracy: {test_score:.2f}")
        
        return train_score, test_score
    
    def predict(self, user_data: Dict) -> Dict:
        """Predict workout type and provide recommendations"""
        features = self.prepare_features(user_data)
        features_scaled = self.scaler.transform(features)
        
        # Get prediction and probabilities
        prediction = self.model.predict(features_scaled)[0]
        probabilities = self.model.predict_proba(features_scaled)[0]
        
        # Get top 3 recommendations
        top_indices = np.argsort(probabilities)[-3:][::-1]
        recommendations = []
        
        for idx in top_indices:
            workout_type = self.workout_types[idx]
            confidence = probabilities[idx]
            recommendations.append({
                'type': workout_type,
                'confidence': float(confidence),
                'description': self._get_workout_description(workout_type),
                'sample_exercises': self._get_sample_exercises(workout_type)
            })
        
        return {
            'primary_recommendation': prediction,
            'recommendations': recommendations,
            'personalized_plan': self._create_workout_plan(user_data, prediction)
        }
    
    def _generate_synthetic_data(self, n_samples: int = 1000) -> Tuple[np.ndarray, np.ndarray]:
        """Generate synthetic training data"""
        np.random.seed(42)
        
        # Generate features
        ages = np.random.normal(35, 12, n_samples)
        bmis = np.random.normal(25, 5, n_samples)
        fitness_levels = np.random.choice([0, 1, 2], n_samples, p=[0.5, 0.35, 0.15])
        activity_levels = np.random.choice([0, 1, 2, 3], n_samples, p=[0.2, 0.4, 0.3, 0.1])
        weekly_days = np.random.choice([2, 3, 4, 5, 6], n_samples)
        durations = np.random.choice([30, 45, 60, 90], n_samples)
        
        # Generate goal flags
        goals = np.random.choice(['weight_loss', 'muscle_gain', 'endurance', 'general_fitness'], n_samples)
        is_weight_loss = (goals == 'weight_loss').astype(int)
        is_muscle_gain = (goals == 'muscle_gain').astype(int)
        is_endurance = (goals == 'endurance').astype(int)
        is_general_fitness = (goals == 'general_fitness').astype(int)
        
        # Create feature matrix
        X = np.column_stack([
            ages, bmis, fitness_levels, activity_levels,
            weekly_days, durations,
            is_weight_loss, is_muscle_gain, is_endurance, is_general_fitness
        ])
        
        # Generate labels based on rules
        y = []
        for i in range(n_samples):
            if is_weight_loss[i] and bmis[i] > 25:
                y.append(np.random.choice(['cardio', 'hiit', 'running']))
            elif is_muscle_gain[i]:
                y.append(np.random.choice(['strength_training', 'crossfit']))
            elif is_endurance[i]:
                y.append(np.random.choice(['running', 'cycling', 'swimming']))
            elif fitness_levels[i] == 0:  # Beginner
                y.append(np.random.choice(['yoga', 'pilates', 'mixed_training']))
            else:
                y.append(np.random.choice(self.workout_types))
        
        return X, np.array(y)
    
    def _get_workout_description(self, workout_type: str) -> str:
        """Get description for workout type"""
        descriptions = {
            'strength_training': 'Build muscle and increase strength with resistance exercises',
            'cardio': 'Improve cardiovascular health and burn calories',
            'hiit': 'High-intensity intervals for maximum calorie burn and fitness',
            'yoga': 'Improve flexibility, balance, and mental wellness',
            'pilates': 'Strengthen core and improve posture',
            'crossfit': 'Functional fitness combining various exercise styles',
            'swimming': 'Full-body workout with low impact on joints',
            'cycling': 'Build leg strength and cardiovascular endurance',
            'running': 'Classic cardio for endurance and weight loss',
            'mixed_training': 'Balanced combination of different exercise types'
        }
        return descriptions.get(workout_type, 'Varied workout routine')
    
    def _get_sample_exercises(self, workout_type: str) -> List[str]:
        """Get sample exercises for workout type"""
        exercises = {
            'strength_training': ['Squats', 'Deadlifts', 'Bench Press', 'Pull-ups', 'Rows'],
            'cardio': ['Treadmill', 'Elliptical', 'Stair Climber', 'Jump Rope', 'Burpees'],
            'hiit': ['Sprint Intervals', 'Box Jumps', 'Mountain Climbers', 'Battle Ropes', 'Kettlebell Swings'],
            'yoga': ['Sun Salutation', 'Warrior Poses', 'Tree Pose', 'Downward Dog', 'Child\'s Pose'],
            'pilates': ['The Hundred', 'Plank', 'Bridge', 'Leg Circles', 'Roll-ups'],
            'crossfit': ['Wall Balls', 'Thrusters', 'Double Unders', 'Muscle-ups', 'Snatches'],
            'swimming': ['Freestyle', 'Backstroke', 'Breaststroke', 'Butterfly', 'Water Treading'],
            'cycling': ['Steady State', 'Hill Climbs', 'Intervals', 'Recovery Rides', 'Sprint Sets'],
            'running': ['Easy Runs', 'Tempo Runs', 'Interval Training', 'Long Runs', 'Fartlek'],
            'mixed_training': ['Circuit Training', 'Bodyweight Exercises', 'Light Cardio', 'Stretching', 'Core Work']
        }
        return exercises.get(workout_type, ['General exercises'])
    
    def _create_workout_plan(self, user_data: Dict, workout_type: str) -> Dict:
        """Create a personalized workout plan"""
        weekly_days = user_data['fitness_goals']['weekly_workout_days']
        duration = user_data['fitness_goals']['workout_duration_minutes']
        fitness_level = user_data.get('fitness_level', 'beginner')
        
        # Create weekly schedule
        schedule = []
        for day in range(weekly_days):
            schedule.append({
                'day': day + 1,
                'workout_type': workout_type,
                'duration_minutes': duration,
                'intensity': self._get_intensity(fitness_level),
                'exercises': self._get_sample_exercises(workout_type)[:3]
            })
        
        return {
            'weekly_schedule': schedule,
            'rest_days': 7 - weekly_days,
            'progression_plan': self._get_progression_plan(fitness_level)
        }
    
    def _get_intensity(self, fitness_level: str) -> str:
        """Get recommended intensity based on fitness level"""
        intensity_map = {
            'beginner': 'low-moderate',
            'intermediate': 'moderate-high',
            'advanced': 'high'
        }
        return intensity_map.get(fitness_level, 'moderate')
    
    def _get_progression_plan(self, fitness_level: str) -> str:
        """Get progression recommendations"""
        progression_map = {
            'beginner': 'Increase duration by 5 minutes every 2 weeks',
            'intermediate': 'Add one extra workout day after 4 weeks',
            'advanced': 'Increase intensity or add specialized training'
        }
        return progression_map.get(fitness_level, 'Progress gradually')
    
    def save_model(self, path: str):
        """Save the trained model"""
        joblib.dump({
            'model': self.model,
            'scaler': self.scaler,
            'feature_names': self.feature_names,
            'workout_types': self.workout_types
        }, path)
        logger.info(f"Model saved to {path}")
    
    def load_model(self, path: str):
        """Load a trained model"""
        data = joblib.load(path)
        self.model = data['model']
        self.scaler = data['scaler']
        self.feature_names = data['feature_names']
        self.workout_types = data['workout_types']
        logger.info(f"Model loaded from {path}")
