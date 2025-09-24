from factorial import factorial
import pytest

def test_factorial_of_zero_and_one():
    assert factorial(0) == 1
    assert factorial(1) == 1

def test_factorial_of_small_numbers():
    assert factorial(3) == 6   # 3 * 2 * 1
    assert factorial(4) == 24  # 4 * 3 * 2 * 1

def test_factorial_of_larger_number():
    assert factorial(5) == 120

def test_negative_number_raises_error():
    with pytest.raises(ValueError):
        factorial(-2)
