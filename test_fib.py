import pytest
from fib import (fib,main)
@pytest.mark.parametrize("n,result", [
    (3,1),(4,2),(6,5)
])
def test_fib_num(n, result):
    assert fib(n) == result
