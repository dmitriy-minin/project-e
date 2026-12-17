"""Практическое задание 29.
Сгенерируйте 200 нормальных наблюдений и 10 аномальных.
Найдите аномалии с помощью Isolation Forest и визуализируйте их.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import IsolationForest

rng = np.random.default_rng(42)
X_normal = rng.normal(loc=0.0, scale=1.0, size=(200, 2))
X_anomalies = rng.uniform(low=-6.0, high=6.0, size=(10, 2))
X = np.vstack([X_normal, X_anomalies])

iso = IsolationForest(contamination=10 / 210, random_state=42)
preds = iso.fit_predict(X)  # 1 = норма, -1 = аномалия

n_found = int((preds == -1).sum())
print(f"Всего наблюдений: {len(X)}")
print(f"Обнаружено аномалий алгоритмом Isolation Forest: {n_found}")

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "29_isolation_forest_anomalies.png"

plt.figure(figsize=(6, 5))
plt.scatter(X[preds == 1, 0], X[preds == 1, 1], c="steelblue", label="Норма", s=30)
plt.scatter(X[preds == -1, 0], X[preds == -1, 1], c="red", label="Аномалия", s=60, marker="x")
plt.title("Поиск аномалий с помощью Isolation Forest")
plt.legend()
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"График сохранен: {out_path}")
