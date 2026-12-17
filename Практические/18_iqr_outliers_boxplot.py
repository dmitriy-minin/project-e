"""Практическое задание 18.
Для значений [12, 14, 13, 15, 14, 13, 58, 12, 15] найдите выбросы методом IQR
и постройте boxplot до и после их удаления.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

s = pd.Series([12, 14, 13, 15, 14, 13, 58, 12, 15])

q1 = s.quantile(0.25)
q3 = s.quantile(0.75)
iqr = q3 - q1
lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = s[(s < lower) | (s > upper)]
cleaned = s[(s >= lower) & (s <= upper)]

print(f"Q1 = {q1}, Q3 = {q3}, IQR = {iqr}")
print(f"Допустимый интервал: [{lower:.2f}; {upper:.2f}]")
print("Найденные выбросы:", outliers.tolist())
print("Данные после удаления выбросов:", cleaned.tolist())

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "18_iqr_boxplot.png"

fig, axes = plt.subplots(1, 2, figsize=(8, 4))
axes[0].boxplot(s)
axes[0].set_title("До удаления выбросов")
axes[1].boxplot(cleaned)
axes[1].set_title("После удаления выбросов")
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"График сохранен: {out_path}")
