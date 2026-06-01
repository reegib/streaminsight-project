USE streaminsight;

-- 1. Count all events
SELECT COUNT(*) AS total_events
FROM events;

-- 2. Count events by type
SELECT event_type, COUNT(*) AS total
FROM events
GROUP BY event_type
ORDER BY total DESC;

-- 3. Most watched movies
SELECT m.title, COUNT(*) AS watch_events
FROM events e
JOIN movies m ON e.movie_id = m.movie_id
WHERE e.event_type IN ('play', 'pause', 'finish', 'skip')
GROUP BY m.title
ORDER BY watch_events DESC;

-- 4. Average rating by movie
SELECT m.title, AVG(r.rating) AS average_rating
FROM ratings r
JOIN movies m ON r.movie_id = m.movie_id
GROUP BY m.title
ORDER BY average_rating DESC;

-- 5. Events by device type
SELECT device_type, COUNT(*) AS total
FROM events
GROUP BY device_type
ORDER BY total DESC;
