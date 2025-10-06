"""
User Model
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Enum
from sqlalchemy.sql import func
from ..database import Base
import enum

class EmploymentType(enum.Enum):
    SALARIED = "salaried"
    BUSINESS = "business"
    SELF_EMPLOYED = "self_employed"
    STUDENT = "student"
    RETIRED = "retired"

class SpendingCategory(enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    VERY_HIGH = "very_high"

class User(Base):
    """User profile database model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(100), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    
    # Demographics
    age = Column(Integer, nullable=False)
    income_lakhs = Column(Float, nullable=False)
    credit_score = Column(Integer, default=750)
    
    # Employment
    employment_type = Column(Enum(EmploymentType), default=EmploymentType.SALARIED)
    company = Column(String(100))
    
    # Spending patterns
    monthly_spend = Column(Float, default=0)
    spending_category = Column(Enum(SpendingCategory), default=SpendingCategory.MEDIUM)
    preferred_category = Column(String(50), default="general")  # travel, dining, shopping, etc.
    
    # Location
    city = Column(String(50))
    state = Column(String(50))
    
    # Cards owned
    existing_cards = Column(Integer, default=0)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_login = Column(DateTime(timezone=True))
    
    def __repr__(self):
        return f"<User(email='{self.email}', name='{self.name}')>"
    
    def get_segment(self):
        """Determine user segment based on income"""
        if self.income_lakhs > 30:
            return "Ultra HNI"
        elif self.income_lakhs > 15:
            return "High Income"
        elif self.income_lakhs > 8:
            return "Middle Income"
        elif self.income_lakhs > 3:
            return "Entry Level"
        else:
            return "Student/Beginner"