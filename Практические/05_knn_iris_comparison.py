"""Практическое задание 5.
Обучите метод k ближайших соседей на наборе Iris из Scikit-learn при k = 3, 5 и 7.
Сравните точность и постройте матрицу ошибок для лучшей модели.
"""

from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.3, random_state=42, stratify=iris.target
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

best_k = None
best_acc = -1.0
best_preds = None

for k in (3, 5, 7):
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_scaled, y_train)
    preds = knn.predict(X_test_scaled)
    acc = accuracy_score(y_test, preds)
    print(f"k = {k}: Accuracy = {acc:.4f}")
    if acc > best_acc:
        best_acc = acc
        best_k = k
        best_preds = preds

print(f"\nЛучшая модель: k = {best_k} (Accuracy = {best_acc:.4f})")
print("Матрица ошибок:")
print(confusion_matrix(y_test, best_preds))
