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
