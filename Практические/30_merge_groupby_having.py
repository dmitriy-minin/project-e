"""Практическое задание 30.
Даны таблицы students(id, name, group_id) и grades(student_id, score).
Объедините их в Pandas и выведите средний балл по группам только для групп со средним выше 75.
"""

import pandas as pd

students = pd.DataFrame({
    "id": [1, 2, 3, 4, 5, 6],
    "name": ["Али", "Дана", "Асет", "Мария", "Иван", "Елена"],
    "group_id": ["G1", "G1", "G2", "G2", "G3", "G3"],
})

grades = pd.DataFrame({
    "student_id": [1, 2, 3, 4, 5, 6],
    "score": [82, 88, 65, 70, 90, 78],
})

merged = pd.merge(students, grades, left_on="id", right_on="student_id", how="inner")
group_avg = merged.groupby("group_id")["score"].mean()
filtered_groups = group_avg[group_avg > 75]

print("Средний балл по всем группам:")
print(group_avg.round(2))

print("\nГруппы со средним баллом выше 75:")
print(filtered_groups.round(2))
