"""Практическое задание 11.
Создайте массив NumPy размером 5x4 из случайных целых чисел от 1 до 100.
Найдите средние по столбцам, максимум в каждой строке и отсортируйте строки по первому столбцу.
"""

import numpy as np

rng = np.random.default_rng(42)
arr = rng.integers(1, 101, size=(5, 4))

print("Исходный массив 5x4:")
print(arr)

col_means = arr.mean(axis=0)
row_maxes = arr.max(axis=1)
sorted_arr = arr[arr[:, 0].argsort()]

print("\nСреднее по столбцам:", np.round(col_means, 2))
print("Максимум в каждой строке:", row_maxes)
print("\nМассив, отсортированный по первому столбцу:")
print(sorted_arr)
