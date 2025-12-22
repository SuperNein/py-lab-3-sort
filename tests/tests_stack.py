import pytest

from src.services.stack import Stack


@pytest.mark.parametrize('n', [0, 1, -1])
def test_push(n):
    stack = Stack()
    stack.push(n)
    assert len(stack) == 1
    assert stack.is_empty() == False
    assert stack.peek() == n
    assert stack.pop() == n
    assert stack.is_empty() == True


@pytest.mark.parametrize('n', [0.1, "text"])
def test_push_type_error(n):
    stack = Stack()
    with pytest.raises(TypeError):
        stack.push(n)


def test_push_index_error():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.peek()
        stack.min()
        stack.pop()
