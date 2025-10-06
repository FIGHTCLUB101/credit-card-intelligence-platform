"""
Data Service for handling CSV and database operations
"""
import pandas as pd
from pathlib import Path
from typing import Dict, List, Optional, Any
import logging
from ..config import settings

logger = logging.getLogger(__name__)

class DataService:
    """Service for data operations"""
    
    def __init__(self):
        self.data_dir = settings.DATA_DIR
        self.cache = {}
    
    def load_csv(self, filename: str) -> Optional[pd.DataFrame]:
        """Load CSV file from data directory"""
        try:
            file_path = self.data_dir / filename
            if file_path.exists():
                df = pd.read_csv(file_path)
                logger.info(f"Loaded {len(df)} rows from {filename}")
                return df
            else:
                logger.warning(f"File not found: {filename}")
                return None
        except Exception as e:
            logger.error(f"Error loading CSV: {str(e)}")
            return None
    
    def get_market_insights(self) -> Dict[str, Any]:
        """Get market insights data"""
        insights = {
            'total_cards': 150,
            'market_segments': [
                {'name': 'Premium Cards', 'size': 45000, 'growth': 18},
                {'name': 'Mass Market', 'size': 125000, 'growth': 22},
                {'name': 'Student Cards', 'size': 8000, 'growth': 40},
                {'name': 'Cashback Cards', 'size': 55000, 'growth': 28}
            ],
            'trends': {
                'digital_adoption': 75,
                'contactless_usage': 82,
                'upi_integration': 45
            }
        }
        return insights
    
    def get_segment_analysis(self) -> List[Dict]:
        """Get customer segment analysis"""
        segments = [
            {
                'name': 'Ultra HNI',
                'size': 450,
                'percentage': 12.5,
                'avg_income': 45,
                'avg_cards': 4.2,
                'characteristics': [
                    'Multiple premium cards',
                    'International travel',
                    'High reward optimization'
                ]
            },
            {
                'name': 'High Income',
                'size': 850,
                'percentage': 23.6,
                'avg_income': 22,
                'avg_cards': 2.8,
                'characteristics': [
                    'Mix of premium and regular cards',
                    'Category-specific cards',
                    'Moderate travel'
                ]
            },
            {
                'name': 'Middle Income',
                'size': 1500,
                'percentage': 41.7,
                'avg_income': 10,
                'avg_cards': 1.5,
                'characteristics': [
                    'Cashback focused',
                    'Fee-conscious',
                    'Utility payments'
                ]
            },
            {
                'name': 'Entry Level',
                'size': 600,
                'percentage': 16.7,
                'avg_income': 5,
                'avg_cards': 1.0,
                'characteristics': [
                    'First credit card',
                    'Building credit history',
                    'Basic rewards'
                ]
            },
            {
                'name': 'Students',
                'size': 200,
                'percentage': 5.5,
                'avg_income': 0,
                'avg_cards': 0.5,
                'characteristics': [
                    'Secured cards',
                    'Low limits',
                    'Education expenses'
                ]
            }
        ]
        return segments