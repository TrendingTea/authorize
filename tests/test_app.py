import importlib


def make_app(monkeypatch, tmp_path):
    db_path = tmp_path / "authorize-test.sqlite3"
    monkeypatch.setenv("AUTHORIZE_DB", str(db_path))

    import app
    importlib.reload(app)

    app.app.config.update(TESTING=True)
    return app.app


def test_health(monkeypatch, tmp_path):
    application = make_app(monkeypatch, tmp_path)

    response = application.test_client().get("/health")

    assert response.status_code == 200
    assert response.json["product"] == "AuthorIZE"


def test_flow(monkeypatch, tmp_path):
    application = make_app(monkeypatch, tmp_path)
    client = application.test_client()

    response = client.post(
        "/works",
        data={"title": "The Attribution Layer"},
        follow_redirects=False,
    )

    assert response.status_code == 302

    work_id = response.headers["Location"].rsplit("/", 1)[-1]

    response = client.post(
        f"/works/{work_id}/revision",
        data={
            "content": "Chapter one.",
            "contributor": "Andrew",
        },
    )

    assert response.status_code == 302

    response = client.post(
        f"/works/{work_id}/ac",
        data={
            "contributor": "Andrew",
            "type": "prompt",
            "note": "Authored provenance prompt",
            "prompt": "Describe modern authorship.",
            "storage_mode": "digest",
        },
    )

    assert response.status_code == 302

    data = client.get(f"/api/works/{work_id}").json

    assert len(data["revisions"]) == 2
    assert any(
        contribution["contribution_type"] == "prompt"
        for contribution in data["contributions"]
    )
