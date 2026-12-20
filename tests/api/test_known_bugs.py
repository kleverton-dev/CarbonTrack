import pytest


@pytest.mark.xfail(
    reason="BUG-001: GET /activities/{id} não devolve o campo 'unit'",
    strict=True,
)
def test_get_returns_same_fields_as_post(client):
    created = client.post(
        "/activities", json={"category": "energy", "consumption": 100}
    ).json()

    fetched = client.get(f"/activities/{created['id']}").json()

    assert fetched["unit"] == "kgCO2e"