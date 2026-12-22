# HBnB — Part 4: Simple Web Client

## Overview
This is the frontend web client for the **HBnB** (Holberton BnB) application. Built with semantic **HTML5**, **CSS3**, and vanilla **JavaScript (ES6+)**, it consumes the Flask REST API from **Part 3** using the Fetch API and manages user sessions with **JWT tokens stored in cookies**.

---

## Features
* **User Authentication (`login.html`):** Authenticates users against `POST /api/v1/auth/login`, saves the returned JWT access token in a browser cookie, and redirects to the home page.
* **Dynamic Places Listing & Filtering (`index.html`):** Fetches all available places from `GET /api/v1/places/`, dynamically renders `.place-card` elements, hides/shows the Login button based on auth state, and provides instant client-side filtering by maximum nightly price (`All`, `10`, `50`, `100`).
* **Place Details & Reviews (`place.html`):** Reads the place ID from the URL query string (`?id=<place_id>`), fetches full details (`GET /api/v1/places/<id>`) including host, price, description, amenities, and guest reviews, and reveals the inline review form only when logged in.
* **Protected Review Submission (`add_review.html`):** Allows authenticated users to submit a review and rating (`POST /api/v1/reviews/`) with the `Authorization: Bearer <token>` header. Unauthenticated visitors are automatically redirected to `index.html`.
* **W3C Compliant:** All HTML templates and stylesheets adhere to W3C accessibility and validation standards.

---

## Project Structure

```text
part4/
├── index.html        # Main landing page with price filter and places list
├── login.html        # User login form
├── place.html        # Detailed view of a single place, reviews, and inline review form
├── add_review.html   # Standalone protected page for submitting a review
├── styles.css        # Shared stylesheet across all pages
├── scripts.js        # Client-side logic (cookies, Fetch API calls, filtering, DOM updates)
└── images/
    ├── logo.png      # Application logo
    └── icon.png      # Browser favicon
