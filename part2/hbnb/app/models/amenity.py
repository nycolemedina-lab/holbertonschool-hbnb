#!/usr/bin/python3
"""Amenity model module."""
from app.models.base_model import BaseModel


class Amenity(BaseModel):
    def __init__(self, name):
        super().__init__()
        self.name = self._validate_name(name)

    @staticmethod
    def _validate_name(name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Amenity name is required and cannot be empty.")
        if len(name.strip()) > 50:
            raise ValueError("Amenity name must be 50 characters or fewer.")
        return name.strip()

    def update(self, data):
        if "name" in data:
            data["name"] = self._validate_name(data["name"])
        super().update(data)
