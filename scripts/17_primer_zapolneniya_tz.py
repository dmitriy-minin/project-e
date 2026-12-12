"""Задание 17. Пример заполнения ТЗ: система учета сроков годности препаратов."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
quarantined = wh.scan_and_quarantine_expired()
print("=== Задание 17. Контроль сроков годности («Светофор») ===")
print(f"  Переведено в карантин: {len(quarantined)} партия(и)")
for row in wh.get_expiry_report():
    print(f"  • {row['medicine']} [{row['series']}]: {row['indicator']} | статус={row['status']}")
