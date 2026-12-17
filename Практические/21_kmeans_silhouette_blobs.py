"""Практическое задание 21.
Сгенерируйте данные функцией make_blobs, выполните K-Means для 2, 3 и 4 кластеров,
сравните результаты по коэффициенту силуэта и визуализируйте лучший вариант.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score

X, _ = make_blobs(n_samples=300, centers=3, cluster_std=0.8, random_state=42)

best_k = None
best_score = -1.0
best_labels = None

for k in (2, 3, 4):
    km = KMeans(n_clusters=k, n_init=10, random_state=42)
    labels = km.fit_predict(X)
    score = silhouette_score(X, labels)
    print(f"k = {k}: Silhouette Score = {score:.4f}")
    if score > best_score:
        best_score = score
        best_k = k
        best_labels = labels

print(f"\nЛучшее число кластеров: k = {best_k} (Silhouette = {best_score:.4f})")

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "21_kmeans_blobs.png"

plt.figure(figsize=(6, 4))
plt.scatter(X[:, 0], X[:, 1], c=best_labels, cmap="viridis", s=35)
plt.title(f"K-Means (лучший вариант: k = {best_k})")
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"График сохранен: {out_path}")
