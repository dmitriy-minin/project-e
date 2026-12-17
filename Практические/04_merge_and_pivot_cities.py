"""Практическое задание 4.
Даны таблицы клиентов (id, город) и заказов (client_id, сумма).
Объедините их и постройте сводную таблицу общей и средней суммы заказов по городам.
"""

import pandas as pd

clients = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "город": ["Алматы", "Астана", "Алматы", "Шымкент", "Астана"],
})

orders = pd.DataFrame({
    "client_id": [1, 1, 2, 3, 4, 5, 2],
    "сумма": [15000, 22000, 18000, 9500, 12000, 31000, 14000],
})

merged = pd.merge(clients, orders, left_on="id", right_on="client_id", how="inner")
print("Объединенная таблица:")
print(merged)

pivot = pd.pivot_table(
    merged,
    index="город",
    values="сумма",
    aggfunc=["sum", "mean", "count"],
)
pivot.columns = ["Общая_сумма", "Средняя_сумма", "Количество_заказов"]
print("\nСводная таблица по городам:")
print(pivot.round(2))
