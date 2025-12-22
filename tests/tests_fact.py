import pytest

from src.services.math_funcs import factorial, factorial_recursive


@pytest.mark.parametrize('n, res', [
    (5, 120),
    (1, 1),
    (6, 720),
])
def test_fact(n, res):
    assert factorial(n) == res
    assert factorial_recursive(n) == res


@pytest.mark.parametrize('n, exception', [
    (-1, ValueError),
    (-2, ValueError),
])
def test_fact_negative(n, exception):
    with pytest.raises(exception):
        factorial(n)
        factorial_recursive(n)
