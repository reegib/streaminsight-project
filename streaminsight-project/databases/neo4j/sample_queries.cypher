// 1. Show graph
MATCH (n)-[r]->(m)
RETURN n, r, m
LIMIT 50;

// 2. Users and watched movies
MATCH (u:User)-[r:WATCHED]->(m:Movie)
RETURN u, r, m
LIMIT 30;

// 3. Movies by genre
MATCH (m:Movie)-[:BELONGS_TO]->(g:Genre)
RETURN m.title AS movie, g.name AS genre;

// 4. Most watched movies
MATCH (:User)-[r:WATCHED]->(m:Movie)
RETURN m.title AS movie, count(r) AS watches
ORDER BY watches DESC;

// 5. Simple recommendation idea: users who watched the same movie
MATCH (u1:User)-[:WATCHED]->(m:Movie)<-[:WATCHED]-(u2:User)
WHERE u1 <> u2
RETURN u1.username AS user1, m.title AS common_movie, u2.username AS user2
LIMIT 20;
