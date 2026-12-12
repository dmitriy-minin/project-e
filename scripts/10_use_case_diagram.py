"""Задание 10. Диаграмма вариантов использования (Use Case): Администратор, Менеджер, Кладовщик."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.models import ROLE_PERMISSIONS, Role

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

print("=== Задание 10. Use Case по ролям ===")
for role in (Role.ADMIN, Role.MANAGER, Role.STOREKEEPER):
    perms = [p.value for p in sorted(ROLE_PERMISSIONS[role], key=lambda x: x.value)]
    print(f"  Актер [{role.value}]: прецеденты/права -> {perms}")
