import os
from pymongo import MongoClient, ReturnDocument

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
MONGODB_DB_NAME = os.getenv("MONGODB_DB_NAME", "recipe_book")

_client: MongoClient | None = None


def get_client() -> MongoClient:
    global _client
    if _client is None:
        _client = MongoClient(MONGODB_URL)
    return _client


def get_db():
    return get_client()[MONGODB_DB_NAME]


def get_collection(name: str):
    return get_db()[name]


def next_id(collection_name: str) -> int:
    """Simple auto-increment id so the API keeps using integer IDs."""
    counters = get_collection("counters")
    doc = counters.find_one_and_update(
        {"_id": collection_name},
        {"$inc": {"seq": 1}},
        upsert=True,
        return_document=ReturnDocument.AFTER,
    )
    return int(doc["seq"])


def close_client():
    global _client
    if _client is not None:
        _client.close()
        _client = None
