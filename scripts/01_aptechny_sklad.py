"""Задание 1. Аптечный склад: приложения, пользователи и компоненты ИС."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
print("=== Задание 1. Приложения, пользователи и компоненты ИС «Аптечный склад» ===")
print("Приложения: 1) ERP-учет, 2) WMS/ТСД, 3) B2B-портал, 4) BI-аналитика, 5) Интеграционный шлюз")
print("Пользователи:")
for u in st.users.values():
    print(f"  - {u.full_name} ({u.role.value}), склад: {u.warehouse_code}")
print(f"Компоненты данных: препаратов={len(st.medicines)}, ячеек={len(st.cells)}, партий={len(st.batches)}")
