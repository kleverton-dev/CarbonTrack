import httpx
import pytest

BASE_URL = "http://127.0.0.1:8000"


def test_create_and_get_activity():
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
        payload = {"category": "energy", "consumption": 100}
        create_resp = client.post("/activities", json=payload)

        assert create_resp.status_code == 201
        created = create_resp.json()
        assert created["category"] == "energy"
        assert created["consumption"] == 100
        assert created["emissions"] == 5
        assert created["unit"] == "kgCO2e"
        activity_id = created["id"]

        get_resp = client.get(f"/activities/{activity_id}")
        assert get_resp.status_code == 200
        fetched = get_resp.json()
        assert fetched["id"] == activity_id
        assert fetched["emissions"] == 5

        # Limpeza do registro criado no teste
        delete_resp = client.delete(f"/activities/{activity_id}")
        assert delete_resp.status_code in (200, 204)


def test_get_nonexistent_activity_returns_404():
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
        resp = client.get("/activities/9999")
        assert resp.status_code == 404
        assert resp.json()["detail"] == "Activity not found"


def test_delete_nonexistent_activity_returns_404():
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
        resp = client.delete("/activities/9999")
        assert resp.status_code == 404
        assert resp.json()["detail"] == "Activity not found"


def test_negative_consumption_returns_422():
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
        resp = client.post(
            "/activities",
            json={"category": "energy", "consumption": -10},
        )
        assert resp.status_code == 422


def test_zero_consumption_returns_422():
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
        resp = client.post(
            "/activities",
            json={"category": "energy", "consumption": 0},
        )
        assert resp.status_code == 422


def test_invalid_category_returns_422():
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
        resp = client.post(
            "/activities",
            json={"category": "invalida", "consumption": 100},
        )
        assert resp.status_code == 422

@pytest.mark.parametrize(
    "category,consumption",
    [
        ("energy", 100),
        ("fuel", 100),
        ("transport", 100),
    ],
)
def test_create_get_and_delete_by_category(category, consumption):
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as client:
        create_resp = client.post(
            "/activities",
            json={"category": category, "consumption": consumption},
        )
        assert create_resp.status_code == 201
        created = create_resp.json()

        assert created["category"] == category
        assert created["consumption"] == consumption
        assert created["emissions"] > 0

        activity_id = created["id"]

        get_resp = client.get(f"/activities/{activity_id}")
        assert get_resp.status_code == 200
        assert get_resp.json()["id"] == activity_id

        delete_resp = client.delete(f"/activities/{activity_id}")
        assert delete_resp.status_code in (200, 204)
