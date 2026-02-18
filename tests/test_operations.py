import pytest
from app.operation.operations import Add, Subtract, Multiply, Divide


@pytest.mark.parametrize("a,b,result", [
    (2, 3, 5),
    (-1, 1, 0),
])
def test_add(a, b, result):
    assert Add().execute(a, b) == result


@pytest.mark.parametrize("a,b,result", [
    (5, 3, 2),
])
def test_subtract(a, b, result):
    assert Subtract().execute(a, b) == result


def test_multiply():
    assert Multiply().execute(3, 4) == 12


def test_divide():
    assert Divide().execute(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        Divide().execute(10, 0)