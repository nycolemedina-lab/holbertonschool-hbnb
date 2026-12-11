#!/usr/bin/python3
"""Amenity SQLAlchemy model module."""
from sqlalchemy.orm import validates
from app import db
from app.models.base_model import BaseModel
from app.models.place import place_amenity


class Amenity(BaseModel):
    """Represents an HBnB amenity mapped to the 'amenities' table."""
    __tablename__ = 'amenities'

    name = db.Column(db.String(50), nullable=False, unique=True)
    places = db.relationship('Place', secondary=place_amenity, back_populates='amenities')

    def __init__(self, name):
        super().__init__()
        self.name = name

    @validates('name')
    def validate_name(self, key, value):
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > 50:
            raise ValueError("name is required and must be at most 50 characters.")
        return value.strip()
