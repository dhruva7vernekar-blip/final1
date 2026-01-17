from app import math_operation

def test_math_operation():
    result = math_operation(4, 2)
    assert result == "addition:6, subtraction:2, multiplication:8, division:2.0"

