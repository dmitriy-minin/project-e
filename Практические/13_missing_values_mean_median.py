"""Практическое задание 13.
Дан столбец значений [10, 12, NaN, 15, NaN, 11, 90].
Определите процент пропусков, заполните их средним и медианой,
сравните результаты и объясните различие.
"""

import numpy as np
import pandas as pd

s = pd.Series([10, 12, np.nan, 15, np.nan, 11, 90], name="values")

missing_pct = s.isna().mean() * 100
mean_val = s.mean()
median_val = s.median()

s_mean = s.fillna(mean_val)
s_median = s.fillna(median_val)

print(f"Процент пропусков: {missing_pct:.2f}%")
print(f"Среднее значение (без пропусков): {mean_val:.2f}")
print(f"Медиана (без пропусков): {median_val:.2f}")

comparison = pd.DataFrame({
    "Исходный": s,
    "Заполнено_средним": s_mean.round(2),
    "Заполнено_медианой": s_median.round(2),
})
print("\nСравнение заполнения:")
print(comparison)

print("\nОбъяснение различия:")
print("Выброс 90 сильно завышает среднее (27.60), поэтому заполнение средним искажает типичный уровень данных.")
print("Медиана (12.00) устойчива к выбросу 90 и лучше отражает центр основной массы значений (10..15).")
