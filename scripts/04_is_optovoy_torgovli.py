"""Задание 4. Структура ИС оптовой торговли (поставщики, препараты, заказы, клиенты)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
print("=== Задание 4. Структура ИС оптовой торговли ===")
print(f"Поставщики ({len(st.suppliers)}): {[s.name for s in st.suppliers.values()]}")
print(f"Препараты ({len(st.medicines)}): {[m.trade_name for m in st.medicines.values()]}")
print(f"Клиенты ({len(st.clients)}): {[c.name for c in st.clients.values()]}")
print(f"Партии ({len(st.batches)}): {[b.series_number for b in st.batches.values()]}")
