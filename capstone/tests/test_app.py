from app import app

def test_health():
    r = app.test_client().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"

def test_add_task():
    c = app.test_client()
    r = c.post("/tasks", json={"title": "learn devops"})
    assert r.status_code == 201
    assert "learn devops" in c.get("/tasks").get_json()["tasks"]
