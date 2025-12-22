from typing import List


def bubble_sort(a: List[int]) -> List[int]:
    """
    Sort a list of numbers using bubble sort.
    :param a:   list of numbers to sort
    :return:   sorted list of numbers
    """
    if any((not isinstance(x, int)) for x in a):
        raise TypeError(f"expected list of int objects")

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
        raise TypeError(f"expected list of int objects")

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
        raise TypeError(f"expected list of int objects")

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
        raise TypeError(f"expected list of int objects")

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


def _insertion_sort(bucket):
    """
    Sort given bucket using insertion sort for bucket sort.
    :param bucket:   bucket from bucket sort
    :return:
    """
    for i in range(1, len(bucket)):
        key = bucket[i]
        j = i - 1

        while j >= 0 and bucket[j] > key:
            bucket[j + 1] = bucket[j]
            j -= 1
        bucket[j + 1] = key


def bucket_sort(a: List[float], buckets: int | None = None) -> List[float]:
    """
    Sort a list of numbers using bucket sort.
    :param a:   list of numbers in range [0, 1) to sort
    :param buckets:   number of buckets. len(a) if None
    :return:   sorted list of numbers
    """
    if not all(isinstance(x, (int, float)) for x in a):
        raise TypeError(f"expected list of float objects")

    if not a:
        return []

    if buckets is None:
        buckets = len(a)

    bucket_list = [[] for _ in range(buckets)]

    for num in a:
        if not (0 <= num < 1):
            raise ValueError(f"expected floats in range [0, 1), got {num}")
        index = int(num * buckets)
        if index == buckets:
            index = buckets - 1
        bucket_list[index].append(num)

    result = []
    for bucket in bucket_list:
        if bucket:
            _insertion_sort(bucket)
            result.extend(bucket)

    return result


def heap_sort(a: List[int]) -> List[int]:
    """
    Sort a list of numbers using heap sort.
    :param a:   list of numbers to sort
    :return:   sorted list of numbers
    """
    if not a:
        return []

    if not all(isinstance(x, (int, float)) for x in a):
        raise TypeError(f"expected list of int objects")

    lst = a.copy()
    n = len(lst)

    def _heapify(ind: int, heap_size: int) -> None:
        """
        Revive the max-heap property starting at index ind.
        :param ind:   index of the root
        :param heap_size:   size of the heap
        :return:   None
        """
        largest = ind
        left = 2 * ind + 1
        right = 2 * ind + 2

        if left < heap_size and lst[left] > lst[largest]:
            largest = left
        if right < heap_size and lst[right] > lst[largest]:
            largest = right

        if largest != ind:
            lst[ind], lst[largest] = lst[largest], lst[ind]
            _heapify(largest, heap_size)

    for i in range(n // 2 - 1, -1, -1):
        _heapify(i, n)

    for i in range(n - 1, 0, -1):
        lst[0], lst[i] = lst[i], lst[0]
        _heapify(0, i)

    return lst
