"""Практическое задание 20.
Загрузите набор Wine из Scikit-learn. Определите типы признаков,
выведите описательную статистику, проверьте пропуски и постройте 3 графика. Сделайте выводы.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine

wine = load_wine(as_frame=True)
df = wine.frame

print("Типы признаков:")
print(df.dtypes)
print("\nКоличество пропусков:", int(df.isna().sum().sum()))
print("\nОписательная статистика (первые 4 признака):")
print(df.iloc[:, :4].describe().round(2))

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "20_wine_eda_3plots.png"

fig, axes = plt.subplots(1, 3, figsize=(14, 4))
sns.histplot(df["alcohol"], kde=True, ax=axes[0], color="purple")
axes[0].set_title("Распределение alcohol")

sns.boxplot(x="target", y="proline", data=df, ax=axes[1])
axes[1].set_title("Proline по классам вин")

sns.scatterplot(x="flavanoids", y="color_intensity", hue="target", data=df, ax=axes[2])
axes[2].set_title("Flavanoids vs Color Intensity")

plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"\n3 графика EDA сохранены: {out_path}")
print("Вывод: все 13 признаков числовые (float64), пропуски отсутствуют,")
print("классы хорошо разделяются по уровню proline и flavanoids.")
