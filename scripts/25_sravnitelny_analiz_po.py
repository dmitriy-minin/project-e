"""Задание 25. Сравнительный анализ двух программных продуктов («1С:УТ» и «МойСклад»)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.evaluation import compare_software_products

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

print("=== Задание 25. Сравнительный анализ ПП ===")
for p in compare_software_products():
    print(
        f"  • {p['name']}: Функц={p['functionality']}, Над={p['reliability']}, "
        f"Цена={p['cost_tco']}, Удоб={p['usability']} => Итог={p['total_score']} ({p['verdict']})"
    )
