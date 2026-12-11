#!/usr/bin/python3
"""Amenity-specific SQLAlchemy repository module."""
from app.models.amenity import Amenity
from app.persistence.repository import SQLAlchemyRepository


class AmenityRepository(SQLAlchemyRepository):
    """Repository for Amenity-specific database operations."""

    def __init__(self):
        super().__init__(Amenity)

    def get_by_name(self, name):
        """Retrieve an amenity by name."""
        if not name or not isinstance(name, str):
            return None
        return self.model.query.filter_by(name=name.strip()).first()
