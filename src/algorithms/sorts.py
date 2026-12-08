def check_numbers(numbers: list[int]) -> None:
    """
    Проверяет, что передан список целых чисел. При неверном типе вызывает TypeError.
    Args:
        numbers: Список для проверки.
    Returns:
        None
    """
    if not isinstance(numbers, list) or any(type(number) is not int for number in numbers):
        raise TypeError("Нужен список целых чисел")


def insertion_sort(numbers: list[int]) -> list[int]:
    """
    Сортирует числа вставками по возрастанию.
    Args:
        numbers: Список целых чисел.
    Returns:
        Новый отсортированный список.
    """
    check_numbers(numbers)
    result = numbers.copy()

    for i in range(1, len(result)):
        number = result[i]
        j = i - 1
        while j >= 0 and result[j] > number:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = number
    return result


def merge_sort(numbers: list[int]) -> list[int]:
    """
    Сортирует числа слиянием по возрастанию.
    Args:
        numbers: Список целых чисел.
    Returns:
        Новый отсортированный список.
    """
    check_numbers(numbers)
    return merge_parts(numbers)


def merge_parts(numbers: list[int]) -> list[int]:
    """
    Рекурсивно сортирует половины списка и сливает их.
    Args:
        numbers: Список целых чисел для сортировки.
    Returns:
        Новый список чисел в порядке возрастания.
    """
    if len(numbers) < 2:
        return numbers.copy()

    middle = len(numbers) // 2
    left = merge_parts(numbers[:middle])
    right = merge_parts(numbers[middle:])
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result
