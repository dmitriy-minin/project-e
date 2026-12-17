"""Практическое задание 7.
Дано: линия [A, B, C, A, B, C], выпуск [500, 450, 600, 520, 480, 580],
брак [10, 18, 9, 13, 24, 12]. Рассчитайте процент брака по каждой линии,
постройте диаграмму и определите проблемную линию.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.DataFrame({
    "линия": ["A", "B", "C", "A", "B", "C"],
    "выпуск": [500, 450, 600, 520, 480, 580],
    "брак": [10, 18, 9, 13, 24, 12],
})

summary = df.groupby("линия", as_index=False).sum()
summary["процент_брака"] = (summary["брак"] / summary["выпуск"]) * 100

print("Сводка по производственным линиям:")
print(summary.round(2))

problem_line = summary.loc[summary["процент_брака"].idxmax()]
print(f"\nПроблемная линия: {problem_line['линия']} ({problem_line['процент_брака']:.2f}% брака)")

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "07_defect_rate_by_line.png"

plt.figure(figsize=(7, 4))
colors = ["crimson" if x == problem_line["линия"] else "steelblue" for x in summary["линия"]]
plt.bar(summary["линия"], summary["процент_брака"], color=colors)
plt.title("Процент брака по производственным линиям")
plt.xlabel("Линия")
plt.ylabel("Процент брака (%)")
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"Диаграмма сохранена: {out_path}")
