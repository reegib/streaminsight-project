# Functional Test Plan

## Test 1: MQTT publishing

**Goal:** Check that the publisher sends fake streaming events to MQTT topics.

**Expected result:** Terminal shows published events.

## Test 2: MQTT subscribing

**Goal:** Check that the subscriber receives messages from the MQTT broker.

**Expected result:** Terminal shows received events.

## Test 3: MySQL insertion

**Goal:** Check that structured event data is inserted into MySQL tables.

**Expected result:** MySQL Workbench shows records in users, movies, events, ratings and watchlist tables.

## Test 4: MongoDB insertion

**Goal:** Check that raw JSON events are inserted into MongoDB.

**Expected result:** MongoDB Atlas or Compass shows documents in the raw_events collection.

## Test 5: Neo4j graph creation

**Goal:** Check that graph nodes and relationships are created.

**Expected result:** Neo4j Browser shows users, movies, genres, devices and relationships.

## Test 6: Processing 100 events

**Goal:** Check that the system can process a small stream of events.

**Expected result:** At least 100 events are stored in MySQL and MongoDB, and corresponding relationships appear in Neo4j.
