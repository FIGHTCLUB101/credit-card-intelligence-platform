"""
Machine Learning Service
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from typing import Dict, List, Optional, Tuple
import joblib
from pathlib import Path
import logging

from ..config import settings

logger = logging.getLogger(__name__)

class MLService:
    """Machine Learning service for predictions and recommendations"""
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_columns = [
            'age', 'income_lakhs', 'credit_score', 'monthly_spend',
            'existing_cards', 'employment_type_encoded', 
            'preferred_category_encoded'
        ]
        
    def train_model(self, data_path: Optional[str] = None):
        """Train the recommendation model"""
        try:
            # Load training data
            if data_path:
                df = pd.read_csv(data_path)
            else:
                # Use sample data for demo
                df = self._create_sample_data()
            
            # Prepare features
            X = self._prepare_features(df)
            y = df['suitability_score'] if 'suitability_score' in df else np.random.rand(len(df))
            
            # Train model
            self.model = RandomForestClassifier(n_estimators=100, random_state=42)
            self.model.fit(X, y > 0.7)  # Binary classification: suitable or not
            
            self.is_trained = True
            logger.info("Model trained successfully")
            
            return True
            
        except Exception as e:
            logger.error(f"Model training failed: {str(e)}")
            return False
    
    def predict(self, user_data: Dict) -> Tuple[float, List[str]]:
        """Make predictions for a user"""
        if not self.is_trained:
            self.train_model()  # Auto-train with sample data
        
        # Prepare user data
        user_df = pd.DataFrame([user_data])
        X = self._prepare_features(user_df)
        
        # Make prediction
        probability = self.model.predict_proba(X)[0][1]
        
        # Generate reasons
        reasons = self._generate_reasons(user_data, probability)
        
        return probability, reasons
    
    def _prepare_features(self, df: pd.DataFrame) -> np.ndarray:
        """Prepare features for model"""
        # Create a copy
        features = df.copy()
        
        # Encode categorical variables
        if 'employment_type' in features.columns:
            employment_map = {
                'salaried': 1, 'business': 2, 'self_employed': 3,
                'student': 0, 'retired': 4
            }
            features['employment_type_encoded'] = features['employment_type'].map(
                employment_map
            ).fillna(1)
        else:
            features['employment_type_encoded'] = 1
        
        if 'preferred_category' in features.columns:
            category_map = {
                'travel': 1, 'cashback': 2, 'lifestyle': 3,
                'shopping': 4, 'dining': 5, 'general': 0
            }
            features['preferred_category_encoded'] = features['preferred_category'].map(
                category_map
            ).fillna(0)
        else:
            features['preferred_category_encoded'] = 0
        
        # Fill missing values
        features = features.fillna({
            'age': 30,
            'income_lakhs': 10,
            'credit_score': 750,
            'monthly_spend': 25000,
            'existing_cards': 1
        })
        
        # Select only required columns
        feature_cols = []
        for col in self.feature_columns:
            if col in features.columns:
                feature_cols.append(col)
            else:
                features[col] = 0
                feature_cols.append(col)
        
        return features[feature_cols].values
    
    def _generate_reasons(self, user_data: Dict, probability: float) -> List[str]:
        """Generate recommendation reasons"""
        reasons = []
        
        # Income-based reasons
        income = user_data.get('income_lakhs', 10)
        if income > 20:
            reasons.append("High income qualifies for premium cards")
        elif income > 10:
            reasons.append("Income level suitable for mid-tier cards")
        
        # Credit score reasons
        credit_score = user_data.get('credit_score', 750)
        if credit_score > 800:
            reasons.append("Excellent credit score ensures best offers")
        elif credit_score > 700:
            reasons.append("Good credit score qualifies for most cards")
        
        # Spending pattern reasons
        monthly_spend = user_data.get('monthly_spend', 25000)
        if monthly_spend > 50000:
            reasons.append("High spending can maximize rewards")
        elif monthly_spend > 25000:
            reasons.append("Regular spending pattern ideal for rewards")
        
        # Age-based reasons
        age = user_data.get('age', 30)
        if age < 30:
            reasons.append("Young demographic - perfect for lifestyle cards")
        elif age > 50:
            reasons.append("Mature profile suitable for premium benefits")
        
        return reasons if reasons else ["Profile matches general card criteria"]
    
    def _create_sample_data(self) -> pd.DataFrame:
        """Create sample training data"""
        np.random.seed(42)
        n_samples = 100
        
        data = {
            'age': np.random.randint(22, 65, n_samples),
            'income_lakhs': np.random.uniform(3, 50, n_samples),
            'credit_score': np.random.randint(650, 850, n_samples),
            'monthly_spend': np.random.uniform(10000, 100000, n_samples),
            'existing_cards': np.random.randint(0, 5, n_samples),
            'employment_type': np.random.choice(
                ['salaried', 'business', 'self_employed'], n_samples
            ),
            'preferred_category': np.random.choice(
                ['travel', 'cashback', 'lifestyle', 'shopping'], n_samples
            ),
            'suitability_score': np.random.uniform(0.5, 1.0, n_samples)
        }
        
        return pd.DataFrame(data)
    
    def save_model(self, path: str):
        """Save trained model"""
        if self.model:
            joblib.dump(self.model, path)
            logger.info(f"Model saved to {path}")
    
    def load_model(self, path: str):
        """Load trained model"""
        if Path(path).exists():
            self.model = joblib.load(path)
            self.is_trained = True
            logger.info(f"Model loaded from {path}")