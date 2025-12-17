from functools import lru_cache


def factorial(n: int) -> int:
    """
    Iterative factorial of a number.
    :param n:   positive number or 0
    :return:   factorial of n
    """
    if n < 0: raise ValueError

    res = 1
    for i in range(1, n + 1):
        res *= i
    return res


@lru_cache(maxsize=None)
def factorial_recursive(n: int) -> int:
    """
    Recursive factorial of a number.
    :param n:   positive number or 0
    :return:   factorial of n
    """
    if n < 0: raise ValueError
    return 1 if n == 0 else n * factorial_recursive(n - 1)


def fibo(n: int) -> int:
    """
    Iterative n fibonacci number.
    :param n:   positive number or 0
    :return:   n fibonacci number
    """
    if n < 0: raise ValueError
    elif n == 0: return 0

    fst, snd = 0, 1
    for _ in range(n - 1):
        fst, snd = snd, fst + snd

    return snd


@lru_cache(maxsize=None)
def fibo_recursive(n: int) -> int:
    """
    Recursive n fibonacci number.
    :param n:   positive number or 0
    :return:   n fibonacci number
    """
    if n < 0: raise ValueError
    elif n == 0: return 0
    elif n == 1: return 1

    return fibo_recursive(n - 1) + fibo_recursive(n - 2)
