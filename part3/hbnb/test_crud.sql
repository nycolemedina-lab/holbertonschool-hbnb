PRAGMA foreign_keys = ON;

-- 1. READ: Verify initial seeded data
SELECT id, first_name, last_name, email, is_admin, substr(password, 1, 7) AS hash_prefix
FROM users;

SELECT id, name FROM amenities;

-- 2. CREATE: Insert a regular user, a place, link amenities, and add a review
INSERT INTO users (id, first_name, last_name, email, password, is_admin)
VALUES (
    '550e8400-e29b-41d4-a716-446655440000',
    'Jane',
    'Doe',
    'jane@hbnb.io',
    '$2b$12$eImiTXuWVxfM37uY4JANjQ==/8k9R3zN5mPqW2xL7vB4cK1jH6fD0sA',
    FALSE
);

INSERT INTO places (id, title, description, price, latitude, longitude, owner_id)
VALUES (
    '6ba7b810-9dad-11d1-80b4-00c04fd430c8',
    'Oceanfront Villa',
    'Beachfront getaway in San Juan',
    150.00,
    18.45,
    -66.07,
    '550e8400-e29b-41d4-a716-446655440000'
);

-- Link WiFi and Swimming Pool to Oceanfront Villa
INSERT INTO place_amenity (place_id, amenity_id) VALUES
    ('6ba7b810-9dad-11d1-80b4-00c04fd430c8', '7f9c24e8-3b1d-4e6a-9c52-8a1f4d7b2e90'),
    ('6ba7b810-9dad-11d1-80b4-00c04fd430c8', 'd48e19a2-6c3f-4b75-8e14-2f9c6a3d5b81');

-- Admin reviews Jane's place
INSERT INTO reviews (id, text, rating, user_id, place_id)
VALUES (
    '9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d',
    'Spotless property with an incredible ocean view.',
    5,
    '36c9050e-ddd3-4c3b-9731-9f487208bbc1',
    '6ba7b810-9dad-11d1-80b4-00c04fd430c8'
);

-- Verify relational joins across all 5 tables
SELECT p.title, u.email AS owner, a.name AS amenity, r.rating, r.text AS review
FROM places p
JOIN users u ON p.owner_id = u.id
LEFT JOIN place_amenity pa ON p.id = pa.place_id
LEFT JOIN amenities a ON pa.amenity_id = a.id
LEFT JOIN reviews r ON p.id = r.place_id;

-- 3. UPDATE: Modify place price and review rating
UPDATE places
SET price = 175.00, updated_at = CURRENT_TIMESTAMP
WHERE id = '6ba7b810-9dad-11d1-80b4-00c04fd430c8';

UPDATE reviews
SET rating = 4, text = 'Great stay overall.'
WHERE id = '9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d';

SELECT id, title, price FROM places;
SELECT id, rating, text FROM reviews;

-- 4. DELETE: Remove the test place and confirm cascade removes place_amenity & reviews
DELETE FROM places WHERE id = '6ba7b810-9dad-11d1-80b4-00c04fd430c8';
DELETE FROM users WHERE id = '550e8400-e29b-41d4-a716-446655440000';

-- Confirm counts are back to initial seeded state (1 admin user, 3 amenities, 0 places/reviews/links)
SELECT
    (SELECT COUNT(*) FROM users) AS users_count,
    (SELECT COUNT(*) FROM amenities) AS amenities_count,
    (SELECT COUNT(*) FROM places) AS places_count,
    (SELECT COUNT(*) FROM reviews) AS reviews_count,
    (SELECT COUNT(*) FROM place_amenity) AS place_amenity_count;
