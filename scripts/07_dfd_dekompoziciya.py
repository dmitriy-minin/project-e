"""Задание 7. DFD декомпозиция: процесс «Поставка лекарственных препаратов» (4 подпроцесса)."""

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
batch, steps = wh.receive_supply(
    storekeeper=st.users[3],
    supplier_id=1,
    medicine_id=4,
    series_number="SER-IN77",
    manufacture_date=date.today() - timedelta(days=5),
    expiry_date=date.today() + timedelta(days=300),
    quantity=25,
    purchase_price=1600.0,
    certificate_no="CERT-77",
)
print("=== Задание 7. Декомпозиция процесса «Поставка ЛП» ===")
for s in steps:
    print(f"  {s}")
