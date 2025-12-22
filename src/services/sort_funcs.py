from typing import List


def bubble_sort(a: List[int]) -> List[int]:
    """
    Sort a list of numbers using bubble sort.
    :param a:   list of numbers to sort
    :return:   sorted list of numbers
    """
    if any((not isinstance(x, int)) for x in a):
        raise TypeError

    lst = a.copy()
    for i in range(len(lst)):
        for j in range(len(lst) - 1):
            if lst[j] > lst[j + 1]:
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
    return lst


def quick_sort(a: List[int]) -> List[int]:
    """
    Sort a list of numbers using quick sort.
    :param a:   list of numbers to sort
    :return:   sorted list of numbers
    """
    if any((not isinstance(x, int)) for x in a):
        raise TypeError

    lst = a.copy()

    if len(lst) < 2:
        return lst

    pivot = lst[-1]
    left = [x for x in lst if x < pivot]
    pivots = [x for x in lst if x == pivot]
    right = [x for x in lst if x > pivot]

    return quick_sort(left) + pivots + quick_sort(right)


def counting_sort(a: List[int]) -> List[int]:
    """
    Sort a list of numbers using counting sort.
    :param a:   list of numbers to sort
    :return:   sorted list of numbers
    """

    if not a:
        return []

    if any((not isinstance(x, int)) for x in a):
        raise TypeError

    min_val = min(a)
    max_val = max(a)
    count = [0] * (max_val - min_val + 1)

    for num in a:
        count[num - min_val] += 1

    res = []
    for i in range(len(count)):
        res.extend([i + min_val] * count[i])
    return res


def radix_sort(a: List[int], base: int = 10) -> List[int]:
    """
    Sort a list of numbers using radix sort.
    :param a:   list of numbers to sort
    :param base:
    :return:   sorted list of numbers
    """
    if any((not isinstance(x, int)) for x in a):
        raise TypeError

    lst = a.copy()

    max_dig = max([len(str(x)) for x in lst])
    bins = [[] for _ in range(base)]

    for i in range(0, max_dig):
        for x in lst:
            dig = (x // base ** i) % base
            bins[dig].append(x)
            
        lst = [x for queue in bins for x in queue]
        bins = [[] for _ in range(base)]
        
    return lst


def bucket_sort(a: List[float], buckets: int | None = None) -> List[float]:
    """Bucket sort: предполагается равномерное распределение на [0, 1).
    Если нет — добавьте нормализацию.
    """
    raise NotImplementedError


def heap_sort(a: List[int]) -> List[int]:
    """Heap sort: сначала построение кучи, затем последовательные извлечения.
    """
    raise NotImplementedError
