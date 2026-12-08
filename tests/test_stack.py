import pytest

from algorithms.stack import Stack


def test_stack() -> None:
    """
    Проверяет порядок извлечения, размер и состояние стека.
    Args:
        None
    Returns:
        None
    """
    stack = Stack[int]()
    assert not stack

    stack.push(1)
    stack.push(2)
    assert stack
    assert stack.peek() == 2
    assert len(stack) == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert not stack


def test_empty_stack() -> None:
    """
    Проверяет ошибки чтения и извлечения из пустого стека.
    Args:
        None
    Returns:
        None
    """
    stack = Stack[int]()

    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()
