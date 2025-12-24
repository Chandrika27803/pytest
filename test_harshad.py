import pytest
from harshad import (harshad,main)
@pytest.mark.parametrize("n, result", [
    (25, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,12,18,20,21,24])
])
def test_harshad_num(n, result):
    assert harshad(n) == result
