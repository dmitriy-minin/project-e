"""Практическое задание 26.
Дано: часы подготовки [2, 4, 6, 8, 10], балл [50, 60, 65, 80, 90].
Рассчитайте коэффициенты Пирсона и Спирмена, постройте диаграмму рассеяния и сделайте вывод.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import pearsonr, spearmanr

hours = [2, 4, 6, 8, 10]
scores = [50, 60, 65, 80, 90]

r_pearson, p_pearson = pearsonr(hours, scores)
r_spearman, p_spearman = spearmanr(hours, scores)

print(f"Коэффициент Пирсона:  r = {r_pearson:.4f} (p-value = {p_pearson:.5f})")
print(f"Коэффициент Спирмена: rho = {r_spearman:.4f} (p-value = {p_spearman:.5f})")
print("Вывод: наблюдается очень сильная положительная линейная и монотонная связь")
print("между количеством часов подготовки и экзаменационным баллом.")

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "26_hours_vs_score_scatter.png"

plt.figure(figsize=(6, 4))
plt.scatter(hours, scores, color="navy", s=60)
plt.title("Зависимость балла от часов подготовки")
plt.xlabel("Часы подготовки")
plt.ylabel("Балл")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"График сохранен: {out_path}")
