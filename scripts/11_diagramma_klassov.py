"""Задание 11. Диаграмма классов системы учета лекарственных препаратов."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models import Batch, Client, ClientOrder, Medicine, OrderItem, Supplier, WarehouseCell

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

print("=== Задание 11. Структура классов учета ЛП ===")
for cls in (Medicine, Batch, WarehouseCell, Supplier, Client, ClientOrder, OrderItem):
    methods = [m for m in dir(cls) if not m.startswith("_") and callable(getattr(cls, m))]
    print(f"  {cls.__name__}: поля={len(cls.__dataclass_fields__)}, методы={methods}")
