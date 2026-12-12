"""Задание 21. Трехуровневая архитектура (UI, бизнес-логика, база данных SQLite)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import SQLiteStorage, seed_demo_storage

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
db = SQLiteStorage(":memory:")
for m in st.medicines.values():
    db.save_medicine(m)
for b in st.batches.values():
    db.save_batch(b)

rows = db.get_available_batches_fefo(1)
print("=== Задание 21. Трехуровневая архитектура ===")
print("  1. Представление (UI): CLI / Web / ТСД")
print("  2. Бизнес-логика: WarehouseService")
print(f"  3. База данных (SQLite): сохранено препаратов={len(st.medicines)}, FEFO-партий по ID=1: {len(rows)}")
db.close()
