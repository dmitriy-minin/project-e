"""Практическое задание 15.
Загрузите набор данных Iris из Scikit-learn, разделите его на обучающую
и тестовую выборки, постройте дерево решений и рассчитайте Accuracy.
"""

from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.25, random_state=42, stratify=iris.target
)

tree = DecisionTreeClassifier(max_depth=3, random_state=42)
tree.fit(X_train, y_train)
y_pred = tree.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print(f"Accuracy дерева решений (max_depth=3) на тестовой выборке Iris: {acc:.4f}")
