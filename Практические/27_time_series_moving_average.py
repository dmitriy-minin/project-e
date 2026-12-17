"""Практическое задание 27.
Сгенерируйте ежедневные продажи за 90 дней с трендом и недельной сезонностью.
Постройте график и скользящее среднее с окном 7 дней, объясните результат.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
days = np.arange(90)
trend = 100 + 0.8 * days
seasonality = 20 * np.sin(2 * np.pi * days / 7)
noise = rng.normal(0, 5, size=90)
sales = trend + seasonality + noise

dates = pd.date_range("2026-01-01", periods=90, freq="D")
ts = pd.DataFrame({"date": dates, "sales": sales})
ts["rolling_7d"] = ts["sales"].rolling(window=7).mean()

print("Первые 10 дней ряда и скользящего среднего:")
print(ts.head(10).round(2))

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "27_time_series_rolling_mean.png"

plt.figure(figsize=(10, 4))
plt.plot(ts["date"], ts["sales"], label="Ежедневные продажи", alpha=0.6)
plt.plot(ts["date"], ts["rolling_7d"], label="Скользящее среднее (7 дней)", color="red", lw=2)
plt.title("Временной ряд продаж за 90 дней и 7-дневное скользящее среднее")
plt.xlabel("Дата")
plt.ylabel("Продажи")
plt.legend()
plt.tight_layout()
plt.savefig(out_path)
plt.close()

print(f"\nГрафик сохранен: {out_path}")
print("Объяснение: 7-дневное скользящее среднее сглаживает недельные сезонные колебания и шум,")
print("наглядно выделяя восходящий тренд продаж.")
