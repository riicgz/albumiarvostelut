CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    password_hash TEXT
);

CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    title TEXT,
    description TEXT,
    verdict INTEGER,
    user_id INTEGER REFERENCES users
);

CREATE TABLE comments (
    id INTEGER PRIMARY KEY,
    review_id INTEGER REFERENCES reviews,
    user_id INTEGER REFERENCES users,
    content TEXT
);

CREATE TABLE classes (
    id INTEGER PRIMARY KEY,
    title TEXT,
    value TEXT
);

CREATE TABLE review_classes (
    id INTEGER PRIMARY KEY,
    review_id INTEGER REFERENCES reviews,
    title TEXT,
    value TEXT
);

CREATE TABLE images (
    id INTEGER PRIMARY KEY,
    review_id INTEGER REFERENCES reviews,
    image BLOB
);

CREATE INDEX idx_reviews_user_id ON reviews (user_id);
CREATE INDEX idx_comments_review_id ON comments (review_id);
CREATE INDEX idx_review_classes_review_id ON review_classes (review_id);
CREATE INDEX idx_images_review_id ON images (review_id);