import pytest
from multiply import multiply

def test_multiply_one_times_one():
       assert multiply(1, 1) == 1
def test_multiply_two_times_two():
       assert multiply(2, 2) == 4
def test_multiply_three_times_three():
       assert multiply(3, 3) == 9
def test_multiply_four_times_four():
       assert multiply(4, 4) == 16
def test_multiply_twenty_three_times_forty_five():
       assert multiply(23, 45) == 23 * 45