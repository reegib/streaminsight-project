DROP DATABASE IF EXISTS streaminsight;
CREATE DATABASE streaminsight;
USE streaminsight;

CREATE TABLE users (
    user_id VARCHAR(10) PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    country VARCHAR(100),
    subscription_type VARCHAR(50)
);

CREATE TABLE movies (
    movie_id VARCHAR(10) PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    genre VARCHAR(100),
    release_year INT,
    content_type VARCHAR(50)
);

CREATE TABLE events (
    event_id VARCHAR(20) PRIMARY KEY,
    user_id VARCHAR(10),
    movie_id VARCHAR(10),
    event_type VARCHAR(50),
    device_type VARCHAR(50),
    platform VARCHAR(100),
    watch_time_minutes INT NULL,
    event_timestamp DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
);

CREATE TABLE ratings (
    rating_id INT AUTO_INCREMENT PRIMARY KEY,
    event_id VARCHAR(20),
    user_id VARCHAR(10),
    movie_id VARCHAR(10),
    rating INT,
    rating_timestamp DATETIME,
    FOREIGN KEY (event_id) REFERENCES events(event_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
);

CREATE TABLE watchlist (
    watchlist_id INT AUTO_INCREMENT PRIMARY KEY,
    event_id VARCHAR(20),
    user_id VARCHAR(10),
    movie_id VARCHAR(10),
    added_timestamp DATETIME,
    FOREIGN KEY (event_id) REFERENCES events(event_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (movie_id) REFERENCES movies(movie_id)
);
