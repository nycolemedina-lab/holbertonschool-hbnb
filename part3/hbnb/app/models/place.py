#!/usr/bin/python3
"""Place SQLAlchemy model module."""
from sqlalchemy.orm import validates
from app import db
from app.models.base_model import BaseModel


class Place(BaseModel):
    """Represents an HBnB place mapped to the 'places' table."""
    __tablename__ = 'places'

    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(1000), nullable=True)
    price = db.Column(db.Float, nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)

    def __init__(self, title, price, latitude, longitude, description=""):
        super().__init__()
        self.title = title
        self.description = description
        self.price = price
        self.latitude = latitude
        self.longitude = longitude

    @validates('title')
    def validate_title(self, key, value):
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > 100:
            raise ValueError("title is required and must be at most 100 characters.")
        return value.strip()

    @validates('price')
    def validate_price(self, key, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or float(value) <= 0:
            raise ValueError("price must be a positive number.")
        return float(value)

    @validates('latitude')
    def validate_latitude(self, key, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not (-90.0 <= float(value) <= 90.0):
            raise ValueError("latitude must be between -90.0 and 90.0.")
        return float(value)

    @validates('longitude')
    def validate_longitude(self, key, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not (-180.0 <= float(value) <= 180.0):
            raise ValueError("longitude must be between -180.0 and 180.0.")
        return float(value)
