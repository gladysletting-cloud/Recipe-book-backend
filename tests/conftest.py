import os
import pytest
import mongomock
from fastapi.testclient import TestClient

# Use a fake in-memory MongoDB for tests (no real server needed)
import app.database as database


@pytest.fixture()
def mongo_client(monkeypatch):
    client = mongomock.MongoClient()
    monkeypatch.setattr(database, "_client", client)
    # make next_id deterministic per test by using the same client
    yield client
    database._client = None


@pytest.fixture()
def client(mongo_client):
    # import after monkeypatch so routers use the patched get_collection
    from app.main import app
    with TestClient(app) as c:
        yield c
