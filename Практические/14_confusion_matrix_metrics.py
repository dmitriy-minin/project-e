"""Практическое задание 14.
Для матрицы ошибок TP = 40, FP = 10, FN = 20, TN = 130
вычислите Accuracy, Precision, Recall и F1-score. Интерпретируйте результаты.
"""

TP = 40
FP = 10
FN = 20
TN = 130

accuracy = (TP + TN) / (TP + TN + FP + FN)
precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall)

print(f"Accuracy  = {accuracy:.4f} ({accuracy * 100:.1f}%)")
print(f"Precision = {precision:.4f} ({precision * 100:.1f}%)")
print(f"Recall    = {recall:.4f} ({recall * 100:.1f}%)")
print(f"F1-score  = {f1:.4f} ({f1 * 100:.1f}%)")

print("\nИнтерпретация:")
print("1. Модель верно классифицирует 85% всех объектов (Accuracy = 0.85).")
print("2. Из всех объектов, предсказанных как положительные, 80% действительно положительны (Precision = 0.80).")
print("3. Модель находит 66.7% реальных положительных объектов, пропуская треть случаев (FN = 20).")
print("4. F1-score (0.7273) показывает сбалансированное качество между точностью и полнотой.")
