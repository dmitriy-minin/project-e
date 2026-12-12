"""Задание 9. Объектный анализ: классы, атрибуты, методы и связи ИС аптечного склада."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models import Batch, Client, ClientOrder, Medicine, Supplier, User

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

print("=== Задание 9. Объектный анализ ===")
for cls in (User, Medicine, Batch, Supplier, Client, ClientOrder):
    fields = list(cls.__dataclass_fields__.keys())
    print(f"  Класс {cls.__name__}: атрибуты={fields}")
