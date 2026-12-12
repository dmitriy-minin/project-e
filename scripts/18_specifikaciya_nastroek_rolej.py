"""Задание 18. Спецификация настроек пользователей и ролей типовой ИС (RBAC)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models import Permission
from src.storage import seed_demo_storage
from src.warehouse_service import AccessDeniedError, WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
print("=== Задание 18. Настройки пользователей и ролей (RBAC) ===")
for u in st.users.values():
    can_order = u.has_permission(Permission.MANAGE_ORDERS)
    print(f"  • {u.full_name} ({u.role.value}) | 2FA={u.two_factor_enabled} | Заказы={can_order}")

try:
    wh.create_order_fefo(st.users[3], client_id=1, requested_items=[(1, 5)])
except AccessDeniedError as exc:
    print(f"  [Тест блокировки RBAC]: {exc}")
