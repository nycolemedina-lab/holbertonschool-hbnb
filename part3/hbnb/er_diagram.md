erDiagram
    USER {
        char(36) id PK "UUIDv4"
        varchar(255) first_name
        varchar(255) last_name
        varchar(255) email UK "Unique"
        varchar(255) password "Bcrypt hash"
        boolean is_admin "Default FALSE"
    }

    PLACE {
        char(36) id PK "UUIDv4"
        varchar(255) title
        text description
        decimal(10_2) price
        float latitude
        float longitude
        char(36) owner_id FK "References USER(id)"
    }

    BOOKING {
        char(36) id PK "UUIDv4"
        date check_in
        date check_out
        decimal(10_2) total_price
        varchar(50) status "pending, confirmed, cancelled"
        char(36) user_id FK "Guest - References USER(id)"
        char(36) place_id FK "Property - References PLACE(id)"
    }

    REVIEW {
        char(36) id PK "UUIDv4"
        text text
        int rating "1 to 5"
        char(36) user_id FK "References USER(id)"
        char(36) place_id FK "References PLACE(id)"
    }

    AMENITY {
        char(36) id PK "UUIDv4"
        varchar(255) name UK "Unique"
    }

    PLACE_AMENITY {
        char(36) place_id PK, FK "References PLACE(id)"
        char(36) amenity_id PK, FK "References AMENITY(id)"
    }

    USER ||--o{ PLACE : "owns (owner_id)"
    USER ||--o{ BOOKING : "makes (user_id)"
    PLACE ||--o{ BOOKING : "reserved in (place_id)"
    USER ||--o{ REVIEW : "writes (user_id)"
    PLACE ||--o{ REVIEW : "receives (place_id)"
    PLACE ||--o{ PLACE_AMENITY : "has"
    AMENITY ||--o{ PLACE_AMENITY : "included in"
