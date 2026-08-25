from app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["product"] == "AuthorIZE"
    assert response.json["stage"] == "public-mvp"
