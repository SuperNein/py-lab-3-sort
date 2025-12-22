from time import perf_counter
from typing import Callable

from src.common.constants import TIME_ROUND, BENCHMARK_ARRAY_SIZE, BENCHMARK_SEED
from src.services import generators as gen
from src.services.sort_funcs import bubble_sort, quick_sort, counting_sort, radix_sort, bucket_sort, heap_sort


int_algos: dict[str, Callable[[list], list]] = {
    "bubble": bubble_sort,
    "quick": quick_sort,
    "counting": counting_sort,
    "radix": radix_sort,
    "heap": heap_sort,
}

float_algos: dict[str, Callable[[list], list]] = {
    "bucket": bucket_sort,
}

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


def _generate_int_arrays() -> dict[str, list[int]]:
    """
    Generate int arrays for benchmark
    :return:  dictionary of arrays for benchmark
    """
    arrays: dict[str, list[int]] = {}

    arrays["random_int"] = gen.rand_int_array(
        BENCHMARK_ARRAY_SIZE,
        -1000, 1000,
        seed=BENCHMARK_SEED,
    )
    arrays["sorted"] = gen.nearly_sorted(
        BENCHMARK_ARRAY_SIZE,
        0,
        seed=BENCHMARK_SEED,
    )
    arrays["nearly_sorted_90%"] = gen.nearly_sorted(
        BENCHMARK_ARRAY_SIZE,
        int(BENCHMARK_ARRAY_SIZE * 0.1),
        seed=BENCHMARK_SEED,
    )
    arrays["nearly_sorted_75%"] = gen.nearly_sorted(
        BENCHMARK_ARRAY_SIZE,
        int(BENCHMARK_ARRAY_SIZE * 0.25),
        seed=BENCHMARK_SEED,
    )
    arrays["nearly_sorted_50%"] = gen.nearly_sorted(
        BENCHMARK_ARRAY_SIZE,
        int(BENCHMARK_ARRAY_SIZE * 0.5),
        seed=BENCHMARK_SEED,
    )
    arrays["many_duplicates"] = gen.many_duplicates(
        BENCHMARK_ARRAY_SIZE,
        seed=BENCHMARK_SEED,
    )
    arrays["reverse_sorted"] = gen.reverse_sorted(
        BENCHMARK_ARRAY_SIZE,
    )
    return arrays


def _generate_float_arrays() -> dict[str, list[float]]:
    """
    Generate float arrays for benchmark
    :return:  dictionary of arrays for benchmark
    """
    arrays: dict[str, list[float]] = {}

    arrays["random_float"] = gen.rand_float_array(
        BENCHMARK_ARRAY_SIZE,
        seed=BENCHMARK_SEED,
    )
    return arrays


def generate_benchmark() -> dict[str, dict[str, float]]:
    """
    Return benchmark results for generated arrays.
    :return:   dictionary {algorithm: {list_name: time_ms}}
    """
    int_arrays = _generate_int_arrays()
    int_benchmark = benchmark_sorts(int_arrays, int_algos)

    float_arrays = _generate_float_arrays()
    float_benchmark = benchmark_sorts(float_arrays, float_algos)

    return int_benchmark | float_benchmark


def benchmark_output(
        benchmark: dict[str, dict[str, float]] | None = None
) -> None:
    if benchmark is None:
        benchmark = generate_benchmark()

    print("Array size: ", BENCHMARK_ARRAY_SIZE)
    print("Seed: ", BENCHMARK_SEED)

    for alg_name, arrays in benchmark.items():
        print(f"\n====== Algorithm: {alg_name} sort ======")
        for lst_name, time in arrays.items():
            print(f"\t{lst_name}: {time} ms")


if __name__ == "__main__":
    # BENCHMARK_ARRAY_SIZE = 900
    benchmark_output()
