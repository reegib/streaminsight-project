from neo4j import GraphDatabase

from config.settings import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD


def get_neo4j_driver():
    return GraphDatabase.driver(
        NEO4J_URI,
        auth=(NEO4J_USER, NEO4J_PASSWORD)
    )


def save_relationships_to_neo4j(event: dict):
    driver = get_neo4j_driver()

    with driver.session() as session:
        # 1. Create or update basic nodes:
        # User, Movie, Genre, Device, Platform
        session.run(
            """
            MERGE (u:User {user_id: $user_id})
            SET u.username = $username,
                u.country = $country,
                u.subscription_type = $subscription_type

            MERGE (m:Movie {movie_id: $movie_id})
            SET m.title = $movie_title,
                m.release_year = $release_year,
                m.content_type = $content_type

            MERGE (g:Genre {name: $genre})
            MERGE (d:Device {type: $device_type})
            MERGE (p:Platform {name: $platform})

            MERGE (m)-[:BELONGS_TO]->(g)
            MERGE (u)-[:USES]->(d)
            MERGE (m)-[:AVAILABLE_ON]->(p)
            """,
            **event
        )

        # 2. Create relationship depending on event type
        if event["event_type"] in ["play", "pause", "finish", "skip"]:
            session.run(
                """
                MATCH (u:User {user_id: $user_id})
                MATCH (m:Movie {movie_id: $movie_id})
                MERGE (u)-[r:WATCHED]->(m)
                SET r.last_event = $event_type,
                    r.last_watch_time_minutes = $watch_time_minutes,
                    r.last_timestamp = $timestamp
                """,
                **event
            )

        elif event["event_type"] == "like":
            session.run(
                """
                MATCH (u:User {user_id: $user_id})
                MATCH (m:Movie {movie_id: $movie_id})
                MERGE (u)-[r:LIKED]->(m)
                SET r.timestamp = $timestamp
                """,
                **event
            )

        elif event["event_type"] == "rate":
            session.run(
                """
                MATCH (u:User {user_id: $user_id})
                MATCH (m:Movie {movie_id: $movie_id})
                MERGE (u)-[r:RATED]->(m)
                SET r.rating = $rating,
                    r.timestamp = $timestamp
                """,
                **event
            )

        elif event["event_type"] == "add_to_watchlist":
            session.run(
                """
                MATCH (u:User {user_id: $user_id})
                MATCH (m:Movie {movie_id: $movie_id})
                MERGE (u)-[r:ADDED_TO_WATCHLIST]->(m)
                SET r.timestamp = $timestamp
                """,
                **event
            )

    driver.close()