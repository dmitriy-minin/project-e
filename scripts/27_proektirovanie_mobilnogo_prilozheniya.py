"""Задание 27. Проектирование мобильного приложения: пользователи, экраны и функции."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.mobile_app import MobilePharmacyApp
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
app = MobilePharmacyApp(wh)
print("=== Задание 27. Экраны и функции мобильного приложения ===")
for screen in app.SCREENS:
    print(f"  • {screen}")
app.login("+7-999-555-44-33")
analogs = app.get_analogs("Нурофен")
print(f"  Подбор аналогов по МНН для «Нурофен»: {[(m.trade_name, m.base_price) for m, _ in analogs]}")
