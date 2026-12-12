"""Задание 8. Учебный проект: модель ИС для учета товаров в медицинском магазине."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.medstore import run_medstore_demo

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

print("=== Задание 8. ИС «Медицинский магазин» ===")
print(" ", run_medstore_demo())
