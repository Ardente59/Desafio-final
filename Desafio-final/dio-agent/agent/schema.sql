CREATE TABLE IF NOT EXISTS usuarios (
    username TEXT PRIMARY KEY,
    password_hash TEXT NOT NULL
);
