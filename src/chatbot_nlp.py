"""Чат-бот с NLP-модулем для поиска препарата и проверки наличия (Задания 28, 29)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, Optional

from src.warehouse_service import WarehouseService


@dataclass
class NLUResult:
    intent: str
    confidence: float
    entities: Dict[str, str]


class PharmacyChatbotNLP:
    """NLU-движок (намерения + сущности) и менеджер диалога чат-бота (Задания 28, 29)."""

    def __init__(self, warehouse: WarehouseService) -> None:
        self.wh = warehouse
        self.last_medicine: Optional[str] = None
        self.bookings: Dict[str, str] = {}

    def understand(self, text: str) -> NLUResult:
        msg = text.strip().lower()
        entities: Dict[str, str] = {}

        # Извлечение сущностей
        order_match = re.search(r"(?:№|номер|#|заказ\s*(?:№|#)?)\s*(\d{3,6})", msg)
        if order_match:
            entities["order_id"] = order_match.group(1)

        qty_match = re.search(r"(\d+)\s*(?:уп|шт|пач)", msg)
        if qty_match:
            entities["quantity"] = qty_match.group(1)

        dosage_match = re.search(r"(\d+\s*мг)", msg)
        if dosage_match:
            entities["dosage"] = dosage_match.group(1)

        for med in self.wh.st.medicines.values():
            short_name = med.trade_name.split()[0].lower()
            if short_name in msg:
                entities["medicine"] = med.trade_name.split()[0]
                break
        if "medicine" not in entities:
            for med in self.wh.st.medicines.values():
                if med.inn.lower() in msg:
                    entities["medicine"] = med.inn
                    break

        # Классификация намерений (Intents)
        if any(w in msg for w in ("привет", "здравствуй", "добрый день", "старт", "/start")):
            return NLUResult("greet", 0.98, entities)
        if any(w in msg for w in ("аналог", "подешевле", "замен")):
            return NLUResult("find_analogs", 0.93, entities)
        if any(w in msg for w in ("брон", "отлож", "закаж", "куп")):
            return NLUResult("book_medicine", 0.91, entities)
        if any(w in msg for w in ("статус", "где мой заказ", "готов")):
            return NLUResult("order_status", 0.92, entities)
        if any(w in msg for w in ("работает", "адрес", "круглосуточ", "режим")):
            return NLUResult("pharmacy_info", 0.90, entities)
        if any(w in msg for w in ("есть", "наличи", "сколько стоит", "нужен", "найти", "поиск")) or "medicine" in entities:
            return NLUResult("search_medicine", 0.95, entities)

        return NLUResult("fallback", 0.40, entities)

    def reply(self, user_text: str) -> tuple[NLUResult, str]:
        nlu = self.understand(user_text)

        if nlu.intent == "greet":
            return nlu, (
                "Здравствуйте! Я виртуальный помощник аптеки. "
                "Напишите название препарата, и я проверю наличие и цену."
            )

        if nlu.intent == "search_medicine":
            query = nlu.entities.get("medicine") or user_text
            found = self.wh.get_total_stock_by_medicine(query)
            if not found:
                return nlu, "Препарат не найден в справочнике. Уточните название или позовите провизора."
            lines = []
            for med, qty in found:
                self.last_medicine = med.trade_name.split()[0]
                if qty > 0:
                    lines.append(f"• {med.trade_name}: в наличии {qty} уп., цена {med.base_price} руб.")
                else:
                    lines.append(f"• {med.trade_name}: нет в наличии (могу подобрать аналоги).")
            return nlu, "Результаты поиска:\n" + "\n".join(lines)

        if nlu.intent == "find_analogs":
            query = nlu.entities.get("medicine") or self.last_medicine or ""
            analogs = self.wh.find_analogs(query)
            if not analogs:
                return nlu, "Уточните название препарата, для которого нужно подобрать аналоги."
            lines = [f"• {m.trade_name} ({m.inn}) — {m.base_price} руб. (остаток: {q} уп.)" for m, q in analogs]
            return nlu, "Доступные аналоги по МНН:\n" + "\n".join(lines)

        if nlu.intent == "book_medicine":
            med_name = nlu.entities.get("medicine") or self.last_medicine
            if not med_name:
                return nlu, "Укажите, пожалуйста, название препарата для бронирования."
            qty = nlu.entities.get("quantity", "1")
            booking_id = str(4500 + len(self.bookings) + 1)
            self.bookings[booking_id] = f"{med_name} ({qty} уп.)"
            return nlu, f"Бронь №{booking_id} оформлена: {med_name}, {qty} уп. Заберите в аптеке на ул. Ленина, 15."

        if nlu.intent == "order_status":
            oid = nlu.entities.get("order_id")
            if oid and oid in self.bookings:
                return nlu, f"Ваш заказ №{oid} ({self.bookings[oid]}) собран и готов к выдаче."
            return nlu, "Заказ с таким номером не найден. Проверьте номер брони."

        if nlu.intent == "pharmacy_info":
            return nlu, "Аптека на ул. Ленина, 15 работает ежедневно с 08:00 до 22:00."

        return nlu, "Извините, я не понял запрос. Напишите название лекарства или позовите провизора."
