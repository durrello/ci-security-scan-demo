from app.main import app


def test_health():
    r = app.test_client().get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_greet_default():
    r = app.test_client().get("/greet")
    assert r.get_json() == {"message": "hello world"}
