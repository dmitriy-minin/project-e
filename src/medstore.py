"""Учебный проект: модель ИС учета товаров в медицинском магазине (Задание 8)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Dict, List


@dataclass
class MedProduct:
    """Товар медицинского магазина (медтехника, ортопедия, расходники)."""

    id: int
    name: str
    category: str
    specs: str  # Размер, тип манжеты и т.п.
    price: float
    stock_qty: int
    warranty_months: int = 0


@dataclass
class WarrantyCard:
    """Гарантийный талон по серийному номеру прибора."""

    serial_number: str
    product_name: str
    sale_date: date
    valid_until: date
    customer_phone: str


@dataclass
class MedSale:
    """Розничная продажа в медицинском магазине."""

    id: int
    sale_date: date
    items: List[tuple[str, int, float]] = field(default_factory=list)
    warranties: List[WarrantyCard] = field(default_factory=list)

    @property
    def total(self) -> float:
        return round(sum(qty * price for _, qty, price in self.items), 2)


class MedStoreSystem:
    """Модель ИС медицинского магазина «Медтехника»."""

    def __init__(self) -> None:
        self.products: Dict[int, MedProduct] = {}
        self.sales: List[MedSale] = []
        self.warranties: Dict[str, WarrantyCard] = {}

    def add_product(self, product: MedProduct) -> None:
        self.products[product.id] = product

    def sell_product(
        self,
        product_id: int,
        quantity: int,
        customer_phone: str,
        serial_numbers: List[str] | None = None,
    ) -> MedSale:
        product = self.products.get(product_id)
        if not product:
            raise ValueError("Товар не найден.")
        if quantity <= 0 or product.stock_qty < quantity:
            raise ValueError(f"Недостаточно товара «{product.name}» на складе.")
        if product.warranty_months > 0 and (not serial_numbers or len(serial_numbers) != quantity):
            raise ValueError("Для гарантийной медтехники требуется указать серийные номера.")

        product.stock_qty -= quantity
        today = date.today()
        sale = MedSale(
            id=len(self.sales) + 1,
            sale_date=today,
            items=[(product.name, quantity, product.price)],
        )

        if product.warranty_months > 0 and serial_numbers:
            valid_until = today + timedelta(days=30 * product.warranty_months)
            for sn in serial_numbers:
                card = WarrantyCard(sn, product.name, today, valid_until, customer_phone)
                self.warranties[sn] = card
                sale.warranties.append(card)

        self.sales.append(sale)
        return sale


def run_medstore_demo() -> str:
    store = MedStoreSystem()
    store.add_product(MedProduct(1, "Тонометр Omron M2 Basic", "Диагностика", "Манжета 22-32 см", 3490.0, 10, 60))
    store.add_product(MedProduct(2, "Бандаж поясничный Орто", "Ортопедия", "Размер L", 2100.0, 5, 0))

    sale = store.sell_product(1, 1, "+7-900-111-22-33", serial_numbers=["OMR-2026-8841"])
    return (
        f"Продажа #{sale.id}: {sale.items[0][0]} x{sale.items[0][1]} = {sale.total} руб. | "
        f"Гарантия: {sale.warranties[0].serial_number} до {sale.warranties[0].valid_until}"
    )
