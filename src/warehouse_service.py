"""Сервис бизнес-логики ИС «Аптечный склад» (Задания 1-7, 10, 12, 15, 17, 18, 26, 30)."""

from __future__ import annotations

from datetime import date
from typing import Dict, List, Optional, Tuple

from src.models import (
    Batch,
    BatchStatus,
    ClientOrder,
    Medicine,
    OrderItem,
    OrderStatus,
    Permission,
    ReturnAct,
    User,
)
from src.storage import InMemoryStorage


class AccessDeniedError(PermissionError):
    """Ошибка прав доступа RBAC."""


class BusinessRuleError(ValueError):
    """Нарушение бизнес-правила (просрочена лицензия, нет остатка, лимит)."""


class WarehouseService:
    """Уровень бизнес-логики трехуровневой архитектуры (Задание 21)."""

    def __init__(self, storage: InMemoryStorage) -> None:
        self.st = storage

    def _require(self, user: User, perm: Permission) -> None:
        if not user.has_permission(perm):
            raise AccessDeniedError(
                f"Пользователь {user.full_name} ({user.role.value}) не имеет права '{perm.value}'."
            )

    @staticmethod
    def classify_is() -> Dict[str, str]:
        """Классификация ИС аптечного склада (Задание 3)."""
        return {
            "По назначению": "Информационно-управляющая (ИУС) + Учетная (ERP/WMS)",
            "По уровню управления": "Оперативно-тактическая",
            "По масштабу": "Корпоративная (многопользовательская)",
            "По способу обработки": "Диалоговая (OLTP) + Пакетная (отчеты/МДЛП)",
        }

    def scan_and_quarantine_expired(self, today: Optional[date] = None) -> List[Batch]:
        """Автоматический контроль сроков годности и перевод просрочки в карантин (Задание 17)."""
        ref = today or date.today()
        quarantined: List[Batch] = []
        for batch in self.st.batches.values():
            if batch.status == BatchStatus.AVAILABLE and batch.is_expired(ref):
                batch.status = BatchStatus.QUARANTINE
                quarantined.append(batch)
        return quarantined

    def get_expiry_report(self, today: Optional[date] = None) -> List[Dict[str, object]]:
        """Отчет «Светофор сроков годности» (Задание 17)."""
        ref = today or date.today()
        report = []
        for b in sorted(self.st.batches.values(), key=lambda x: x.expiry_date):
            med = self.st.medicines[b.medicine_id]
            report.append(
                {
                    "batch_id": b.id,
                    "medicine": med.trade_name,
                    "series": b.series_number,
                    "expiry_date": b.expiry_date.isoformat(),
                    "days_left": b.days_until_expiry(ref),
                    "indicator": b.expiry_traffic_light(ref),
                    "status": b.status.value,
                    "available_qty": b.available_qty,
                }
            )
        return report

    def receive_supply(
        self,
        storekeeper: User,
        supplier_id: int,
        medicine_id: int,
        series_number: str,
        manufacture_date: date,
        expiry_date: date,
        quantity: int,
        purchase_price: float,
        certificate_no: str,
        quality_ok: bool = True,
    ) -> Tuple[Batch, List[str]]:
        """Декомпозиция процесса «Поставка ЛП» на 4 подпроцесса (Задание 7)."""
        self._require(storekeeper, Permission.RECEIVE_SUPPLY)
        supplier = self.st.suppliers.get(supplier_id)
        if not supplier or not supplier.is_license_valid():
            raise BusinessRuleError("Поставщик не найден или его лицензия истекла.")
        med = self.st.medicines.get(medicine_id)
        if not med:
            raise BusinessRuleError("Препарат не найден в справочнике.")

        steps_log: List[str] = []
        # 1.1 Сверка документов и маркировки
        steps_log.append(f"1.1 Сверка УПД и сертификата {certificate_no} от {supplier.name}: OK")

        # 1.2 Физическая приемка и контроль качества
        status = BatchStatus.AVAILABLE if quality_ok and expiry_date > date.today() else BatchStatus.QUARANTINE
        steps_log.append(f"1.2 Входной контроль качества: статус -> {status.value}")

        # 1.3 Оприходование партии
        batch_id = self.st.next_id("batch")

        # 1.4 Адресное размещение с учетом температурного режима
        target_cell = next(
            (c for c in self.st.cells.values() if c.temp_mode == med.temp_mode),
            None,
        )
        cell_code = target_cell.code if target_cell else "QUARANTINE-ZONE"
        if target_cell and status == BatchStatus.AVAILABLE:
            target_cell.used += quantity
        steps_log.append(f"1.4 Адресное размещение ({med.temp_mode.value}): ячейка {cell_code}")

        batch = Batch(
            id=batch_id,
            medicine_id=medicine_id,
            series_number=series_number,
            manufacture_date=manufacture_date,
            expiry_date=expiry_date,
            total_qty=quantity,
            reserved_qty=0,
            purchase_price=purchase_price,
            status=status,
            cell_code=cell_code,
            certificate_no=certificate_no,
        )
        self.st.batches[batch.id] = batch
        steps_log.insert(2, f"1.3 Оприходована партия #{batch.id} ({series_number}, {quantity} шт.)")
        return batch, steps_log

    def create_order_fefo(
        self,
        manager: User,
        client_id: int,
        requested_items: List[Tuple[int, int]],
    ) -> ClientOrder:
        """Оформление заказа клиента с проверкой лицензии, лимита и подбором FEFO (Задания 2, 6, 15)."""
        self._require(manager, Permission.MANAGE_ORDERS)
        client = self.st.clients.get(client_id)
        if not client:
            raise BusinessRuleError("Клиент не найден.")
        if not client.is_license_valid():
            raise BusinessRuleError(f"У клиента «{client.name}» истекла фармацевтическая лицензия!")

        # Автоматически исключаем просроченные серии перед подбором
        self.scan_and_quarantine_expired()

        allocated_items: List[OrderItem] = []
        reserved_ops: List[Tuple[Batch, int]] = []

        try:
            for med_id, req_qty in requested_items:
                med = self.st.medicines.get(med_id)
                if not med:
                    raise BusinessRuleError(f"Препарат ID={med_id} не найден.")

                # Подбор партий по FEFO (сначала с ближайшим сроком годности)
                candidate_batches = sorted(
                    (
                        b
                        for b in self.st.batches.values()
                        if b.medicine_id == med_id and b.status == BatchStatus.AVAILABLE and b.available_qty > 0
                    ),
                    key=lambda b: b.expiry_date,
                )
                remaining = req_qty
                for batch in candidate_batches:
                    if remaining <= 0:
                        break
                    take = min(remaining, batch.available_qty)
                    if batch.reserve(take):
                        reserved_ops.append((batch, take))
                        allocated_items.append(
                            OrderItem(
                                medicine_id=med_id,
                                batch_id=batch.id,
                                quantity=take,
                                unit_price=med.base_price,
                            )
                        )
                        remaining -= take

                if remaining > 0:
                    raise BusinessRuleError(
                        f"Недостаточно годного остатка препарата «{med.trade_name}» (не хватает {remaining} шт.)."
                    )

            total_sum = round(sum(i.subtotal for i in allocated_items), 2)
            if not client.check_credit_limit(total_sum):
                raise BusinessRuleError(
                    f"Превышен кредитный лимит клиента ({client.current_debt + total_sum} > {client.credit_limit})."
                )

            order_id = self.st.next_id("order")
            order = ClientOrder(
                id=order_id,
                order_number=f"ORD-{order_id:04d}",
                client_id=client_id,
                manager_id=manager.id,
                status=OrderStatus.CONFIRMED,
                items=allocated_items,
            )
            client.current_debt = round(client.current_debt + total_sum, 2)
            self.st.orders[order.id] = order
            return order
        except Exception:
            for batch, qty in reserved_ops:
                batch.release(qty)
            raise

    def assemble_and_ship_order(self, storekeeper: User, order_id: int) -> ClientOrder:
        """Сборка и отгрузка заказа кладовщиком на ТСД (Задания 10, 15, 26)."""
        self._require(storekeeper, Permission.ASSEMBLE_ORDER)
        order = self.st.orders.get(order_id)
        if not order or order.status != OrderStatus.CONFIRMED:
            raise BusinessRuleError("Заказ не найден или не подтвержден.")
        order.status = OrderStatus.PICKING
        for item in order.items:
            batch = self.st.batches[item.batch_id]
            if not batch.ship(item.quantity):
                raise BusinessRuleError(f"Ошибка списания партии {batch.series_number}")
        order.status = OrderStatus.SHIPPED
        return order

    def return_batch_to_supplier(
        self,
        pharmacist: User,
        batch_id: int,
        supplier_id: int,
        reason: str,
        supplier_approved: bool,
    ) -> ReturnAct:
        """Процесс возврата товара поставщику / списания (Задание 12)."""
        self._require(pharmacist, Permission.MANAGE_QUARANTINE)
        batch = self.st.batches.get(batch_id)
        if not batch:
            raise BusinessRuleError("Партия не найдена.")

        # 1. Перевод в карантин
        batch.status = BatchStatus.QUARANTINE
        qty = batch.total_qty - batch.reserved_qty

        # 2. Акт ТОРГ-2 и решение поставщика
        act_id = self.st.next_id("return_act")
        if supplier_approved:
            batch.status = BatchStatus.RETURNED
            batch.total_qty = 0
            resolution = "Возврат поставщику согласован: оформлена возвратная накладная и МДЛП"
        else:
            batch.status = BatchStatus.WRITTEN_OFF
            batch.total_qty = 0
            resolution = "Отказ поставщика: партия списана и передана на утилизацию"

        act = ReturnAct(
            id=act_id,
            batch_id=batch_id,
            supplier_id=supplier_id,
            reason=reason,
            quantity=qty,
            approved_by_supplier=supplier_approved,
            resolution=resolution,
        )
        self.st.return_acts[act.id] = act
        return act

    def get_total_stock_by_medicine(self, query: str) -> List[Tuple[Medicine, int]]:
        """Поиск препаратов и доступных остатков (используется мобильным приложением и чат-ботом)."""
        q = query.strip().lower()
        results: List[Tuple[Medicine, int]] = []
        for med in self.st.medicines.values():
            if q in med.trade_name.lower() or q in med.inn.lower():
                qty = sum(
                    b.available_qty
                    for b in self.st.batches.values()
                    if b.medicine_id == med.id and b.status == BatchStatus.AVAILABLE
                )
                results.append((med, qty))
        return results

    def find_analogs(self, med_name_or_inn: str) -> List[Tuple[Medicine, int]]:
        """Подбор аналогов по действующему веществу (МНН)."""
        q = med_name_or_inn.strip().lower()
        target_inns = {
            m.inn.lower()
            for m in self.st.medicines.values()
            if q in m.trade_name.lower() or q in m.inn.lower()
        }
        analogs: List[Tuple[Medicine, int]] = []
        for med in self.st.medicines.values():
            if med.inn.lower() in target_inns:
                qty = sum(
                    b.available_qty
                    for b in self.st.batches.values()
                    if b.medicine_id == med.id and b.status == BatchStatus.AVAILABLE
                )
                analogs.append((med, qty))
        return sorted(analogs, key=lambda pair: pair[0].base_price)
