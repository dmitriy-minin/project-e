"""Задание 3. Классификация ИС аптечного склада."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

print("=== Задание 3. Классификация ИС «Аптечный склад» ===")
for criterion, value in WarehouseService.classify_is().items():
    print(f"  • {criterion}: {value}")
