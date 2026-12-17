"""Практическое задание 12.
Дана таблица: отдел [A, B, A, C, B, A], зарплата [300, 420, 350, 500, 390, 310].
Сгруппируйте данные по отделам, рассчитайте среднее, сумму и количество,
постройте столбчатую диаграмму.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "отдел": ["A", "B", "A", "C", "B", "A"],
    "зарплата": [300, 420, 350, 500, 390, 310],
})

grouped = df.groupby("отдел")["зарплата"].agg(["mean", "sum", "count"])
grouped.columns = ["Средняя_зарплата", "Сумма_зарплат", "Количество"]
print("Статистика по отделам:")
print(grouped.round(2))

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "12_salary_by_department.png"

plt.figure(figsize=(6, 4))
plt.bar(grouped.index, grouped["Средняя_зарплата"], color="cornflowerblue")
plt.title("Средняя зарплата по отделам")
plt.xlabel("Отдел")
plt.ylabel("Средняя зарплата")
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"Диаграмма сохранена: {out_path}")
