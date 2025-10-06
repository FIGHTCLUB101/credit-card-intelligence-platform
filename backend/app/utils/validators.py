"""
Input Validators
"""
from typing import Dict, Any, Optional, Tuple

def validate_age(age: int) -> Tuple[bool, Optional[str]]:
    """Validate user age"""
    if age < 18:
        return False, "Age must be at least 18"
    if age > 100:
        return False, "Invalid age value"
    return True, None

def validate_income(income: float) -> Tuple[bool, Optional[str]]:
    """Validate income"""
    if income < 0:
        return False, "Income cannot be negative"
    if income > 1000:
        return False, "Income value seems unrealistic"
    return True, None

def validate_credit_score(score: int) -> Tuple[bool, Optional[str]]:
    """Validate credit score"""
    if score < 300:
        return False, "Credit score too low"
    if score > 900:
        return False, "Credit score too high"
    return True, None

def validate_user_profile(profile: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
    """Validate complete user profile"""
    
    # Validate age
    if 'age' in profile:
        valid, msg = validate_age(profile['age'])
        if not valid:
            return False, msg
    
    # Validate income
    if 'income_lakhs' in profile:
        valid, msg = validate_income(profile['income_lakhs'])
        if not valid:
            return False, msg
    
    # Validate credit score
    if 'credit_score' in profile:
        valid, msg = validate_credit_score(profile['credit_score'])
        if not valid:
            return False, msg
    
    # Validate monthly spend
    if 'monthly_spend' in profile:
        if profile['monthly_spend'] < 0:
            return False, "Monthly spend cannot be negative"
        
        # Check if spending is realistic compared to income
        if 'income_lakhs' in profile:
            monthly_income = profile['income_lakhs'] * 100000 / 12
            if profile['monthly_spend'] > monthly_income * 2:
                return False, "Monthly spend exceeds realistic limits"
    
    return True, None

def sanitize_input(text: str, max_length: int = 100) -> str:
    """Sanitize text input"""
    if not text:
        return ""
    
    # Remove extra spaces
    text = " ".join(text.split())
    
    # Limit length
    if len(text) > max_length:
        text = text[:max_length]
    
    # Remove special characters if needed
    # text = re.sub(r'[^a-zA-Z0-9\s\-_]', '', text)
    
    return text