"""
Service Tests
"""
import pytest
from app.services.ml_service import MLService
from app.services.recommendation_service import RecommendationService
from app.services.data_service import DataService

def test_ml_service_initialization():
    """Test ML service initialization"""
    ml_service = MLService()
    assert ml_service.model is None
    assert ml_service.is_trained is False

def test_ml_service_training():
    """Test ML model training"""
    ml_service = MLService()
    result = ml_service.train_model()
    assert result is True
    assert ml_service.is_trained is True
    assert ml_service.model is not None

def test_ml_service_prediction():
    """Test ML prediction"""
    ml_service = MLService()
    ml_service.train_model()
    
    user_data = {
        'age': 30,
        'income_lakhs': 15,
        'credit_score': 750,
        'monthly_spend': 35000,
        'existing_cards': 2,
        'employment_type': 'salaried',
        'preferred_category': 'travel'
    }
    
    probability, reasons = ml_service.predict(user_data)
    assert 0 <= probability <= 1
    assert len(reasons) > 0

def test_recommendation_service():
    """Test recommendation service"""
    rec_service = RecommendationService()
    
    user_profile = {
        'age': 30,
        'income_lakhs': 15,
        'credit_score': 750,
        'monthly_spend': 35000,
        'employment_type': 'salaried',
        'preferred_category': 'travel'
    }
    
    result = rec_service.get_recommendations(user_profile, num_recommendations=3)
    
    assert 'recommendations' in result
    assert len(result['recommendations']) <= 3
    assert 'user_segment' in result
    assert result['user_segment'] == 'High Income Professional'

def test_data_service():
    """Test data service"""
    data_service = DataService()
    
    # Test market insights
    insights = data_service.get_market_insights()
    assert 'total_cards' in insights
    assert 'market_segments' in insights
    
    # Test segment analysis
    segments = data_service.get_segment_analysis()
    assert len(segments) > 0
    assert 'name' in segments[0]
    assert 'size' in segments[0]