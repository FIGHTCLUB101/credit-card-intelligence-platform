"""
Recommendation Model
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Recommendation(Base):
    """Recommendation history database model"""
    __tablename__ = "recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # User reference
    user_email = Column(String(100), index=True, nullable=False)
    
    # Recommendation details
    card_id = Column(Integer, ForeignKey("credit_cards.id"))
    card_name = Column(String(100), nullable=False)
    
    # Scores and metrics
    confidence_score = Column(Float, nullable=False)
    suitability_score = Column(Float, nullable=False)
    
    # Reasons and explanations
    recommendation_reasons = Column(Text)  # JSON string
    key_factors = Column(Text)  # JSON string
    
    # User action
    was_applied = Column(Boolean, default=False)
    was_approved = Column(Boolean, default=None)
    feedback_rating = Column(Integer)  # 1-5 rating
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<Recommendation(user='{self.user_email}', card='{self.card_name}', score={self.confidence_score})>"