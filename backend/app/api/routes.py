"""
API Routes
"""
from fastapi import APIRouter, HTTPException, Depends, status, Query
from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
import logging

from ..database import get_db
from ..services.recommendation_service import RecommendationService
from ..services.data_service import DataService
from ..services.ml_service import MLService
from . import schemas

logger = logging.getLogger(__name__)

router = APIRouter()

# Initialize services
recommendation_service = RecommendationService()
data_service = DataService()
ml_service = MLService()

@router.get("/", response_model=Dict[str, str])
async def root():
    """API root endpoint"""
    return {
        "message": "Credit Card Intelligence Platform API",
        "version": "1.0.0",
        "status": "active"
    }

@router.post("/recommend", response_model=schemas.RecommendationResponse)
async def get_recommendations(
    request: schemas.RecommendationRequest,
    db: Session = Depends(get_db)
):
    """Get credit card recommendations"""
    try:
        logger.info(f"Processing recommendation request for user")
        
        # Convert request to dict
        user_profile = request.user_profile.dict()
        
        # Get recommendations
        result = recommendation_service.get_recommendations(
            user_profile,
            num_recommendations=request.num_recommendations
        )
        
        if 'error' in result:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=result['error']
            )
        
        return schemas.RecommendationResponse(**result)
        
    except Exception as e:
        logger.error(f"Recommendation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/segments", response_model=schemas.SegmentResponse)
async def get_segments():
    """Get customer segments analysis"""
    try:
        segments = data_service.get_segment_analysis()
        total_customers = sum(s['size'] for s in segments)
        
        return schemas.SegmentResponse(
            segments=segments,
            total_customers=total_customers
        )
        
    except Exception as e:
        logger.error(f"Segments error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/market-insights", response_model=Dict[str, Any])
async def get_market_insights():
    """Get market insights"""
    try:
        insights = data_service.get_market_insights()
        return insights
        
    except Exception as e:
        logger.error(f"Market insights error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.post("/predict/spending", response_model=schemas.SpendingPredictionResponse)
async def predict_spending(
    request: schemas.SpendingPredictionRequest
):
    """Predict spending behavior"""
    try:
        user_data = request.dict()
        
        # Make prediction
        probability, reasons = ml_service.predict(user_data)
        
        # Determine category
        if user_data.get('monthly_spend', 25000) > 50000:
            category = "High Spender"
        elif user_data.get('monthly_spend', 25000) > 25000:
            category = "Medium Spender"
        else:
            category = "Low Spender"
        
        # Calculate growth trend
        growth_trend = 10 if probability > 0.7 else 5
        
        return schemas.SpendingPredictionResponse(
            predicted_category=category,
            confidence=probability,
            monthly_estimate=user_data.get('monthly_spend', 25000) * 1.1,
            growth_trend=growth_trend,
            analysis_factors=reasons
        )
        
    except Exception as e:
        logger.error(f"Spending prediction error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "services": {
            "api": "active",
            "ml_model": ml_service.is_trained,
            "database": "connected"
        }
    }