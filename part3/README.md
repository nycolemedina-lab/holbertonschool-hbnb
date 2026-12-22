
---

### Part 3 — `README.md`

```markdown
# HBnB — Part 3: Authentication, Authorization & Database Integration

## Overview
Part 3 extends the **HBnB** backend API with **JWT-based authentication**, **role-based authorization**, **bcrypt password hashing**, **CORS support**, and persistent storage via **SQLAlchemy** and **SQLite**.

## Key Upgrades from Part 2
- **Database Persistence (`SQLAlchemyRepository`):** Replaced the in-memory repository with SQLAlchemy backed by SQLite (`development.db`).
- **Authentication (`flask-jwt-extended`):** Added `POST /api/v1/auth/login` returning signed JWT access tokens.
- **Password Security (`flask-bcrypt`):** Passwords are hashed before storage and verified on login.
- **Authorization:** Protected endpoints enforce `@jwt_required()`, ownership checks, and admin privileges.
- **CORS (`flask-cors`):** Enabled cross-origin requests so the Part 4 frontend (`http://127.0.0.1:8000`) can communicate with the API.

## Project Structure
```text
part3/
├── run.py
├── config.py
├── requirements.txt
└── app/
    ├── __init__.py
    ├── extensions.py
    ├── api/
    │   └── v1/
    │       ├── auth.py
    │       ├── users.py
    │       ├── places.py
    │       ├── amenities.py
    │       └── reviews.py
    ├── models/
    │   ├── base_model.py
    │   ├── user.py
    │   ├── place.py
    │   ├── amenity.py
    │   └── review.py
    ├── services/
    │   └── facade.py
    └── persistence/
        └── repository.py
