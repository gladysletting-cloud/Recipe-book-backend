from app.services.normalize import normalize


def test_normalize_basic():
    assert normalize("Tomatoes") == "tomato"
    assert normalize("  Eggs  ") == "egg"
