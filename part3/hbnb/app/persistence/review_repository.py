#!/usr/bin/python3
"""Review-specific SQLAlchemy repository module."""
from app.models.review import Review
from app.persistence.repository import SQLAlchemyRepository


class ReviewRepository(SQLAlchemyRepository):
    """Repository for Review-specific database operations."""

    def __init__(self):
        super().__init__(Review)
