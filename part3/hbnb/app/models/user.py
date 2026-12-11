#!/usr/bin/python3
"""User model module."""
import re
from sqlalchemy.orm import validates
from app.models.base_model import BaseModel
from app import db, bcrypt


class User(BaseModel):
    """Represents an HBnB user mapped to the 'users' table."""
    __tablename__ = 'users'

    EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    # Relationships (uncomment or keep once Place and Review are mapped to SQLAlchemy)
    # places = db.relationship('Place', backref='owner', lazy=True, cascade='all, delete-orphan')
    # reviews = db.relationship('Review', backref='user', lazy=True, cascade='all, delete-orphan')

    def __init__(self, first_name: str, last_name: str, email: str, password: str, is_admin: bool = False):
        super().__init__()
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.hash_password(password)
        self.is_admin = is_admin

    @validates('first_name')
    def validate_first_name(self, key, value):
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > 50:
            raise ValueError("first_name is required and must be at most 50 characters.")
        return value.strip()

    @validates('last_name')
    def validate_last_name(self, key, value):
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > 50:
            raise ValueError("last_name is required and must be at most 50 characters.")
        return value.strip()

    @validates('email')
    def validate_email(self, key, value):
        if not isinstance(value, str) or not self.EMAIL_REGEX.match(value.strip()):
            raise ValueError("Invalid email format.")
        return value.strip().lower()

    @validates('is_admin')
    def validate_is_admin(self, key, value):
        if not isinstance(value, bool):
            raise ValueError("is_admin must be a boolean.")
        return value

    def hash_password(self, password: str):
        """Hashes the password before storing it."""
        if not isinstance(password, str) or not password.strip():
            raise ValueError("Password is required and cannot be empty.")
        self.password = bcrypt.generate_password_hash(password).decode('utf-8')

    def verify_password(self, password: str) -> bool:
        """Verifies if the provided password matches the hashed password."""
        return bcrypt.check_password_hash(self.password, password)

    def update(self, data: dict):
        """Update user attributes, hashing password if provided."""
        data = dict(data)
        if "password" in data:
            self.hash_password(data.pop("password"))
        super().update(data)
