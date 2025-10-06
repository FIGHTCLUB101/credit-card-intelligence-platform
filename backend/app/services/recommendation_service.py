"""
Recommendation Service
"""
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import json
import logging

from .ml_service import MLService
from ..database import get_db
from ..models.card_model import CreditCard
from ..models.recommendation_model import Recommendation

logger = logging.getLogger(__name__)

class RecommendationService:
    """Service for generating card recommendations"""
    
    def __init__(self):
        self.ml_service = MLService()
        self.cards_database = self._load_cards_database()
    
    def get_recommendations(
        self,
        user_profile: Dict[str, Any],
        num_recommendations: int = 3
    ) -> Dict[str, Any]:
        """Generate personalized card recommendations"""
        
        try:
            # Get user segment
            user_segment = self._determine_user_segment(user_profile)
            
            # Get suitable cards
            suitable_cards = self._filter_suitable_cards(user_profile)
            
            # Score and rank cards
            scored_cards = []
            for card in suitable_cards:
                score, reasons = self._score_card_for_user(card, user_profile)
                scored_cards.append({
                    'card': card,
                    'score': score,
                    'reasons': reasons
                })
            
            # Sort by score
            scored_cards.sort(key=lambda x: x['score'], reverse=True)
            
            # Prepare recommendations
            recommendations = []
            for item in scored_cards[:num_recommendations]:
                card = item['card']
                recommendations.append({
                    'card_name': card['name'],
                    'card_type': card['type'],
                    'issuer': card['issuer'],
                    'annual_fee': card['annual_fee'],
                    'reward_rate': card['reward_rate'],
                    'confidence_score': item['score'],
                    'suitability_score': int(item['score'] * 100),
                    'estimated_rewards': self._calculate_estimated_rewards(
                        card, user_profile
                    ),
                    'recommendation_reasons': item['reasons'],
                    'key_benefits': card.get('benefits', [])
                })
            
            # Get anti-recommendations (cards to avoid)
            anti_recommendations = self._get_anti_recommendations(
                user_profile, suitable_cards
            )
            
            return {
                'recommendations': recommendations,
                'anti_recommendations': anti_recommendations,
                'user_segment': user_segment,
                'confidence_intervals': {
                    'lower_bound': 0.75,
                    'upper_bound': 0.95
                },
                'analysis_timestamp': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Recommendation generation failed: {str(e)}")
            return {
                'recommendations': [],
                'error': str(e)
            }
    
    def _load_cards_database(self) -> List[Dict]:
        """Load available credit cards"""
        # In production, this would query the database
        # For now, return sample cards
        return [
            {
                'id': 1,
                'name': 'Premium Travel Elite',
                'type': 'Travel',
                'issuer': 'HDFC Bank',
                'annual_fee': 5000,
                'reward_rate': 3.5,
                'min_income': 15,
                'min_credit_score': 750,
                'benefits': [
                    'Unlimited airport lounge access',
                    'Travel insurance up to 50 lakhs',
                    '3.5% rewards on all spends',
                    'Complimentary golf rounds'
                ],
                'is_premium': True,
                'is_travel': True
            },
            {
                'id': 2,
                'name': 'Universal Cashback Plus',
                'type': 'Cashback',
                'issuer': 'ICICI Bank',
                'annual_fee': 1000,
                'reward_rate': 2.0,
                'min_income': 5,
                'min_credit_score': 700,
                'benefits': [
                    '2% cashback on all purchases',
                    'No minimum spend requirement',
                    '5% cashback on online shopping',
                    'Fuel surcharge waiver'
                ],
                'is_cashback': True
            },
            {
                'id': 3,
                'name': 'Lifestyle Rewards Pro',
                'type': 'Lifestyle',
                'issuer': 'Axis Bank',
                'annual_fee': 2500,
                'reward_rate': 2.5,
                'min_income': 8,
                'min_credit_score': 720,
                'benefits': [
                    '5X rewards on dining and entertainment',
                    'Movie ticket discounts',
                    'Partner merchant offers',
                    'Quarterly bonus categories'
                ],
                'is_lifestyle': True
            },
            {
                'id': 4,
                'name': 'Student First Card',
                'type': 'Student',
                'issuer': 'SBI',
                'annual_fee': 0,
                'reward_rate': 1.0,
                'min_income': 0,
                'min_credit_score': 0,
                'benefits': [
                    'No annual fee',
                    'Build credit history',
                    'Online course discounts',
                    'BookMyShow offers'
                ],
                'is_student': True
            },
            {
                'id': 5,
                'name': 'Business Excellence',
                'type': 'Business',
                'issuer': 'American Express',
                'annual_fee': 10000,
                'reward_rate': 4.0,
                'min_income': 25,
                'min_credit_score': 780,
                'benefits': [
                    '4% rewards on business expenses',
                    'Higher credit limits',
                    'Expense management tools',
                    'Corporate benefits program'
                ],
                'is_business': True,
                'is_premium': True
            }
        ]
    
    def _determine_user_segment(self, user_profile: Dict) -> str:
        """Determine user segment based on profile"""
        income = user_profile.get('income_lakhs', 10)
        age = user_profile.get('age', 30)
        employment = user_profile.get('employment_type', 'salaried')
        
        if employment == 'student':
            return 'Student'
        elif income > 30:
            return 'Ultra HNI'
        elif income > 15:
            return 'High Income Professional'
        elif income > 8:
            return 'Middle Income'
        elif age < 25:
            return 'Young Professional'
        else:
            return 'Entry Level'
    
    def _filter_suitable_cards(self, user_profile: Dict) -> List[Dict]:
        """Filter cards based on eligibility"""
        suitable = []
        income = user_profile.get('income_lakhs', 10)
        credit_score = user_profile.get('credit_score', 750)
        
        for card in self.cards_database:
            # Check eligibility
            if income >= card.get('min_income', 0) and \
               credit_score >= card.get('min_credit_score', 0):
                suitable.append(card)
        
        return suitable
    
    def _score_card_for_user(
        self,
        card: Dict,
        user_profile: Dict
    ) -> Tuple[float, List[str]]:
        """Score a card for a specific user"""
        score = 0.5  # Base score
        reasons = []
        
        # Income matching
        income = user_profile.get('income_lakhs', 10)
        if income > 20 and card.get('is_premium'):
            score += 0.2
            reasons.append("Premium card matches your income level")
        
        # Category preference matching
        preferred = user_profile.get('preferred_category', 'general')
        if preferred == 'travel' and card.get('is_travel'):
            score += 0.15
            reasons.append("Travel benefits align with your preference")
        elif preferred == 'cashback' and card.get('is_cashback'):
            score += 0.15
            reasons.append("Cashback rewards match your preference")
        
        # Spending pattern matching
        monthly_spend = user_profile.get('monthly_spend', 25000)
        if monthly_spend > 50000 and card['reward_rate'] > 3:
            score += 0.1
            reasons.append("High reward rate maximizes your spending")
        
        # Employment type matching
        employment = user_profile.get('employment_type', 'salaried')
        if employment == 'business' and card.get('is_business'):
            score += 0.15
            reasons.append("Business features suit your needs")
        elif employment == 'student' and card.get('is_student'):
            score += 0.2
            reasons.append("Student-friendly features and fees")
        
        # Age-based scoring
        age = user_profile.get('age', 30)
        if age < 30 and card.get('is_lifestyle'):
            score += 0.05
            reasons.append("Lifestyle benefits for young professionals")
        
        # Ensure score is between 0 and 1
        score = min(max(score, 0), 1)
        
        return score, reasons
    
    def _calculate_estimated_rewards(
        self,
        card: Dict,
        user_profile: Dict
    ) -> float:
        """Calculate estimated annual rewards"""
        monthly_spend = user_profile.get('monthly_spend', 25000)
        annual_spend = monthly_spend * 12
        reward_rate = card.get('reward_rate', 1.0)
        
        # Basic calculation
        rewards = annual_spend * (reward_rate / 100)
        
        # Subtract annual fee
        rewards -= card.get('annual_fee', 0)
        
        return max(rewards, 0)
    
    def _get_anti_recommendations(
        self,
        user_profile: Dict,
        suitable_cards: List[Dict]
    ) -> List[Dict]:
        """Get cards that user should avoid"""
        anti_recommendations = []
        income = user_profile.get('income_lakhs', 10)
        
        # Check for overly expensive cards
        for card in self.cards_database:
            if card not in suitable_cards:
                continue
                
            annual_fee = card.get('annual_fee', 0)
            if annual_fee > income * 1000:  # If fee > 10% of monthly income
                anti_recommendations.append({
                    'card_name': card['name'],
                    'risk_score': 0.8,
                    'avoidance_reasons': [
                        f"Annual fee (₹{annual_fee}) exceeds 10% of monthly income",
                        "Better value alternatives available",
                        "May not recover fee through rewards"
                    ]
                })
        
        return anti_recommendations[:2]  # Return max 2 anti-recommendations