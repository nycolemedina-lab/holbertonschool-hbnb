#!/usr/bin/python3
"""User-specific SQLAlchemy repository module."""
from app.models.user import User
from app.persistence.repository import SQLAlchemyRepository


class UserRepository(SQLAlchemyRepository):
    """Repository for User-specific database operations."""

    def __init__(self):
        super().__init__(User)

    def get_user_by_email(self, email):
        """Retrieve a user by their email address (case-insensitive)."""
        if not email or not isinstance(email, str):
            return None
        return self.model.query.filter_by(email=email.strip().lower()).first()
