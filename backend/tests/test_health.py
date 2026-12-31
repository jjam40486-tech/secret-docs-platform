from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_ping():
    """DB 없이도 도는 테스트 → CI에서 바로 통과 가능."""
    r = client.get("/api/ping")
    assert r.status_code == 200
    assert r.json()["message"] == "pong"
