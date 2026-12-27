from main import LINE

def test_line():
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and LINE.strip()
    assert "0:01" in LINE
