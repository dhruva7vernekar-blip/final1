from app import math_operation

def test_math_operation():
    result = math_operation(4, 2)
    expected = "addition: 6, subtraction: 2, multiplication: 8, division: 2.0"
    assert result == expected
