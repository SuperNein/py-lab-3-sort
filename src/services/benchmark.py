from time import perf_counter
from typing import Callable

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


def benchmark_sorts(
        arrays: dict[str, list],
        algos: dict[str, Callable[[list], list]]
) -> dict[str, dict[str, float]]:
    """
    Return benchmark results
    :param arrays:   dictionary {list_name: list}
    :param algos:   dictionary {algorithm_name: sort_function}
    :return:   dictionary {algorithm: {list_name: time_ms}}
    """
    res: dict[str, dict[str, float]] = {}
    
    for alg_name, algo_func in algos.items():
        res[alg_name] = {}
        
        for lst_name, lst in arrays.items():
            array_copy = lst.copy()
            res[alg_name][lst_name] = timeit_once(algo_func, array_copy)

    return res
