import pytest

from src.services.math_funcs import fibo, fibo_recursive


@pytest.mark.parametrize('n, res', [
    (5, 5),
    (1, 1),
    (6, 8),
])
def test_fibo(n, res):
    assert fibo(n) == res
    assert fibo_recursive(n) == res


@pytest.mark.parametrize('n, exception', [
    (-1, ValueError),
    (-2, ValueError),
])
def test_fibo_negative(n, exception):
    with pytest.raises(exception):
        fibo(n)
        fibo_recursive(n)
