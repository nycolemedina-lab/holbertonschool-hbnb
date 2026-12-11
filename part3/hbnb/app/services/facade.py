#!/usr/bin/python3
"""Facade layer coordinating persistence and domain models for HBnB."""
from app.persistence.repository import SQLAlchemyRepository
from app.persistence.user_repository import UserRepository
from app.persistence.place_repository import PlaceRepository
from app.persistence.review_repository import ReviewRepository
from app.persistence.amenity_repository import AmenityRepository
from app.models.user import User
from app.models.amenity import Amenity
from app.models.place import Place
from app.models.review import Review


class HBnBFacade:
    def __init__(self):
        self.user_repo = UserRepository()
        self.place_repo = PlaceRepository()
        self.review_repo = ReviewRepository()
        self.amenity_repo = AmenityRepository()

    # --- User ---
    def create_user(self, user_data):
        user = User(**user_data)
        self.user_repo.add(user)
        return user

    def get_user(self, user_id):
        return self.user_repo.get(user_id)

    def get_user_by_email(self, email):
        return self.user_repo.get_user_by_email(email)

    def get_all_users(self):
        return self.user_repo.get_all()

    def update_user(self, user_id, user_data):
        user = self.user_repo.get(user_id)
        if not user:
            return None
        user.update(user_data)
        return user

    # --- Amenity ---
    def create_amenity(self, amenity_data):
        amenity = Amenity(**amenity_data)
        self.amenity_repo.add(amenity)
        return amenity

    def get_amenity(self, amenity_id):
        return self.amenity_repo.get(amenity_id)

    def get_all_amenities(self):
        return self.amenity_repo.get_all()

    def update_amenity(self, amenity_id, amenity_data):
        amenity = self.amenity_repo.get(amenity_id)
        if not amenity:
            return None
        amenity.update(amenity_data)
        return amenity

    # --- Place ---
    def create_place(self, place_data):
        data = dict(place_data)
        owner_id = data.pop('owner_id', None)
        amenity_ids = data.pop('amenities', [])

        owner = self.user_repo.get(owner_id)
        if not owner:
            raise ValueError("Invalid owner_id: User not found.")

        amenities = []
        for amenity_id in amenity_ids:
            amenity = self.amenity_repo.get(amenity_id)
            if not amenity:
                raise ValueError(f"Invalid amenity ID: {amenity_id} not found.")
            amenities.append(amenity)

        place = Place(
            title=data.get('title'),
            description=data.get('description', ''),
            price=data.get('price'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude'),
            owner=owner,
        )
        self.place_repo.add(place)

        # Transient attributes for API response until relationships are mapped
        place.owner = owner
        place.amenities = amenities
        place.reviews = []
        return place

    def get_place(self, place_id):
        return self.place_repo.get(place_id)

    def get_all_places(self):
        return self.place_repo.get_all()

    def update_place(self, place_id, place_data):
        place = self.place_repo.get(place_id)
        if not place:
            return None

        data = dict(place_data)
        if 'owner_id' in data:
            owner = self.user_repo.get(data.pop('owner_id'))
            if not owner:
                raise ValueError("Invalid owner_id: User not found.")
            place.owner = owner

        if 'amenities' in data:
            amenity_ids = data.pop('amenities')
            new_amenities = []
            for amenity_id in amenity_ids:
                amenity = self.amenity_repo.get(amenity_id)
                if not amenity:
                    raise ValueError(f"Invalid amenity ID: {amenity_id} not found.")
                new_amenities.append(amenity)
            place.amenities = []
            for amenity in new_amenities:
                place.add_amenity(amenity)

        place.update(data)
        return place

    # --- Review ---
    def create_review(self, review_data):
        user = self.user_repo.get(review_data.get('user_id'))
        if not user:
            raise ValueError("Invalid user_id: User not found.")

        place = self.place_repo.get(review_data.get('place_id'))
        if not place:
            raise ValueError("Invalid place_id: Place not found.")

        review = Review(
            text=review_data.get('text'),
            rating=review_data.get('rating'),
        )
        self.review_repo.add(review)

        # Transient attributes for API response until relationships are mapped
        review.user = user
        review.place = place
        return review

    def get_review(self, review_id):
        return self.review_repo.get(review_id)

    def get_all_reviews(self):
        return self.review_repo.get_all()

    def get_reviews_by_place(self, place_id):
        place = self.place_repo.get(place_id)
        if not place:
            return None
        return getattr(place, 'reviews', [])

    def update_review(self, review_id, review_data):
        review = self.review_repo.get(review_id)
        if not review:
            return None

        data = dict(review_data)
        data.pop('user_id', None)
        data.pop('place_id', None)
        review.update(data)
        return review

    def delete_review(self, review_id):
        review = self.review_repo.get(review_id)
        if not review:
            return False
        self.review_repo.delete(review_id)
        return True
