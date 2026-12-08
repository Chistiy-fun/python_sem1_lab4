class Stack[T]:
    def __init__(self) -> None:
        """
        Создаёт пустой стек.
        Args:
            None
        Returns:
            None
        """
        self.items: list[T] = []

    def push(self, item: T) -> None:
        """
        Добавляет элемент на вершину стека.
        Args:
            item: Элемент для добавления.
        Returns:
            None
        """
        self.items.append(item)

    def pop(self) -> T:
        """
        Снимает верхний элемент. Для пустого стека вызывает IndexError.
        Args:
            None
        Returns:
            Снятый элемент.
        """
        if not self.items:
            raise IndexError("Стек пуст")
        return self.items.pop()

    def peek(self) -> T:
        """
        Читает верхний элемент. Для пустого стека вызывает IndexError.
        Args:
            None
        Returns:
            Верхний элемент, который остаётся в стеке.
        """
        if not self.items:
            raise IndexError("Стек пуст")
        return self.items[-1]

    def __len__(self) -> int:
        """
        Определяет размер стека.
        Args:
            None
        Returns:
            Количество элементов в стеке.
        """
        return len(self.items)

    def __bool__(self) -> bool:
        """
        Проверяет, есть ли элементы в стеке.
        Args:
            None
        Returns:
            True для непустого стека, иначе False.
        """
        return bool(self.items)
