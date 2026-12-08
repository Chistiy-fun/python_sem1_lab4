from csv import writer
from statistics import median
from time import perf_counter

from algorithms.generators import make_numbers
from algorithms.sorts import insertion_sort, merge_sort


def main() -> None:
    """
    Сравнивает время работы сортировок и записывает медианы в benchmark.csv.
    Args:
        None
    Returns:
        None
    """
    with open("benchmark.csv", "w", encoding="utf-8", newline="") as file:
        table = writer(file)
        table.writerow(["size", "kind", "sort", "repeats", "median_seconds"])

        for size in (100, 1_000, 10_000):
            for kind in ("random", "sorted", "reverse", "almost_sorted", "duplicates"):
                numbers = make_numbers(size, kind, seed=27)
                for sort in (insertion_sort, merge_sort):
                    times = []
                    for _ in range(5):
                        data = numbers.copy()
                        start = perf_counter()
                        sort(data)
                        times.append(perf_counter() - start)

                    table.writerow([size, kind, sort.__name__, len(times), f"{median(times):.9f}"])

    print("Результаты записаны в benchmark.csv")


if __name__ == "__main__":
    main()
