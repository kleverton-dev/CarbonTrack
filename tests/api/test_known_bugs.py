def test_get_returns_same_fields_as_post(client):
    created = client.post(
        "/activities", json={"category": "energy", "consumption": 100}
    ).json()

    fetched = client.get(f"/activities/{created['id']}").json()

    assert fetched == created


def test_list_returns_same_fields_as_post(client):
    created = client.post(
        "/activities", json={"category": "fuel", "consumption": 10}
    ).json()

    listed = client.get("/activities").json()

    assert listed == [created]