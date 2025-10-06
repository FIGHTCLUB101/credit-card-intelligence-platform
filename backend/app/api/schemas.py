"""
Pydantic Schemas for API
"""
from pydantic import BaseModel, Field, validator
from typing import List, Dict, Any, Optional
from datetime import datetime
from enum import Enum

class EmploymentType(str, Enum):
    salaried = "salaried"
    business = "business"
    self_employed = "self_employed"
    student = "student"
    retired = "retired"

class PreferredCategory(str, Enum):
    travel = "travel"
    cashback = "cashback"
    lifestyle = "lifestyle"
    shopping = "shopping"
    dining = "dining"
    fuel = "fuel"
    general = "general"

class UserProfile(BaseModel):
    """User profile schema"""
    age: int = Field(..., ge=18, le=100, description="User age")
    income_lakhs: float = Field(..., ge=0, le=1000, description="Annual income in lakhs")
    monthly_spend: float = Field(..., ge=0, description="Monthly spending in INR")
    credit_score: int = Field(750, ge=300, le=900, description="Credit score")
    existing_cards: int = Field(1, ge=0, le=20, description="Number of existing cards")
    employment_type: EmploymentType = Field(EmploymentType.salaried, description="Employment type")
    preferred_category: PreferredCategory = Field(PreferredCategory.general, description="Preferred rewards category")
    
    class Config:
        schema_extra = {
            "example": {
                "age": 30,
                "income_lakhs": 15,
                "monthly_spend": 35000,
                "credit_score": 750,
                "existing_cards": 2,
                "employment_type": "salaried",
                "preferred_category": "travel"
            }
        }

class CardRecommendation(BaseModel):
    """Card recommendation schema"""
    card_name: str
    card_type: str
    issuer: str
    annual_fee: float
    reward_rate: float
    confidence_score: float
    suitability_score: int
    estimated_rewards: float
    recommendation_reasons: List[str]
    key_benefits: List[str]

class AntiRecommendation(BaseModel):
    """Anti-recommendation schema"""
    card_name: str
    risk_score: float
    avoidance_reasons: List[str]

class RecommendationRequest(BaseModel):
    """Recommendation request schema"""
    user_profile: UserProfile
    num_recommendations: int = Field(3, ge=1, le=10, description="Number of recommendations")
    
class RecommendationResponse(BaseModel):
    """Recommendation response schema"""
    recommendations: List[CardRecommendation]
    anti_recommendations: List[AntiRecommendation] = []
    user_segment: str
    confidence_intervals: Dict[str, float]
    analysis_timestamp: str

class SegmentInfo(BaseModel):
    """Segment information schema"""
    name: str
    size: int
    percentage: float
    avg_income: float
    avg_cards: float
    characteristics: List[str]

class SegmentResponse(BaseModel):
    """Segment response schema"""
    segments: List[SegmentInfo]
    total_customers: int

class SpendingPredictionRequest(BaseModel):
    """Spending prediction request schema"""
    age: int
    income_lakhs: float
    monthly_spend: float
    credit_score: int = 750
    employment_type: EmploymentType = EmploymentType.salaried

class SpendingPredictionResponse(BaseModel):
    """Spending prediction response schema"""
    predicted_category: str
    confidence: float
    monthly_estimate: float
    growth_trend: float
    analysis_factors: List[str]