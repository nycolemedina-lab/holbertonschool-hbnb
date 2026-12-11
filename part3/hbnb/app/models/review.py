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
    place_id = db.Column(db.String(36), db.ForeignKey('places.id'), nullable=False)
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)

    place = db.relationship('Place', back_populates='reviews')
    user = db.relationship('User', back_populates='reviews')

    def __init__(self, text, rating, place=None, user=None, place_id=None, user_id=None):
        super().__init__()
        self.text = text
        self.rating = rating
        if place is not None:
            self.place = place
        elif place_id is not None:
            self.place_id = place_id
        if user is not None:
            self.user = user
        elif user_id is not None:
            self.user_id = user_id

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
