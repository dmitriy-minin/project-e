"""Задание 26. Объектно-ориентированное моделирование (UML-сценарий заказа и состояний)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
order = wh.create_order_fefo(st.users[2], client_id=1, requested_items=[(1, 10)])
print("=== Задание 26. ООП-моделирование (Sequence + State) ===")
print(f"  1. Менеджер -> ИС: создан {order.order_number}, статус={order.status.value}")
wh.assemble_and_ship_order(st.users[3], order.id)
print(f"  2. Кладовщик (ТСД) -> ИС: заказ отгружен, статус={order.status.value}")
