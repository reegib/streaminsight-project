# StreamInsight

**StreamInsight: Real-Time Streaming Platform Analytics Using MQTT, Python, MySQL, MongoDB and Neo4j**

This project simulates a real-time streaming platform data pipeline.

A Python publisher generates fake user activity events, such as playing a movie, rating a movie, adding it to the watchlist, or finishing watching.  
These events are sent through MQTT.  
A Python subscriber receives the events, processes them, and stores different parts of the data in different databases:

- **MySQL**: structured relational data such as users, movies, ratings and watch events.
- **MongoDB**: raw JSON event logs.
- **Neo4j**: graph relationships between users, movies, genres, devices and platforms.

## Architecture

```text
Fake Streaming Event Generator
        |
        | publishes JSON messages
        v
MQTT Broker: Mosquitto
        |
        | topics:
        | streaming/events/watch
        | streaming/events/rating
        | streaming/events/watchlist
        v
Python Event Processor
        |
        |-- MySQL: structured relational data
        |-- MongoDB: raw JSON event logs
        |-- Neo4j: graph relationships
```

## Technologies

- Python
- MQTT / Eclipse Mosquitto
- Paho MQTT
- MySQL
- MongoDB
- Neo4j

## How to run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Copy `.env.example` to `.env` and fill in your own database credentials.

### 3. Start MQTT broker

For example, using Docker:

```bash
docker run -it -p 1883:1883 eclipse-mosquitto
```

Or use a locally installed Mosquitto broker.

### 4. Create MySQL database

Run the SQL script:

```sql
source databases/mysql/schema.sql;
```

### 5. Start the subscriber

```bash
python subscriber/event_processor.py
```

### 6. Start the publisher

```bash
python publisher/fake_event_generator.py
```
docker start streaminsight-neo4j

docker start streaminsight-mongodb

## Expected result

The publisher sends fake streaming events through MQTT.  
The subscriber receives them and writes:

- structured data into MySQL;
- raw JSON logs into MongoDB;
- graph relationships into Neo4j.

The result can be shown through terminal output, MySQL Workbench, MongoDB Atlas/Compass and Neo4j Browser.
