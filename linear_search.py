"""Домашнее задание: линейный поиск и сложность алгоритмов."""

import random
import timeit


def linear_search(lst, target):
    """Возвращает индекс первого вхождения target в lst или -1, если нет.

    Сложность: O(n) по времени, O(1) по памяти.
    """
    for i, item in enumerate(lst):
        if item == target:
            return i
    return -1


def main():
    # Задание 03: список из 100 случайных чисел и поиск
    random.seed(42)  # фиксированный seed — результаты воспроизводимы
    data = [random.randint(0, 999) for _ in range(100)]

    targets = [data[0], data[37], data[99], -1, 500]
    print("Список:", data)
    for t in targets:
        idx = linear_search(data, t)
        print(f"Ищем {t} -> индекс: {idx}")

    # Задание 04: сравнение времени для разных размеров
    sizes = [10, 100, 1000, 5000, 10000]
    for n in sizes:
        arr = list(range(n))
        rnd = random.Random(7)
        probes = [rnd.randrange(n) for _ in range(100)]
        t = min(timeit.repeat(
            lambda: [linear_search(arr, x) for x in probes],
            repeat=5, number=10)) / 10
        print(f"n={n:6}: {t*1e6:8.1f} мкс на 100 поисков")


if __name__ == "__main__":
    main()
