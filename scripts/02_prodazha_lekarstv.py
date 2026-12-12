"""Задание 2. Продажа лекарственных препаратов: цель, функции, входные/выходные данные."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
order = wh.create_order_fefo(st.users[2], client_id=1, requested_items=[(1, 20), (2, 10)])
print("=== Задание 2. ИС продажи лекарственных препаратов ===")
print("Вход: заявка клиента ID=1 -> [(Нурофен, 20), (Ибупрофен, 10)]")
print(f"Выход: заказ {order.order_number}, статус={order.status.value}, сумма={order.total_sum} руб.")
