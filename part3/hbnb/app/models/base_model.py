#!/usr/bin/python3
"""BaseModel module defining common attributes and lifecycle methods."""
import uuid
from datetime import datetime, timezone
from app import db


class BaseModel(db.Model):
    """Base class for all HBnB domain entities."""
    __abstract__ = True  # Prevents SQLAlchemy from creating a table for BaseModel

    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __init__(self, *args, **kwargs):
        """Initialize base attributes and pass keyword arguments to SQLAlchemy."""
        super().__init__(*args, **kwargs)
        if not self.id:
            self.id = str(uuid.uuid4())
        if not self.created_at:
            self.created_at = datetime.utcnow()
        if not self.updated_at:
            self.updated_at = datetime.utcnow()

    def save(self):
        """Update the updated_at timestamp whenever the object is modified."""
        self.updated_at = datetime.utcnow()
        db.session.commit()

    def update(self, data: dict):
        """Update attributes from a dictionary and refresh updated_at."""
        if not isinstance(data, dict):
            raise TypeError("data must be a dictionary.")

        protected = {"id", "created_at", "updated_at"}
        for key, value in data.items():
            if key not in protected and hasattr(self, key):
                setattr(self, key, value)
        self.save()
