"""Задание 23. Пример ТЗ для мобильного приложения заказа лекарств."""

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
app.login("+7-999-111-22-33")
found = app.scan_barcode("4607001122334")
print("=== Задание 23. Краткое ТЗ и прототип мобильного приложения ===")
if found:
    print(f"  Сканер штрихкода: {found[0].trade_name}, остаток={found[1]} уп.")
app.add_to_cart(3, 1)  # Рецептурный Амоксиклав
try:
    app.checkout("Доставка")
except ValueError as exc:
    print(f"  [Регуляторное требование ТЗ]: {exc}")
receipt = app.checkout("Самовывоз")
print(f"  Заказ {receipt.order_code} оформлен ({receipt.delivery_type}), QR={receipt.pickup_qr}")
