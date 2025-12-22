from time import perf_counter
from typing import Callable, Any, Dict

from src.common.constants import TIME_ROUND


def timeit_once(func, *args, **kwargs) -> float:
    """
    Time of function work
    :param func:   function to be timed
    :return:  time in ms
    """
    start = perf_counter()
    func(*args, **kwargs)
    end = perf_counter()
    return round((end - start) * 1000, TIME_ROUND)


def benchmark_sorts(arrays: dict[str, list], algos: dict[str, Callable[[list], list]]) -> dict[str, dict[str, float]]:
    """Верните словарь: алгоритм -> (имя набора -> время).
    Подсказка: копируйте вход перед сортировкой, чтобы не портить исходный массив.
    """
    raise NotImplementedError
