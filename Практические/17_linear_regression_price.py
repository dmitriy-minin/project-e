"""Практическое задание 17.
Дано: площадь [30, 45, 60, 75, 90], цена [15, 22, 31, 37, 45].
Постройте линейную регрессию, выведите коэффициенты и спрогнозируйте цену для площади 70.
"""

import numpy as np
from sklearn.linear_model import LinearRegression

area = np.array([30, 45, 60, 75, 90]).reshape(-1, 1)
price = np.array([15, 22, 31, 37, 45])

model = LinearRegression()
model.fit(area, price)

pred_70 = model.predict(np.array([[70]]))[0]

print(f"Угловой коэффициент (w1): {model.coef_[0]:.4f}")
print(f"Свободный член (w0): {model.intercept_:.4f}")
print(f"Прогноз цены для площади 70: {pred_70:.2f}")
