CREATE TABLE songs (
    song_id VARCHAR(255) PRIMARY KEY,
    title VARCHAR(255),
    artist VARCHAR(255),
    album VARCHAR(255),
    genre VARCHAR(255),
    duration INT,
    release_date DATE
);

CREATE TABLE user_interactions (
    interaction_id SERIAL PRIMARY KEY,
    user_id VARCHAR(255),
    song_id VARCHAR(255),
    interaction_type VARCHAR(50),
    timestamp TIMESTAMP
);
