import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path
import sys

import paho.mqtt.client as mqtt

#  импорты из рута проекта
sys.path.append(str(Path(__file__).resolve().parents[1]))

from config.settings import MQTT_BROKER_HOST, MQTT_BROKER_PORT

#словари
TOPICS = {
    "play": "streaming/events/watch",
    "pause": "streaming/events/watch",
    "finish": "streaming/events/watch",
    "skip": "streaming/events/watch",
    "rate": "streaming/events/rating",
    "like": "streaming/events/rating",
    "add_to_watchlist": "streaming/events/watchlist",
}

USERS = [
    {"user_id": "U001", "username": "anna_22", "country": "Italy", "subscription_type": "premium"},
    {"user_id": "U002", "username": "mark_streams", "country": "Germany", "subscription_type": "standard"},
    {"user_id": "U003", "username": "sofia_cinema", "country": "Spain", "subscription_type": "premium"},
    {"user_id": "U004", "username": "luca_tv", "country": "Italy", "subscription_type": "basic"},
    {"user_id": "U005", "username": "maria_films", "country": "France", "subscription_type": "standard"},
]

MOVIES = [
    {"movie_id": "M001", "title": "Silent City", "genre": "Drama", "release_year": 2022, "content_type": "movie"},
    {"movie_id": "M002", "title": "Blue Signal", "genre": "Sci-Fi", "release_year": 2023, "content_type": "series"},
    {"movie_id": "M003", "title": "The Last Frame", "genre": "Thriller", "release_year": 2021, "content_type": "movie"},
    {"movie_id": "M004", "title": "Summer Archive", "genre": "Comedy", "release_year": 2024, "content_type": "series"},
    {"movie_id": "M005", "title": "Glass Garden", "genre": "Mystery", "release_year": 2020, "content_type": "movie"},
]

DEVICES = ["smart_tv", "mobile", "tablet", "laptop"]
PLATFORM = "StreamInsight"


def create_fake_event(event_number: int) -> dict:
    user = random.choice(USERS)
    movie = random.choice(MOVIES)
    event_type = random.choice(list(TOPICS.keys()))

    event = {
        "event_id": f"E{event_number:06d}",
        "user_id": user["user_id"],
        "username": user["username"],
        "country": user["country"],
        "subscription_type": user["subscription_type"],
        "movie_id": movie["movie_id"],
        "movie_title": movie["title"],
        "genre": movie["genre"],
        "release_year": movie["release_year"],
        "content_type": movie["content_type"],
        "platform": PLATFORM,
        "device_type": random.choice(DEVICES),
        "event_type": event_type,
        "watch_time_minutes": None,
        "rating": None,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    if event_type in ["play", "pause", "finish", "skip"]:
        event["watch_time_minutes"] = random.randint(1, 120)

    if event_type == "rate":
        event["rating"] = random.randint(1, 5)

    return event

#
def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(MQTT_BROKER_HOST, MQTT_BROKER_PORT, 60)

    print(f"Connected to MQTT broker at {MQTT_BROKER_HOST}:{MQTT_BROKER_PORT}")

    event_number = 1

    try:
        while True:
            event = create_fake_event(event_number)
            topic = TOPICS[event["event_type"]]
            payload = json.dumps(event)

            client.publish(topic, payload)
            print(f"Published {event['event_id']} to {topic}: {event['event_type']} by {event['user_id']} for {event['movie_id']}")

            event_number += 1
            time.sleep(4)

    except KeyboardInterrupt:
        print("\nPublisher stopped by user.")
        client.disconnect()


if __name__ == "__main__":
    main()
