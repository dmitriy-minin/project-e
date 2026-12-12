"""Задание 29. NLP в чат-боте: намерения, ключевые фразы и ответы."""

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
print("=== Задание 29. NLP (Intents + Entities) ===")
phrases = [
    "Здравствуйте!",
    "Нужен Нурофен 200 мг",
    "Чем заменить Амоксиклав?",
    "Где мой заказ №4501?",
    "До скольки работает аптека?",
    "Какая погода?",
]
for p in phrases:
    nlu = bot.understand(p)
    print(f"  Фраза: «{p}» -> intent={nlu.intent} ({nlu.confidence}), entities={nlu.entities}")
