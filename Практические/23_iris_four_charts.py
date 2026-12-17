"""Практическое задание 23.
Для набора Iris постройте гистограмму, диаграмму рассеяния, boxplot и тепловую карту.
Объясните назначение каждого графика.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

iris = load_iris(as_frame=True)
df = iris.frame

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "23_iris_4_visualizations.png"

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

sns.histplot(df["petal length (cm)"], kde=True, ax=axes[0, 0], color="teal")
axes[0, 0].set_title("1. Гистограмма: распределение длины лепестка")

sns.scatterplot(
    x="petal length (cm)", y="petal width (cm)", hue="target", data=df, ax=axes[0, 1]
)
axes[0, 1].set_title("2. Диаграмма рассеяния: связь длины и ширины лепестка")

sns.boxplot(x="target", y="sepal length (cm)", data=df, ax=axes[1, 0])
axes[1, 0].set_title("3. Boxplot: разброс длины чашелистика по видам")

corr = df.drop(columns=["target"]).corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=axes[1, 1])
axes[1, 1].set_title("4. Тепловая карта: корреляции признаков")

plt.tight_layout()
plt.savefig(out_path)
plt.close()

print(f"4 графика сохранены: {out_path}")
print("Назначение графиков:")
print("1. Гистограмма показывает форму распределения и пики одного признака.")
print("2. Диаграмма рассеяния показывает связь двух признаков и разделимость классов.")
print("3. Boxplot сравнивает медианы, квартили и выбросы между группами.")
print("4. Тепловая карта отображает силу корреляций между всеми числовыми признаками.")
