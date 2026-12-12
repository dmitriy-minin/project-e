"""Задание 19. Спецификация справочников «Препараты», «Поставщики», «Клиенты»."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.storage import seed_demo_storage

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
print("=== Задание 19. Справочники НСИ ===")
print("Препараты:")
for m in st.medicines.values():
    print(f"  • {m.trade_name} | МНН: {m.inn} | ЖНВЛП={m.is_jnvlp} | Режим={m.temp_mode.value}")
print("Поставщики:")
for s in st.suppliers.values():
    print(f"  • {s.name} | ИНН={s.inn} | Лицензия до {s.license_valid_until} (валидна={s.is_license_valid()})")
print("Клиенты:")
for c in st.clients.values():
    print(f"  • {c.name} | Лимит={c.credit_limit} | Лицензия валидна={c.is_license_valid()}")
