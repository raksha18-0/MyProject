from app import add

def test_valid_1():
    assert add(10, 20) == 30

def test_valid_2():
    assert add(5, 5) == 10

def test_invalid():
    assert add(10, 20) == 25