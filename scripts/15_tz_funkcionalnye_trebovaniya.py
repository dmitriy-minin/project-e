"""Задание 15. Техническое задание: функциональные требования к учету товаров и заказов."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
order = wh.create_order_fefo(st.users[2], client_id=1, requested_items=[(1, 120)])
print("=== Задание 15. Проверка функциональных требований (FR-T / FR-Z) ===")
print(f"  FR-Z3 (FEFO-резерв): заказ {order.order_number}, позиций={len(order.items)}, статус={order.status.value}")
wh.assemble_and_ship_order(st.users[3], order.id)
print(f"  FR-Z4 (Статусная модель): после сборки статус={order.status.value}")
