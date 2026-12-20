JSON_HEADERS = {"content-type": "application/json"}


def test_huge_consumption_is_rejected_with_422(client):
    resp = client.post(
        "/activities",
        content='{"category": "fuel", "consumption": 1e308}',
        headers=JSON_HEADERS,
    )
    assert resp.status_code == 422


def test_huge_consumption_does_not_break_the_list(client):
    client.post(
        "/activities",
        content='{"category": "fuel", "consumption": 1e308}',
        headers=JSON_HEADERS,
    )
    resp = client.get("/activities")
    assert resp.status_code == 200


def test_nan_and_infinity_are_rejected_with_422(client):
    for bad in ("NaN", "Infinity"):
        resp = client.post(
            "/activities",
            content='{"category": "energy", "consumption": %s}' % bad,
            headers=JSON_HEADERS,
        )
        assert resp.status_code == 422, bad


def test_limit_value_is_accepted(client):
    resp = client.post("/activities", json={"category": "energy", "consumption": 1_000_000})
    assert resp.status_code == 201
    resp = client.post("/activities", json={"category": "energy", "consumption": 1_000_001})
    assert resp.status_code == 422