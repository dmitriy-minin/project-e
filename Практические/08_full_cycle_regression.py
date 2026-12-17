"""Практическое задание 8.
На наборе Diabetes (или California Housing) из Scikit-learn выполните полный цикл:
проверка данных, EDA, визуализация, построение регрессионной модели, оценка по MAE и R2, выводы.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

data = load_diabetes(as_frame=True)
df = data.frame

print("1. Проверка данных (форма и пропуски):")
print("Форма таблицы:", df.shape)
print("Количество пропусков:", int(df.isna().sum().sum()))

print("\n2. EDA (описательная статистика первых 4 признаков и цели):")
print(df[["age", "bmi", "bp", "s5", "target"]].describe().round(3))

X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42
)

model = Pipeline([
    ("scaler", StandardScaler()),
    ("reg", Ridge(alpha=1.0)),
])
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"\n3. Оценка модели Ridge на тестовой выборке: MAE = {mae:.2f}, R2 = {r2:.4f}")

plots_dir = Path(__file__).resolve().parent / "plots"
plots_dir.mkdir(exist_ok=True)
out_path = plots_dir / "08_diabetes_regression.png"

plt.figure(figsize=(6, 5))
plt.scatter(y_test, y_pred, alpha=0.7, color="teal")
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r", lw=2)
plt.title("Факт vs Прогноз (набор Diabetes)")
plt.xlabel("Фактические значения")
plt.ylabel("Прогноз модели")
plt.tight_layout()
plt.savefig(out_path)
plt.close()
print(f"График сохранен: {out_path}")

print("\n4. Выводы:")
print("Данные не содержат пропусков. Линейная модель с L2-регуляризацией объясняет около 45% дисперсии (R2),")
print("со средней абсолютной ошибкой около 43 единиц прогрессирования диабета.")
