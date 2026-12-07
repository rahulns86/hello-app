from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_home_returns_message_and_version():
    response = client().get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert "from Docker/Kubernetes" in data["message"]
    assert "version" in data
    assert "hostname" in data


def test_health_is_ok():
    response = client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
