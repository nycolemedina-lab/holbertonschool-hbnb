#!/usr/bin/python3
"""Review SQLAlchemy model module."""
from sqlalchemy.orm import validates
from app import db
from app.models.base_model import BaseModel


class Review(BaseModel):
    """Represents an HBnB review mapped to the 'reviews' table."""
    __tablename__ = 'reviews'

    text = db.Column(db.String(1000), nullable=False)
    rating = db.Column(db.Integer, nullable=False)

    def __init__(self, text, rating):
        super().__init__()
        self.text = text
        self.rating = rating

    @validates('text')
    def validate_text(self, key, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("text is required and cannot be empty.")
        return value.strip()

    @validates('rating')
    def validate_rating(self, key, value):
        if isinstance(value, bool) or not isinstance(value, int) or not (1 <= value <= 5):
            raise ValueError("rating must be an integer between 1 and 5.")
        return value
