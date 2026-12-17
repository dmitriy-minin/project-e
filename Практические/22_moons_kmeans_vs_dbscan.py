"""Практическое задание 22.
Сгенерируйте данные функцией make_moons, выполните кластеризацию методами
K-Means и DBSCAN, визуализируйте и сравните результаты.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN, KMeans
from sklearn.datasets import make_moons
from sklearn.metrics import silhouette_score

X, _ = make_moons(n_samples=300, noise=0.06, random_state=42)

km_labels = KMeans(n_clusters=2, n_init=10, random_state=42).fit_predict(X)
db_labels = DBSCAN(eps=0.2, min_samples=5).fit_predict(X)

print(f"K-Means Silhouette: {silhouette_score(X, km_labels):.4f}")
print(f"DBSCAN Silhouette:  {silhouette_score(X, db_labels):.4f}")
print("Сравнение: K-Means делит полумесяцы линейно и ошибается на изогнутых краях,")
print("а DBSCAN корректно выделяет два невыпуклых кластера по плотности.")

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "22_moons_kmeans_vs_dbscan.png"

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].scatter(X[:, 0], X[:, 1], c=km_labels, cmap="coolwarm", s=30)
axes[0].set_title("K-Means (2 кластера)")
axes[1].scatter(X[:, 0], X[:, 1], c=db_labels, cmap="coolwarm", s=30)
axes[1].set_title("DBSCAN (плотностная кластеризация)")
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"График сохранен: {out_path}")
