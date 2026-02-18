import pytest
from app.calculation.calculation import CalculationFactory


@pytest.mark.parametrize("op,a,b,result", [
    ("add", 2, 3, 5),
    ("subtract", 5, 2, 3),
    ("multiply", 3, 4, 12),
    ("divide", 10, 2, 5),
])
def test_factory(op, a, b, result):
    calc = CalculationFactory.create(op, a, b)
    assert calc.compute() == result


def test_invalid_operation():
    with pytest.raises(ValueError):
        CalculationFactory.create("wrong", 1, 2)