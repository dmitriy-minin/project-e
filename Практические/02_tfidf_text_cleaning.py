"""Практическое задание 2.
Для 5 коротких отзывов выполните очистку текста, удалите стоп-слова,
постройте TF-IDF-матрицу и определите наиболее значимые слова.
"""

import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

reviews = [
    "Очень хороший телефон, экран яркий и батарея держит долго!",
    "Ужасное качество сборки, экран быстро поцарапался и тормозит.",
    "Доставка быстрая, но упаковка была помята, товар хороший.",
    "Отличная камера и быстрый процессор, рекомендую этот телефон!",
    "Батарея слабая, зарядка греется, качество не очень.",
]

stop_words = {
    "и", "в", "на", "но", "не", "очень", "этот", "была", "было",
}


def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^а-яёa-z\s]", " ", text)
    tokens = [w for w in text.split() if w not in stop_words and len(w) > 2]
    return " ".join(tokens)


cleaned_reviews = [clean_text(r) for r in reviews]
print("Очищенные отзывы:")
for i, r in enumerate(cleaned_reviews, 1):
    print(f"{i}. {r}")

vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(cleaned_reviews)
feature_names = np.array(vectorizer.get_feature_names_out())

print("\nРазмер TF-IDF матрицы:", tfidf_matrix.shape)

mean_weights = np.asarray(tfidf_matrix.mean(axis=0)).ravel()
top_indices = mean_weights.argsort()[::-1][:5]

print("\nТоп-5 наиболее значимых слов по среднему TF-IDF:")
for idx in top_indices:
    print(f"  {feature_names[idx]}: {mean_weights[idx]:.4f}")
