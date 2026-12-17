"""Практическое задание 19.
Дана таблица: цвет [красный, синий, зеленый, синий], размер [S, M, L, M],
цена [100, 150, 200, 160]. Выполните кодирование категориальных признаков
и масштабирование цены.
"""

import pandas as pd
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

df = pd.DataFrame({
    "цвет": ["красный", "синий", "зеленый", "синий"],
    "размер": ["S", "M", "L", "M"],
    "цена": [100, 150, 200, 160],
})

# Порядковое кодирование размера (S < M < L)
ord_enc = OrdinalEncoder(categories=[["S", "M", "L"]])
df["размер_код"] = ord_enc.fit_transform(df[["размер"]]).astype(int)

# One-Hot Encoding для номинального признака цвет
ohe = OneHotEncoder(sparse_output=False)
color_encoded = ohe.fit_transform(df[["цвет"]])
color_cols = ohe.get_feature_names_out(["цвет"])
color_df = pd.DataFrame(color_encoded, columns=color_cols)

# Стандартизация цены
scaler = StandardScaler()
df["цена_scaled"] = scaler.fit_transform(df[["цена"]]).round(4)

result = pd.concat([df, color_df], axis=1)
print("Результат кодирования и масштабирования:")
print(result)
