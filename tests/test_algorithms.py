import pytest

from algorithms.gcd import gcd, gcd_recursive
from algorithms.generators import make_numbers
from algorithms.sorts import insertion_sort, merge_sort


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
@pytest.mark.parametrize("numbers", [[], [8], [1, 2, 3], [3, 2, 1], [2, 1, 2], [-3, 0, -5]])
def test_sort(sort, numbers: list[int]) -> None:
    """
    Проверяет порядок чисел и сохранность исходного списка.
    Args:
        sort: Проверяемая функция сортировки.
        numbers: Входной список целых чисел.
    Returns:
        None
    """
    data = numbers.copy()

    result = sort(data)

    assert result == sorted(numbers)
    assert data == numbers
    assert result is not data


@pytest.mark.parametrize("sort", [insertion_sort, merge_sort])
def test_invalid_numbers(sort) -> None:
    """
    Проверяет, что сортировка отклоняет список со строкой.
    Args:
        sort: Проверяемая функция сортировки.
    Returns:
        None
    """
    with pytest.raises(TypeError):
        sort([1, "2"])


@pytest.mark.parametrize("find_gcd", [gcd, gcd_recursive])
@pytest.mark.parametrize("a,b,result", [(54, 24, 6), (54, -24, 6), (-54, 0, 54), (0, 0, 0)])
def test_gcd(find_gcd, a: int, b: int, result: int) -> None:
    """
    Сравнивает вычисленный НОД с ожидаемым значением.
    Args:
        find_gcd: Проверяемая функция НОД.
        a: Первое целое число.
        b: Второе целое число.
        result: Ожидаемый НОД.
    Returns:
        None
    """
    assert find_gcd(a, b) == result


@pytest.mark.parametrize("find_gcd", [gcd, gcd_recursive])
def test_invalid_gcd(find_gcd) -> None:
    """
    Проверяет, что функция НОД отклоняет строковый аргумент.
    Args:
        find_gcd: Проверяемая функция НОД.
    Returns:
        None
    """
    with pytest.raises(TypeError):
        find_gcd("54", 24)


@pytest.mark.parametrize("kind", ["random", "sorted", "reverse", "almost_sorted", "duplicates"])
def test_generators(kind: str) -> None:
    """
    Проверяет длину набора и повторяемость при одинаковом seed.
    Args:
        kind: Проверяемый вид набора.
    Returns:
        None
    """
    numbers = make_numbers(100, kind, seed=27)

    assert len(numbers) == 100
    assert numbers == make_numbers(100, kind, seed=27)
    assert make_numbers(0, kind, seed=27) == []
