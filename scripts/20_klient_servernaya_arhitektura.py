"""Задание 20. Клиент-серверная архитектура ИС аптечного склада."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
print("=== Задание 20. Клиент-серверная архитектура ===")
print("  [Клиенты]: ПК менеджера, ТСД кладовщика, B2B-портал")
print("  [API Gateway]: HTTPS + RBAC-аутентификация")
print(f"  [Сервер приложений]: WarehouseService (активных партий={len(st.batches)})")
print("  [Сервер БД + Интеграции]: Хранилище + шлюз МДЛП/ЭДО")
