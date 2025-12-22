import pytest

from src.services.sort_funcs import bubble_sort, quick_sort, counting_sort, radix_sort, bucket_sort, heap_sort


@pytest.mark.parametrize('lst, res', [
    ([3, 2, 1], [1, 2, 3]),
    ([1, 1, 0, 0], [0, 0, 1, 1]),
])
def test_int_sorts(lst, res):
    assert bubble_sort(lst) == res
    assert quick_sort(lst) == res
    assert counting_sort(lst) == res
    assert radix_sort(lst) == res
    assert heap_sort(lst) == res


@pytest.mark.parametrize('lst, exception', [
    ([3, "2", 1], TypeError),
    (["text"] , TypeError),
])
def test_sorts_str(lst, exception):
    with pytest.raises(exception):
        bubble_sort(lst)
        quick_sort(lst)
        counting_sort(lst)
        radix_sort(lst)
        bucket_sort(lst)
        heap_sort(lst)

@pytest.mark.parametrize('lst, exception', [
    ([3, 2, 1], ValueError),
    ([0, 0.1, -0.1] , ValueError),
])
def test_bucket_sort_with_unexpected_nums(lst, exception):
    with pytest.raises(exception):
        bucket_sort(lst)
