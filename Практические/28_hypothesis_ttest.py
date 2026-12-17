"""Практическое задание 28.
Даны результаты двух групп: A = [72, 75, 78, 70, 74, 77], B = [80, 82, 79, 85, 81, 78].
Сформулируйте гипотезу, проведите t-тест и сделайте вывод при уровне значимости 0.05.
"""

import numpy as np
from scipy.stats import ttest_ind

group_a = np.array([72, 75, 78, 70, 74, 77])
group_b = np.array([80, 82, 79, 85, 81, 78])

alpha = 0.05
t_stat, p_val = ttest_ind(group_a, group_b, equal_var=True)

print("H0 (нулевая гипотеза): средние результаты групп A и B равны.")
print("H1 (альтернативная гипотеза): средние результаты групп A и B различаются.")
print(f"\nСреднее A = {group_a.mean():.2f}, Среднее B = {group_b.mean():.2f}")
print(f"t-статистика = {t_stat:.4f}, p-value = {p_val:.5f}")

if p_val < alpha:
    print(f"Вывод: p-value < {alpha}, отвергаем H0. Различие между группами статистически значимо.")
else:
    print(f"Вывод: p-value >= {alpha}, нет оснований отвергнуть H0.")
