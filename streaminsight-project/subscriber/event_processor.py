import json
from pathlib import Path
import sys

import paho.mqtt.client as mqtt

# Allow imports from project root
sys.path.append(str(Path(__file__).resolve().parents[1]))

from config.settings import MQTT_BROKER_HOST, MQTT_BROKER_PORT
from databases.mysql.mysql_connector import save_event_to_mysql
from databases.mongodb.mongo_connector import save_raw_event_to_mongodb
from databases.neo4j.neo4j_connector import save_relationships_to_neo4j


TOPIC = "streaming/events/#"


def process_event(event: dict):
    print(f"Received event: {event['event_id']} | {event['event_type']} | user={event['user_id']} | movie={event['movie_id']}")

    save_event_to_mysql(event)
    print("Saved to MySQL")

    save_raw_event_to_mongodb(event)
    print("Saved to MongoDB")

    save_relationships_to_neo4j(event)
    print("Saved to Neo4j")

    print("-" * 60)


def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print(f"Connected to MQTT broker at {MQTT_BROKER_HOST}:{MQTT_BROKER_PORT}")
        client.subscribe(TOPIC)
        print(f"Subscribed to topic: {TOPIC}")
    else:
        print(f"Connection failed with code: {reason_code}")


def on_message(client, userdata, message):
    try:
        payload = message.payload.decode("utf-8")
        event = json.loads(payload)
        process_event(event)
    except Exception as error:
        print(f"Error while processing message: {error}")


def main():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(MQTT_BROKER_HOST, MQTT_BROKER_PORT, 60)

    print("Event processor started.")
    client.loop_forever()


if __name__ == "__main__":
    main()
