"""Практическое задание 3.
Составьте 10 размеченных отзывов (положительные и отрицательные),
обучите классификатор на TF-IDF-признаках и проверьте его на 2 новых отзывах.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

train_reviews = [
    "Отличный товар, очень доволен покупкой и качеством",
    "Прекрасный сервис, быстрая доставка, рекомендую",
    "Все работает идеально, лучшая цена и качество",
    "Замечательный магазин, вежливый курьер, супер",
    "Очень качественная сборка, приятный дизайн, браво",
    "Ужасный товар, сломался на второй день, разочарован",
    "Плохое качество, деньги на ветер, не рекомендую",
    "Очень медленная доставка, грубый персонал, отвратительно",
    "Брак и царапины, сервис ужасный, возврат денег",
    "Товар не работает, полный провал и негатив",
]
train_labels = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]  # 1 = положительный, 0 = отрицательный

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression(random_state=42)),
])

model.fit(train_reviews, train_labels)

new_reviews = [
    "Отличное качество, быстрая доставка, очень доволен",
    "Ужасный сервис, товар сломался, полный провал",
]

preds = model.predict(new_reviews)
probs = model.predict_proba(new_reviews)

for review, pred, prob in zip(new_reviews, preds, probs):
    sentiment = "Положительный" if pred == 1 else "Отрицательный"
    print(f"Отзыв: «{review}»")
    print(f"Прогноз: {sentiment} (вероятность положит.: {prob[1]:.3f})\n")
