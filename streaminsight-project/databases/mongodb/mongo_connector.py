from pymongo import MongoClient

from config.settings import MONGODB_URI, MONGODB_DATABASE, MONGODB_COLLECTION


def get_mongo_collection():
    client = MongoClient(MONGODB_URI)
    database = client[MONGODB_DATABASE]
    return database[MONGODB_COLLECTION]


def save_raw_event_to_mongodb(event: dict):
    collection = get_mongo_collection()
    event_copy = event.copy()
    collection.insert_one(event_copy)
