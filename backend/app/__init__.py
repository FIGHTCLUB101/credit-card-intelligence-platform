"""
Credit Card Intelligence Platform Backend Package
"""
__version__ = "1.0.0"
__author__ = "Your Name"

# Import key components for easy access
from .config import settings
from .database import get_db, engine, Base

__all__ = ["settings", "get_db", "engine", "Base"]