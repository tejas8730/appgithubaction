from src.math_operations import add_numbers, subtract_numbers

def test_add_numbers():
    assert add_numbers(2, 3) == 5   
    assert add_numbers(2, 4) == 6 


def test_subtract_numbers():
    assert subtract_numbers(5, 3) == 2
    