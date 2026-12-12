"""Задание 12. Диаграмма деятельности: процесс возврата товара поставщику."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models import BatchStatus
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
wh.scan_and_quarantine_expired()
bad_batch = next(b for b in st.batches.values() if b.status == BatchStatus.QUARANTINE)
act = wh.return_batch_to_supplier(
    pharmacist=st.users[4],
    batch_id=bad_batch.id,
    supplier_id=1,
    reason="Истек срок годности при проверке",
    supplier_approved=True,
)
print("=== Задание 12. Возврат товара поставщику ===")
print(f"  Акт ТОРГ-2 #{act.id}: партия {bad_batch.series_number}, кол-во={act.quantity}")
print(f"  Результат: {act.resolution}")
