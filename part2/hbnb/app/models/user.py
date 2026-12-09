#!/usr/bin/python3
"""User model module."""
import re
from app.models.base_model import BaseModel


class User(BaseModel):
    """Represents an HBnB user."""

    EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    def __init__(self, first_name: str, last_name: str, email: str, is_admin: bool = False):
        super().__init__()
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.is_admin = is_admin
        self.places = []   # User "1" -- "0..*" Place : owns
        self.reviews = []  # User "1" -- "0..*" Review : writes

    @property
    def first_name(self) -> str:
        return self._first_name

    @first_name.setter
    def first_name(self, value: str):
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > 50:
            raise ValueError("first_name is required and must be at most 50 characters.")
        self._first_name = value.strip()

    @property
    def last_name(self) -> str:
        return self._last_name

    @last_name.setter
    def last_name(self, value: str):
        if not isinstance(value, str) or not value.strip() or len(value.strip()) > 50:
            raise ValueError("last_name is required and must be at most 50 characters.")
        self._last_name = value.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str):
        if not isinstance(value, str) or not self.EMAIL_REGEX.match(value.strip()):
            raise ValueError("Invalid email format.")
        self._email = value.strip().lower()

    @property
    def is_admin(self) -> bool:
        return self._is_admin

    @is_admin.setter
    def is_admin(self, value: bool):
        if not isinstance(value, bool):
            raise ValueError("is_admin must be a boolean.")
        self._is_admin = value

    def add_place(self, place):
        """Associate a Place owned by this user."""
        if place not in self.places:
            self.places.append(place)

    def add_review(self, review):
        """Associate a Review written by this user."""
        if review not in self.reviews:
            self.reviews.append(review)
