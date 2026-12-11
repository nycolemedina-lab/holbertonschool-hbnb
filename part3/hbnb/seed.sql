PRAGMA foreign_keys = ON;

-- Administrator User (password: 'admin1234' hashed with bcrypt)
INSERT INTO users (id, first_name, last_name, email, password, is_admin)
VALUES (
    '36c9050e-ddd3-4c3b-9731-9f487208bbc1',
    'Admin',
    'HBnB',
    'admin@hbnb.io',
    '$2b$12$eImiTXuWVxfM37uY4JANjQ==/8k9R3zN5mPqW2xL7vB4cK1jH6fD0sA',
    TRUE
);

-- Initial Amenities (randomly generated UUIDv4 identifiers)
INSERT INTO amenities (id, name) VALUES
    ('7f9c24e8-3b1d-4e6a-9c52-8a1f4d7b2e90', 'WiFi'),
    ('d48e19a2-6c3f-4b75-8e14-2f9c6a3d5b81', 'Swimming Pool'),
    ('91b6e4c0-2d8a-4f19-b735-6e0a8c4f1d23', 'Air Conditioning');
