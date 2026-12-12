"""Задание 28. Разработка сценария чат-бота для поиска препарата и проверки наличия."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.chatbot_nlp import PharmacyChatbotNLP
from src.storage import seed_demo_storage
from src.warehouse_service import WarehouseService

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

st = seed_demo_storage()
wh = WarehouseService(st)
bot = PharmacyChatbotNLP(wh)
print("=== Задание 28. Сценарий чат-бота ===")
for msg in ("Привет", "Есть ли Нурофен?", "Покажи аналоги", "Забронируйте 2 уп. Ибупрофен"):
    _, ans = bot.reply(msg)
    print(f"  Пользователь: {msg}\n  Бот: {ans}\n")
