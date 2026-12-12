"""Модели предметной области ИС «Аптечный склад» (Задания 1, 4, 9, 11, 18, 19, 26)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from enum import Enum
from typing import Dict, List, Optional


class Role(str, Enum):
    ADMIN = "Администратор"
    MANAGER = "Менеджер"
    STOREKEEPER = "Кладовщик"
    PHARMACIST = "Провизор"
    ACCOUNTANT = "Бухгалтер"
    CLIENT = "Клиент"


class Permission(str, Enum):
    MANAGE_USERS = "manage_users"
    EDIT_MEDICINES = "edit_medicines"
    VIEW_MEDICINES = "view_medicines"
    MANAGE_ORDERS = "manage_orders"
    RECEIVE_SUPPLY = "receive_supply"
    ASSEMBLE_ORDER = "assemble_order"
    MANAGE_QUARANTINE = "manage_quarantine"
    VIEW_FINANCE = "view_finance"


ROLE_PERMISSIONS: Dict[Role, set[Permission]] = {
    Role.ADMIN: set(Permission),
    Role.MANAGER: {
        Permission.VIEW_MEDICINES,
        Permission.EDIT_MEDICINES,
        Permission.MANAGE_ORDERS,
        Permission.VIEW_FINANCE,
    },
    Role.STOREKEEPER: {
        Permission.VIEW_MEDICINES,
        Permission.RECEIVE_SUPPLY,
        Permission.ASSEMBLE_ORDER,
    },
    Role.PHARMACIST: {
        Permission.VIEW_MEDICINES,
        Permission.EDIT_MEDICINES,
        Permission.MANAGE_QUARANTINE,
    },
    Role.ACCOUNTANT: {
        Permission.VIEW_MEDICINES,
        Permission.VIEW_FINANCE,
    },
    Role.CLIENT: {
        Permission.VIEW_MEDICINES,
    },
}


@dataclass
class User:
    """Учетная запись пользователя с ролевой моделью RBAC (Задание 18)."""

    id: int
    full_name: str
    login: str
    role: Role
    is_active: bool = True
    two_factor_enabled: bool = False
    warehouse_code: str = "MSK-01"

    def has_permission(self, perm: Permission) -> bool:
        return self.is_active and perm in ROLE_PERMISSIONS.get(self.role, set())


class TempMode(str, Enum):
    NORMAL = "Обычный (15-25°C)"
    COOL = "Прохладный (8-15°C)"
    COLD = "Холодильник (2-8°C)"


class BatchStatus(str, Enum):
    AVAILABLE = "Доступна"
    QUARANTINE = "Карантин"
    RETURNED = "Возвращена поставщику"
    WRITTEN_OFF = "Списана"


class OrderStatus(str, Enum):
    NEW = "Новый"
    CONFIRMED = "Подтвержден"
    PICKING = "На сборке"
    PACKED = "Собран"
    SHIPPED = "Отгружен"
    CLOSED = "Закрыт"
    CANCELLED = "Отменен"


@dataclass
class Medicine:
    """Справочник «Препараты» (Задания 9, 11, 19)."""

    id: int
    trade_name: str
    inn: str  # МНН (действующее вещество)
    dosage_form: str
    manufacturer: str
    barcode_ean13: str
    base_price: float
    is_prescription: bool = False
    is_jnvlp: bool = False
    is_marked_mdlp: bool = True
    temp_mode: TempMode = TempMode.NORMAL


@dataclass
class WarehouseCell:
    """Складская ячейка адресного хранения (Задания 7, 11)."""

    code: str
    zone: str
    temp_mode: TempMode
    capacity: int = 1000
    used: int = 0


@dataclass
class Batch:
    """Партия / серия лекарственного препарата (Задания 9, 11, 17, 26)."""

    id: int
    medicine_id: int
    series_number: str
    manufacture_date: date
    expiry_date: date
    total_qty: int
    reserved_qty: int = 0
    purchase_price: float = 0.0
    status: BatchStatus = BatchStatus.AVAILABLE
    cell_code: Optional[str] = None
    certificate_no: str = ""

    @property
    def available_qty(self) -> int:
        if self.status != BatchStatus.AVAILABLE:
            return 0
        return max(0, self.total_qty - self.reserved_qty)

    def days_until_expiry(self, today: Optional[date] = None) -> int:
        ref = today or date.today()
        return (self.expiry_date - ref).days

    def is_expired(self, today: Optional[date] = None) -> bool:
        return self.days_until_expiry(today) <= 0

    def expiry_traffic_light(self, today: Optional[date] = None) -> str:
        """Цветовая индикация срока годности (Задание 17)."""
        days = self.days_until_expiry(today)
        if days <= 0:
            return "КРАСНЫЙ (Просрочено)"
        if days <= 30:
            return "ОРАНЖЕВЫЙ (Критический: <= 30 дн.)"
        if days <= 90:
            return "ЖЕЛТЫЙ (Внимание: 31-90 дн.)"
        return "ЗЕЛЕНЫЙ (Норма: > 90 дн.)"

    def reserve(self, qty: int) -> bool:
        if qty <= 0 or qty > self.available_qty:
            return False
        self.reserved_qty += qty
        return True

    def release(self, qty: int) -> None:
        self.reserved_qty = max(0, self.reserved_qty - qty)

    def ship(self, qty: int) -> bool:
        if qty <= 0 or qty > self.reserved_qty:
            return False
        self.reserved_qty -= qty
        self.total_qty -= qty
        return True


@dataclass
class Supplier:
    """Справочник «Поставщики» (Задания 4, 19)."""

    id: int
    name: str
    inn: str
    license_number: str
    license_valid_until: date
    payment_terms_days: int = 14

    def is_license_valid(self, today: Optional[date] = None) -> bool:
        return self.license_valid_until >= (today or date.today())


@dataclass
class Client:
    """Справочник «Клиенты» (Задания 4, 19)."""

    id: int
    name: str
    client_type: str  # Аптека, Аптечная сеть, ЛПУ
    inn: str
    license_number: str
    license_valid_until: date
    credit_limit: float
    current_debt: float = 0.0
    delivery_addresses: List[str] = field(default_factory=list)

    def is_license_valid(self, today: Optional[date] = None) -> bool:
        return self.license_valid_until >= (today or date.today())

    def check_credit_limit(self, order_sum: float) -> bool:
        return (self.current_debt + order_sum) <= self.credit_limit


@dataclass
class OrderItem:
    """Позиция заказа клиента (Задания 9, 11)."""

    medicine_id: int
    batch_id: int
    quantity: int
    unit_price: float

    @property
    def subtotal(self) -> float:
        return round(self.quantity * self.unit_price, 2)


@dataclass
class ClientOrder:
    """Заказ клиента (Задания 4, 6, 9, 11, 15)."""

    id: int
    order_number: str
    client_id: int
    manager_id: int
    created_at: datetime = field(default_factory=datetime.now)
    status: OrderStatus = OrderStatus.NEW
    items: List[OrderItem] = field(default_factory=list)

    @property
    def total_sum(self) -> float:
        return round(sum(item.subtotal for item in self.items), 2)


@dataclass
class ReturnAct:
    """Акт возврата/брака ТОРГ-2 (Задание 12)."""

    id: int
    batch_id: int
    supplier_id: int
    reason: str
    quantity: int
    approved_by_supplier: Optional[bool] = None
    resolution: str = "В карантине"
