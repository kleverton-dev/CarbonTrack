def test_create_and_get_activity(client):
    payload = {"category": "energy", "consumption": 100}
    create_resp = client.post("/activities", json=payload)

    assert create_resp.status_code == 201
    created = create_resp.json()
    assert created["emissions"] == 5

    get_resp = client.get(f"/activities/{created['id']}")
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == created["id"]


def test_each_test_starts_with_empty_database(client):
    assert client.get("/activities").json() == []