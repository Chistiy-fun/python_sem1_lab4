from typing import Annotated

import typer

from algorithms.benchmark import main as run_benchmark
from algorithms.gcd import gcd, gcd_recursive
from algorithms.sorts import insertion_sort, merge_sort


app = typer.Typer(no_args_is_help=True)


@app.callback(help="Алгоритмический мини-пакет")
def main() -> None:
    """
    Объединяет команды алгоритмического мини-пакета.
    Args:
        None
    Returns:
        None
    """
    pass


@app.command(help="Вычисляет НОД двумя способами")
def nod(
        a: Annotated[int, typer.Argument(help="Первое число")],
        b: Annotated[int, typer.Argument(help="Второе число")]
) -> None:
    """
    Выводит НОД, вычисленный двумя способами.
    Args:
        a: Первое целое число.
        b: Второе целое число.
    Returns:
        None
    """
    typer.echo(f"Итеративно: {gcd(a, b)}")
    typer.echo(f"Рекурсивно: {gcd_recursive(a, b)}")


@app.command(help="Сортирует числа")
def sort(
        numbers: Annotated[list[int], typer.Argument(help="Целые числа")],
        merge: Annotated[bool, typer.Option(help="Сортировка слиянием")] = False
) -> None:
    """
    Выводит числа в порядке возрастания.
    Args:
        numbers: Целые числа для сортировки.
        merge: Использовать сортировку слиянием. По умолчанию используется сортировка вставками.
    Returns:
        None
    """
    method = merge_sort if merge else insertion_sort
    typer.echo(method(numbers))


@app.command(help="Сравнивает время работы сортировок")
def benchmark() -> None:
    """
    Записывает результаты замеров в benchmark.csv.
    Args:
        None
    Returns:
        None
    """
    run_benchmark()


if __name__ == "__main__":
    app()
