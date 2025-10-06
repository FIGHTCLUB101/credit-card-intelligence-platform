"""
Model Tests
"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.models.card_model import CreditCard
from app.models.user_model import User
from app.models.recommendation_model import Recommendation

# Test database
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def setup_module(module):
    """Setup test database"""
    Base.metadata.create_all(bind=engine)

def teardown_module(module):
    """Cleanup test database"""
    Base.metadata.drop_all(bind=engine)

def test_create_credit_card():
    """Test creating a credit card"""
    db = TestingSessionLocal()
    
    card = CreditCard(
        name="Test Card",
        card_type="Premium",
        issuer="Test Bank",
        network="Visa",
        annual_fee=5000,
        reward_rate=2.5,
        min_income=10,
        min_credit_score=700
    )
    
    db.add(card)
    db.commit()
    
    # Retrieve and verify
    saved_card = db.query(CreditCard).filter_by(name="Test Card").first()
    assert saved_card is not None
    assert saved_card.card_type == "Premium"
    assert saved_card.annual_fee == 5000
    
    db.close()

def test_create_user():
    """Test creating a user"""
    db = TestingSessionLocal()
    
    user = User(
        email="test@example.com",
        name="Test User",
        age=30,
        income_lakhs=15,
        credit_score=750,
        monthly_spend=35000
    )
    
    db.add(user)
    db.commit()
    
    # Retrieve and verify
    saved_user = db.query(User).filter_by(email="test@example.com").first()
    assert saved_user is not None
    assert saved_user.name == "Test User"
    assert saved_user.get_segment() == "High Income"
    
    db.close()

def test_user_segment_determination():
    """Test user segment determination"""
    user1 = User(income_lakhs=35)
    assert user1.get_segment() == "Ultra HNI"
    
    user2 = User(income_lakhs=20)
    assert user2.get_segment() == "High Income"
    
    user3 = User(income_lakhs=10)
    assert user3.get_segment() == "Middle Income"
    
    user4 = User(income_lakhs=2)
    assert user4.get_segment() == "Student/Beginner"