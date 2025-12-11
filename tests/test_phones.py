import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.redis import get_redis


class InMemoryRedis:
    def __init__(self):
        self.store = {}

    async def get(self, key):
        return self.store.get(key)

    async def set(self, key, value):
        self.store[key] = value
        return True

    async def exists(self, key):
        return 1 if key in self.store else 0

    async def delete(self, key):
        if key in self.store:
            del self.store[key]
            return 1
        return 0


@pytest.fixture()
def client():
    fake = InMemoryRedis()

    async def _override():
        yield fake

    app.dependency_overrides[get_redis] = _override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_crud_flow(client: TestClient):
    phone = "+79991234567"

    # GET not found
    r = client.get(f"/api/v1/phones/{phone}")
    assert r.status_code == 404

    # POST create
    r = client.post("/api/v1/phones", json={"phone": phone, "address": "Addr 1"})
    assert r.status_code == 201
    assert r.json()["address"] == "Addr 1"

    # POST conflict
    r = client.post("/api/v1/phones", json={"phone": phone, "address": "Addr 2"})
    assert r.status_code == 409

    # POST upsert
    r = client.post("/api/v1/phones?upsert=true", json={"phone": phone, "address": "Addr 2"})
    assert r.status_code == 200
    assert r.json()["address"] == "Addr 2"

    # GET ok
    r = client.get(f"/api/v1/phones/{phone}")
    assert r.status_code == 200
    assert r.json()["address"] == "Addr 2"

    # PUT update
    r = client.put(f"/api/v1/phones/{phone}", json={"address": "Addr 3"})
    assert r.status_code == 200
    assert r.json()["address"] == "Addr 3"

    # DELETE ok
    r = client.delete(f"/api/v1/phones/{phone}")
    assert r.status_code == 204

    # DELETE not found
    r = client.delete(f"/api/v1/phones/{phone}")
    assert r.status_code == 404
