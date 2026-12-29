from main import TEXT


def test_gate():
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip()
    assert "86 out of 100" in TEXT
