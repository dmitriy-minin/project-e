"""Задание 6. DFD верхнего уровня: процесс «Оформление заказа клиента»."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
print("=== Задание 6. DFD «Оформление заказа клиента» ===")
print("  1. Прием и проверка клиента (лицензия, лимит) -> OK")
order = wh.create_order_fefo(st.users[2], client_id=1, requested_items=[(1, 50)])
print("  2. Проверка остатков и резерв по FEFO -> OK")
print(f"  3. Оформление заказа: {order.order_number}, сумма={order.total_sum} руб. -> на сборку на склад")
