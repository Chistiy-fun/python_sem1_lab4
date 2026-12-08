from random import Random


def make_numbers(size: int, kind: str, seed: int | None = None) -> list[int]:
    """
    Создаёт набор целых чисел заданного вида.
    Args:
        size: Неотрицательное количество чисел.
        kind: Вид набора random, sorted, reverse, almost_sorted или duplicates.
        seed: Начальное значение генератора для повторяемости случайных наборов.
    Returns:
        Список из size целых чисел.
    """
    if size < 0:
        raise ValueError("Размер должен быть неотрицательным")

    random = Random(seed)
    match kind:
        case "random":
            return [random.randint(-size, size) for _ in range(size)]
        case "sorted":
            return list(range(size))
        case "reverse":
            return list(range(size - 1, -1, -1))
        case "almost_sorted":
            numbers = list(range(size))
            if size > 1:
                for _ in range(max(1, size // 100)):
                    i = random.randrange(size - 1)
                    numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
            return numbers
        case "duplicates":
            return [random.randint(0, 4) for _ in range(size)]
        case _:
            raise ValueError("Неизвестный вид набора")
