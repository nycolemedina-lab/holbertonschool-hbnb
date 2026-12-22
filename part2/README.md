# HBnB — Part 2: Business Logic & REST API

## Overview
Part 2 implements the core **Business Logic** and **Presentation (REST API)** layers for the **HBnB** (Holberton BnB) application using **Python**, **Flask**, and **flask-restx**. All data is stored in memory using the repository pattern, making the API ready to swap in a persistent database in Part 3 without changing the routes.

## Architecture
The project follows a 3-layer architecture:
- **Presentation Layer (`app/api/v1/`):** Defines RESTful endpoints, parses JSON payloads, and handles HTTP responses with Swagger documentation via `flask-restx`.
- **Business Logic Layer (`app/models/` + `app/services/facade.py`):** Defines domain entities (`User`, `Place`, `Review`, `Amenity`), validation rules, and the `HBnBFacade` that coordinates operations.
- **Persistence Layer (`app/persistence/repository.py`):** Provides an `InMemoryRepository` implementing the `Repository` interface for CRUD operations.

## Project Structure
```text
part2/
├── run.py
├── config.py
├── requirements.txt
└── app/
    ├── __init__.py
    ├── api/
    │   └── v1/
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
