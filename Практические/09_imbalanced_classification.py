"""Практическое задание 9.
На несбалансированных данных (make_classification, 95% и 5%) обучите логистическую регрессию
и Random Forest. Составьте таблицу Accuracy, Precision, Recall, F1 и ROC-AUC и обоснуйте выбор модели.
"""

import pandas as pd
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

X, y = make_classification(
    n_samples=2000,
    n_features=15,
    n_informative=8,
    weights=[0.95, 0.05],
    random_state=42,
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

models = {
    "LogisticRegression": Pipeline([
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(class_weight="balanced", random_state=42)),
    ]),
    "RandomForest": RandomForestClassifier(
        n_estimators=200, class_weight="balanced", random_state=42
    ),
}

rows = []
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]
    rows.append({
        "Модель": name,
        "Accuracy": round(accuracy_score(y_test, preds), 4),
        "Precision": round(precision_score(y_test, preds, zero_division=0), 4),
        "Recall": round(recall_score(y_test, preds), 4),
        "F1": round(f1_score(y_test, preds), 4),
        "ROC-AUC": round(roc_auc_score(y_test, probs), 4),
    })

results_df = pd.DataFrame(rows)
print("Сравнение моделей на несбалансированных данных (95% / 5%):")
print(results_df.to_string(index=False))

best_model = results_df.loc[results_df["F1"].idxmax(), "Модель"]
print(f"\nОбоснование выбора: при дисбалансе классов ориентируемся на F1 и ROC-AUC, а не Accuracy.")
print(f"Рекомендуемая модель: {best_model}.")
