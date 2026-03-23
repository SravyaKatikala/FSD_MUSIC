CREATE DATABASE emotion_music;

USE emotion_music;

CREATE TABLE history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_text TEXT,
    emotion VARCHAR(50),
    songs TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);