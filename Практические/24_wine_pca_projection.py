"""Практическое задание 24.
Стандартизируйте набор Wine, выполните PCA с двумя компонентами,
выведите долю объясненной дисперсии и постройте двумерную проекцию.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

wine = load_wine()
X_scaled = StandardScaler().fit_transform(wine.data)

pca = PCA(n_components=2, random_state=42)
X_pca = pca.fit_transform(X_scaled)

ratios = pca.explained_variance_ratio_
print(f"Доля объясненной дисперсии PC1: {ratios[0]:.4f}")
print(f"Доля объясненной дисперсии PC2: {ratios[1]:.4f}")
print(f"Суммарная объясненная дисперсия (2 компоненты): {ratios.sum():.4f}")

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "24_wine_pca_2d.png"

plt.figure(figsize=(7, 5))
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=wine.target, cmap="Set1", s=40, alpha=0.85)
plt.title("PCA-проекция набора Wine (2 главные компоненты)")
plt.xlabel(f"PC1 ({ratios[0] * 100:.1f}% дисперсии)")
plt.ylabel(f"PC2 ({ratios[1] * 100:.1f}% дисперсии)")
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"График сохранен: {out_path}")
