def add(a, b):
    return a + b

def is_even(number):
    return number % 2 == 0

def test_add():
    assert add(2, 3) == 5

def test_is_even_true():
    assert is_even(8) is True

def test_is_even_false():
    assert is_even(7) is False
