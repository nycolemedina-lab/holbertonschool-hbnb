# HBnB — Part 3: Authentication & Database Integration

HBnB Part 3 evolves the RESTful API from in-memory storage into a persistent, authenticated backend powered by **Flask-JWT-Extended**, **Flask-Bcrypt**, and **SQLAlchemy** (SQLite for development, MySQL-ready for production).

---

## Project Structure

```text
part3/hbnb/
├── app/
│   ├── __init__.py              # Application factory, DB, Bcrypt & JWT initialization
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py      # API blueprint & namespace registration
│   │       ├── auth.py          # JWT login & token verification endpoints
│   │       ├── users.py         # User CRUD & admin role enforcement
│   │       ├── places.py        # Place CRUD, owner checks & amenity linking
│   │       ├── reviews.py       # Review CRUD, ownership & duplicate rules
│   │       └── amenities.py     # Amenity CRUD (admin-restricted writes)
│   ├── models/
│   │   ├── base_model.py        # Base SQLAlchemy model (UUID PK, timestamps)
│   │   ├── user.py              # User model with bcrypt password hashing
│   │   ├── place.py             # Place model & place_amenity association
│   │   ├── review.py            # Review model with rating validation
│   │   └── amenity.py           # Amenity model
│   ├── persistence/
│   │   ├── repository.py        # Abstract Repository & SQLAlchemyRepository
│   │   ├── user_repository.py   # User-specific queries (get_user_by_email)
│   │   ├── place_repository.py  # Place-specific persistence
│   │   ├── review_repository.py # Review-specific persistence
│   │   └── amenity_repository.py# Amenity-specific persistence
│   └── services/
│       └── facade.py            # Facade coordinating API, models & repositories
├── config.py                    # Development & production configuration classes
├── run.py                       # Application entry point
├── schema.sql                   # Raw SQL DDL script for table creation
├── seed.sql                     # Initial admin user & default amenities seed
├── test_crud.sql                # SQL CRUD & constraint verification script
└── README.md

---

## Authors
* **Nycole Medina** — Holberton School HBnB Project (Part 3)
