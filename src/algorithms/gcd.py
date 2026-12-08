def gcd(a: int, b: int) -> int:
    """
    Вычисляет НОД итеративным алгоритмом Евклида.
    Args:
        a: Первое целое число.
        b: Второе целое число.
    Returns:
        Неотрицательный НОД. Для двух нулей возвращает 0.
    """
    if type(a) is not int or type(b) is not int:
        raise TypeError("Нужны целые числа")

    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def gcd_recursive(a: int, b: int) -> int:
    """
    Вычисляет НОД рекурсивным алгоритмом Евклида.
    Args:
        a: Первое целое число.
        b: Второе целое число.
    Returns:
        Неотрицательный НОД. Для двух нулей возвращает 0.
    """
    if type(a) is not int or type(b) is not int:
        raise TypeError("Нужны целые числа")

    if b == 0:
        return abs(a)
    return gcd_recursive(b, a % b)
