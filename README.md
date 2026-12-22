# HBnB — Holberton BnB Full-Stack Web Application

## Overview
**HBnB** is a full-stack AirBnB-inspired web application built progressively across modular stages:
* **Part 2 — Business Logic & REST API:** Core domain models (`User`, `Place`, `Amenity`, `Review`), the Facade pattern, an in-memory repository, and RESTful API endpoints documented with Swagger UI (`flask-restx`).
* **Part 3 — Authentication, Authorization & Database Integration:** Persistent relational storage with **SQLAlchemy** and **SQLite**, **bcrypt** password hashing, **JWT authentication**, role-based access control (RBAC), and **CORS** support.
* **Part 4 — Simple Web Client:** Semantic **HTML5**, **CSS3**, and vanilla **JavaScript (ES6+)** frontend consuming the Part 3 API via the Fetch API with JWT cookie-based session management.

---

## Architecture Overview
The backend follows a clean **3-Layer Architecture** decoupled via the **Facade** and **Repository** design patterns:
* **Presentation Layer (`app/api/v1/`):** Handles HTTP routing, JSON parsing, JWT verification, and status codes.
* **Business Logic Layer (`app/models/` & `app/services/facade.py`):** Defines domain models, validation rules, password hashing, and the `HBnBFacade` coordinator.
* **Persistence Layer (`app/persistence/repository.py`):** Abstracts CRUD operations (`InMemoryRepository` in Part 2; `SQLAlchemyRepository` in Part 3).

---

## Project Structure

```text
hbnb/
├── part2/                  # Business logic & REST API (in-memory storage)
├── part3/                  # Authenticated Flask API + SQLAlchemy/SQLite
│   ├── run.py
│   ├── config.py
│   ├── requirements.txt
│   └── app/
│       ├── __init__.py     # App factory (db, bcrypt, jwt, CORS, API)
│       ├── extensions.py
│       ├── api/v1/         # auth, users, places, amenities, reviews
│       ├── models/         # base_model, user, place, amenity, review
│       ├── services/       # facade.py
│       └── persistence/    # repository.py
└── part4/                  # Simple Web Client (HTML/CSS/JS)
    ├── index.html          # Places list & client-side price filter
    ├── login.html          # Login form
    ├── place.html          # Place details, reviews & inline review form
    ├── add_review.html     # Protected standalone review form
    ├── styles.css          # Shared stylesheet
    ├── scripts.js          # Fetch API logic, cookies & DOM manipulation
    └── images/             # logo.png & icon.png
```

---

## Getting Started

### Prerequisites
* **Python 3**
* A modern web browser

### 1. Start the Backend API (Part 3)
Open a terminal, navigate to `part3/`, create and activate a virtual environment, install dependencies, and run the Flask server:

```bash
cd part3
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 run.py
```

The backend API and interactive **Swagger UI** will be available at:
`http://127.0.0.1:5000/api/v1/`

### 2. Start the Frontend Web Client (Part 4)
Open a **second terminal**, navigate to `part4/` (no virtual environment required), and start Python's built-in HTTP server:

```bash
cd part4
python3 -m http.server 8000
```

### 3. Open the Application in Your Browser
* **Home (Places List & Price Filter):** `http://127.0.0.1:8000/index.html`
* **Login:** `http://127.0.0.1:8000/login.html`

---

## Key Authentication Flow
1. **Register a User:** Send a `POST` request to `/api/v1/users/` (via Swagger UI or `curl`) with `first_name`, `last_name`, `email`, and `password`.
2. **Log In:** Submit your credentials on `login.html` or send a `POST` request to `/api/v1/auth/login`.
3. **Receive JWT Token:** The API verifies the `bcrypt`-hashed password and returns a signed `access_token`.
4. **Session Storage:** The Part 4 frontend stores the token in a browser cookie (`token=<access_token>; path=/`) and hides the **Login** link.
5. **Protected Requests:** Protected API calls include the header:
   ```text
   Authorization: Bearer <access_token>
   ```
   Unauthenticated visitors attempting to access `add_review.html` are automatically redirected to `index.html`.

---

## Key API Endpoints

| Resource | Method | Endpoint | Auth Required | Description |
| :--- | :--- | :--- | :--- | :--- |
| **Auth** | `POST` | `/api/v1/auth/login` | No | Authenticate user and return JWT `access_token` |
| **Users** | `POST` | `/api/v1/users/` | No | Register a new user account |
| **Users** | `GET` | `/api/v1/users/` | No | List all users |
| **Users** | `GET` / `PUT` | `/api/v1/users/<user_id>` | `PUT`: **Yes** (Owner/Admin) | Retrieve or update a user profile |
| **Amenities** | `GET` | `/api/v1/amenities/` | No | List all available amenities |
| **Amenities** | `POST` / `PUT` | `/api/v1/amenities/` | **Yes** (Admin) | Create or update an amenity |
| **Places** | `GET` | `/api/v1/places/` | No | List all places (used by `index.html`) |
| **Places** | `GET` | `/api/v1/places/<place_id>` | No | Get full details of a place (used by `place.html`) |
| **Places** | `POST` / `PUT` | `/api/v1/places/` | **Yes** (Owner/Admin) | Create or update a place listing |
| **Reviews** | `GET` | `/api/v1/places/<place_id>/reviews` | No | List all reviews for a specific place |
| **Reviews** | `POST` | `/api/v1/reviews/` | **Yes** (Non-owner) | Submit a new review (used by `place.html` & `add_review.html`) |
| **Reviews** | `PUT` / `DELETE` | `/api/v1/reviews/<review_id>` | **Yes** (Author/Admin) | Update or delete an existing review |

## Author

* **Name:** [Nycole Medina Tirado]
* **GitHub:** [@nycolemedina-lab](https://github.com/nycolemedina-lab)
* **Email:** [Nycole.medina@gmail.com](mailto:nycole.medina@gmail.com)
