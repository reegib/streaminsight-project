from datetime import datetime
import mysql.connector

from config.settings import MYSQL_CONFIG


def get_mysql_connection():
    return mysql.connector.connect(**MYSQL_CONFIG)


def parse_timestamp(timestamp: str):
    # Converts ISO timestamp from Python into MySQL-compatible datetime.
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).replace(tzinfo=None)


def save_event_to_mysql(event: dict):
    connection = get_mysql_connection()
    cursor = connection.cursor()

    event_time = parse_timestamp(event["timestamp"])

    cursor.execute(
        '''
        INSERT IGNORE INTO users (user_id, username, country, subscription_type)
        VALUES (%s, %s, %s, %s)
        ''',
        (
            event["user_id"],
            event["username"],
            event["country"],
            event["subscription_type"],
        ),
    )

    cursor.execute(
        '''
        INSERT IGNORE INTO movies (movie_id, title, genre, release_year, content_type)
        VALUES (%s, %s, %s, %s, %s)
        ''',
        (
            event["movie_id"],
            event["movie_title"],
            event["genre"],
            event["release_year"],
            event["content_type"],
        ),
    )

    cursor.execute(
        '''
        INSERT IGNORE INTO events (
            event_id, user_id, movie_id, event_type, device_type,
            platform, watch_time_minutes, event_timestamp
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ''',
        (
            event["event_id"],
            event["user_id"],
            event["movie_id"],
            event["event_type"],
            event["device_type"],
            event["platform"],
            event["watch_time_minutes"],
            event_time,
        ),
    )

    if event["event_type"] == "rate" and event.get("rating") is not None:
        cursor.execute(
            '''
            INSERT INTO ratings (event_id, user_id, movie_id, rating, rating_timestamp)
            VALUES (%s, %s, %s, %s, %s)
            ''',
            (
                event["event_id"],
                event["user_id"],
                event["movie_id"],
                event["rating"],
                event_time,
            ),
        )

    if event["event_type"] == "add_to_watchlist":
        cursor.execute(
            '''
            INSERT INTO watchlist (event_id, user_id, movie_id, added_timestamp)
            VALUES (%s, %s, %s, %s)
            ''',
            (
                event["event_id"],
                event["user_id"],
                event["movie_id"],
                event_time,
            ),
        )

    connection.commit()
    cursor.close()
    connection.close()
