"""Мобильное приложение заказа лекарств «АптекаОнлайн» (Задания 23, 27)."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from typing import Dict, List

from src.models import Medicine
from src.warehouse_service import WarehouseService


@dataclass
class MobileCartItem:
    medicine: Medicine
    quantity: int


@dataclass
class MobileOrderReceipt:
    order_code: str
    delivery_type: str  # "Самовывоз" | "Доставка"
    pharmacy_address: str
    total_amount: float
    pickup_qr: str
    status: str = "Собран в аптеке"


class MobilePharmacyApp:
    """Симулятор экранов и сценариев мобильного приложения (Задания 23, 27)."""

    SCREENS = [
        "1. Авторизация (SMS-код)",
        "2. Главная (Поиск, Сканер штрихкода, Категории)",
        "3. Каталог и фильтры",
        "4. Карточка препарата + Аналоги по МНН",
        "5. Карта аптек (наличие)",
        "6. Корзина и оформление (Самовывоз / Доставка)",
        "7. Профиль и QR-код выдачи",
    ]

    def __init__(self, warehouse: WarehouseService) -> None:
        self.wh = warehouse
        self.current_user_phone: str | None = None
        self.cart: List[MobileCartItem] = []
        self.orders: Dict[str, MobileOrderReceipt] = {}

    def login(self, phone: str) -> str:
        self.current_user_phone = phone
        return f"Пользователь {phone} авторизован."

    def search(self, query: str) -> List[tuple[Medicine, int]]:
        return self.wh.get_total_stock_by_medicine(query)

    def scan_barcode(self, ean13: str) -> tuple[Medicine, int] | None:
        for med in self.wh.st.medicines.values():
            if med.barcode_ean13 == ean13:
                res = self.wh.get_total_stock_by_medicine(med.trade_name)
                return res[0] if res else None
        return None

    def get_analogs(self, query: str) -> List[tuple[Medicine, int]]:
        return self.wh.find_analogs(query)

    def add_to_cart(self, medicine_id: int, quantity: int = 1) -> None:
        med = self.wh.st.medicines.get(medicine_id)
        if not med:
            raise ValueError("Препарат не найден.")
        self.cart.append(MobileCartItem(med, quantity))

    def checkout(self, delivery_type: str, pharmacy_address: str = "ул. Ленина, д. 15") -> MobileOrderReceipt:
        if not self.current_user_phone:
            raise PermissionError("Требуется авторизация по номеру телефона.")
        if not self.cart:
            raise ValueError("Корзина пуста.")
        if delivery_type == "Доставка" and any(item.medicine.is_prescription for item in self.cart):
            raise ValueError(
                "Рецептурные препараты запрещены к дистанционной доставке — выберите «Самовывоз»."
            )

        total = round(sum(i.medicine.base_price * i.quantity for i in self.cart), 2)
        code = f"MOB-{len(self.orders) + 101}"
        qr = f"QR-{uuid.uuid4().hex[:8].upper()}"
        receipt = MobileOrderReceipt(
            order_code=code,
            delivery_type=delivery_type,
            pharmacy_address=pharmacy_address,
            total_amount=total,
            pickup_qr=qr,
        )
        self.orders[code] = receipt
        self.cart.clear()
        return receipt
