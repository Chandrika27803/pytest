import pytest
from armstrong1 import (armstrong,main)
@pytest.mark.parametrize("n1, n2, result", [
    (1, 200, [1, 2, 3, 4, 5, 6, 7, 8, 9, 153])
])
def test_armstrong_range(n1, n2, result):
    assert armstrong(n1, n2) == result
