"""Задание 24. Методика оценки программного продукта."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.evaluation import SoftwareScore

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

sample = SoftwareScore("АИС «ФармСклад»", functionality=9.2, reliability=9.0, cost_tco=8.0, usability=8.5)
print("=== Задание 24. Методика оценки программного продукта ===")
print("  Веса: Функциональность=0.35, Надежность=0.25, Стоимость=0.25, Удобство=0.15")
print(f"  Оценка «{sample.name}»: {sample.total_weighted_score()} / 10 -> {sample.verdict()}")
