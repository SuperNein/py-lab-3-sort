from typing import List
import random

def rand_int_array(
    n: int,
    lo: int,
    hi: int,
    *,
    distinct: bool = False,
    seed: int | None = None
) -> List[int]:
    """
    Generate a random integer list with n elements.
    :param n:   number of values
    :param lo:   min value
    :param hi:   max value
    :param distinct:   all values are distinct if True
    :param seed:   random seed
    :return:   list of ints
    """
    if seed is not None:
        random.seed(seed)

    if distinct:
        return random.sample(range(lo, hi + 1), n)
    else:
        return [random.randint(lo, hi) for _ in range(n)]


def nearly_sorted(
    n: int,
    swaps: int,
    *,
    seed: int | None = None
) -> List[int]:
    """
    Generate a nearly sorted random integer list with n elements.
    :param n:   number of values
    :param swaps:   number of swaps
    :param seed:   random seed
    :return:   list of ints
    """
    if seed is not None:
        random.seed(seed)

    lst = list(range(n))
    for x in range(swaps):
        i, j = random.sample(range(n), 2)
        lst[i], lst[j] = lst[j], lst[i]

    return lst


def many_duplicates(
    n: int,
    k_unique: int = 5,
    *,
    seed: int | None = None
) -> List[int]:
    """
    Generate a many-duplicate random integer list with n elements.
    :param n:   number of values
    :param k_unique:   number of unique elements
    :param seed:   random seed
    :return:   list of ints
    """
    if seed is not None:
        random.seed(seed)

    unique_vals = random.sample(range(-n, n), k_unique)
    return [random.choice(unique_vals) for _ in range(n)]


def reverse_sorted(n: int) -> List[int]:
    """
    Generate reverse sorted random integer list with n elements.
    :param n:   number of values
    :return:   list of ints
    """
    return list(reversed(range(n)))


def rand_float_array(
    n: int,
    lo: float = 0.0,
    hi: float = 1.0,
    *,
    seed: int | None = None
) -> List[float]:
    """
    Generate a random float array with n elements.
    :param n:   number of values
    :param lo:   min value
    :param hi:   max value
    :param seed:   random seed
    :return:   list of floats
    """
    if seed is not None:
        random.seed(seed)

    return [random.uniform(lo, hi) for _ in range(n)]
