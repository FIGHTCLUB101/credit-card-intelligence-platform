"""
Credit Card Model
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, Text, DateTime
from sqlalchemy.sql import func
from ..database import Base

class CreditCard(Base):
    """Credit Card database model"""
    __tablename__ = "credit_cards"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    card_type = Column(String(50), nullable=False)  # Premium, Cashback, Travel, etc.
    issuer = Column(String(50), nullable=False)  # Bank or financial institution
    network = Column(String(20), nullable=False)  # Visa, Mastercard, RuPay
    
    # Fees and rewards
    annual_fee = Column(Float, default=0)
    joining_fee = Column(Float, default=0)
    reward_rate = Column(Float, default=1.0)  # Base reward rate percentage
    cashback_rate = Column(Float, default=0)
    
    # Eligibility criteria
    min_income = Column(Float, default=0)
    min_credit_score = Column(Integer, default=650)
    min_age = Column(Integer, default=18)
    max_age = Column(Integer, default=70)
    
    # Benefits
    key_benefits = Column(Text)
    lounge_access = Column(Boolean, default=False)
    travel_insurance = Column(Boolean, default=False)
    fuel_surcharge_waiver = Column(Boolean, default=False)
    
    # Categories
    is_premium = Column(Boolean, default=False)
    is_travel = Column(Boolean, default=False)
    is_cashback = Column(Boolean, default=False)
    is_student = Column(Boolean, default=False)
    is_business = Column(Boolean, default=False)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<CreditCard(name='{self.name}', type='{self.card_type}')>"
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "card_type": self.card_type,
            "issuer": self.issuer,
            "annual_fee": self.annual_fee,
            "reward_rate": self.reward_rate,
            "min_income": self.min_income,
            "key_benefits": self.key_benefits,
            "is_premium": self.is_premium
        }