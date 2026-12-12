"""Задание 22. Сравнение архитектур: локальная, клиент-серверная и облачная."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.evaluation import compare_architectures

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

print("=== Задание 22. Сравнение архитектур ===")
for row in compare_architectures():
    print(
        f"  • {row['architecture']}: масштаб={row['scalability']}, "
        f"CAPEX={row['capex']}, надежность={row['reliability']} -> {row['use_case']}"
    )
