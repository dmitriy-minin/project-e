"""Слой хранения данных: в памяти (без БД) и опционально на SQLite (Задания 4, 21)."""

from __future__ import annotations

import sqlite3
from datetime import date
from typing import Dict, List, Optional

from src.models import (
    Batch,
    BatchStatus,
    Client,
    ClientOrder,
    Medicine,
    ReturnAct,
    Role,
    Supplier,
    TempMode,
    User,
    WarehouseCell,
)


class InMemoryStorage:
    """Хранилище в оперативной памяти (без внешней БД)."""

    def __init__(self) -> None:
        self.users: Dict[int, User] = {}
        self.medicines: Dict[int, Medicine] = {}
        self.cells: Dict[str, WarehouseCell] = {}
        self.batches: Dict[int, Batch] = {}
        self.suppliers: Dict[int, Supplier] = {}
        self.clients: Dict[int, Client] = {}
        self.orders: Dict[int, ClientOrder] = {}
        self.return_acts: Dict[int, ReturnAct] = {}
        self._counters: Dict[str, int] = {
            "batch": 0,
            "order": 0,
            "return_act": 0,
        }

    def next_id(self, entity: str) -> int:
        self._counters[entity] = self._counters.get(entity, 0) + 1
        return self._counters[entity]


class SQLiteStorage:
    """Опциональное персистентное хранилище на встроенном SQLite (без внешних зависимостей)."""

    def __init__(self, db_path: str = ":memory:") -> None:
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        cur = self.conn.cursor()
        cur.executescript(
            """
            CREATE TABLE IF NOT EXISTS medicines (
                id INTEGER PRIMARY KEY,
                trade_name TEXT NOT NULL,
                inn TEXT NOT NULL,
                dosage_form TEXT NOT NULL,
                manufacturer TEXT NOT NULL,
                barcode_ean13 TEXT UNIQUE NOT NULL,
                base_price REAL NOT NULL,
                is_prescription INTEGER NOT NULL,
                is_jnvlp INTEGER NOT NULL,
                temp_mode TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS batches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                medicine_id INTEGER NOT NULL,
                series_number TEXT NOT NULL,
                manufacture_date TEXT NOT NULL,
                expiry_date TEXT NOT NULL,
                total_qty INTEGER NOT NULL,
                reserved_qty INTEGER NOT NULL DEFAULT 0,
                purchase_price REAL NOT NULL,
                status TEXT NOT NULL,
                cell_code TEXT,
                FOREIGN KEY (medicine_id) REFERENCES medicines(id)
            );
            """
        )
        self.conn.commit()

    def save_medicine(self, med: Medicine) -> None:
        self.conn.execute(
            """
            INSERT OR REPLACE INTO medicines
            (id, trade_name, inn, dosage_form, manufacturer, barcode_ean13,
             base_price, is_prescription, is_jnvlp, temp_mode)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                med.id,
                med.trade_name,
                med.inn,
                med.dosage_form,
                med.manufacturer,
                med.barcode_ean13,
                med.base_price,
                int(med.is_prescription),
                int(med.is_jnvlp),
                med.temp_mode.value,
            ),
        )
        self.conn.commit()

    def save_batch(self, batch: Batch) -> int:
        cur = self.conn.execute(
            """
            INSERT INTO batches
            (medicine_id, series_number, manufacture_date, expiry_date,
             total_qty, reserved_qty, purchase_price, status, cell_code)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                batch.medicine_id,
                batch.series_number,
                batch.manufacture_date.isoformat(),
                batch.expiry_date.isoformat(),
                batch.total_qty,
                batch.reserved_qty,
                batch.purchase_price,
                batch.status.value,
                batch.cell_code,
            ),
        )
        self.conn.commit()
        return int(cur.lastrowid)

    def get_available_batches_fefo(self, medicine_id: int) -> List[sqlite3.Row]:
        cur = self.conn.execute(
            """
            SELECT * FROM batches
            WHERE medicine_id = ? AND status = ? AND (total_qty - reserved_qty) > 0
            ORDER BY expiry_date ASC
            """,
            (medicine_id, BatchStatus.AVAILABLE.value),
        )
        return cur.fetchall()

    def close(self) -> None:
        self.conn.close()


def seed_demo_storage() -> InMemoryStorage:
    """Заполняет хранилище демонстрационными данными аптечного склада."""
    st = InMemoryStorage()
    today = date.today()

    st.users[1] = User(1, "Сидоров В.П.", "admin", Role.ADMIN, two_factor_enabled=True)
    st.users[2] = User(2, "Петрова А.С.", "manager", Role.MANAGER)
    st.users[3] = User(3, "Иванов И.И.", "storekeeper", Role.STOREKEEPER)
    st.users[4] = User(4, "Козлова Е.Н.", "pharmacist", Role.PHARMACIST)
    st.users[5] = User(5, "Смирнова О.В.", "accountant", Role.ACCOUNTANT)

    st.cells["A-01-01"] = WarehouseCell("A-01-01", "Основная", TempMode.NORMAL, capacity=2000)
    st.cells["B-02-01"] = WarehouseCell("B-02-01", "Прохладная", TempMode.COOL, capacity=800)
    st.cells["C-01-01"] = WarehouseCell("C-01-01", "Холодильник", TempMode.COLD, capacity=500)

    st.medicines[1] = Medicine(
        1, "Нурофен Экспресс 200мг №20", "Ибупрофен", "капсулы",
        "Рекитт Бенкизер", "4607001122334", 240.0, is_prescription=False, is_jnvlp=False,
    )
    st.medicines[2] = Medicine(
        2, "Ибупрофен 200мг №20", "Ибупрофен", "таблетки",
        "Озон Фармацевтика", "4607001122990", 95.0, is_prescription=False, is_jnvlp=True,
    )
    st.medicines[3] = Medicine(
        3, "Амоксиклав 875+125мг №14", "Амоксициллин+Клавулановая кислота", "таблетки",
        "Сандоз", "3838957012345", 480.0, is_prescription=True, is_jnvlp=True,
    )
    st.medicines[4] = Medicine(
        4, "Инсулин Глагин 100МЕ/мл №5", "Инсулин гларгин", "раствор п/к",
        "Санофи", "4607005544332", 2150.0, is_prescription=True, is_jnvlp=True,
        temp_mode=TempMode.COLD,
    )

    st.suppliers[1] = Supplier(
        1, "АО «ФармДистрибьютор»", "7701234567", "ФС-99-02-001122",
        date(today.year + 2, 12, 31),
    )

    st.clients[1] = Client(
        1, "ООО «Аптека Здоровье»", "Аптека", "7709876543", "ЛО-77-02-009988",
        date(today.year + 1, 12, 31), credit_limit=500000.0, current_debt=50000.0,
        delivery_addresses=["ул. Ленина, д. 15", "ул. Мира, д. 42"],
    )
    st.clients[2] = Client(
        2, "ООО «Просроченная Лицензия»", "Аптека", "7701112233", "ЛО-77-02-000001",
        date(today.year - 1, 1, 1), credit_limit=100000.0,
    )

    from datetime import timedelta

    batches = [
        Batch(st.next_id("batch"), 1, "SER-N101", today - timedelta(days=200), today + timedelta(days=45), 100, 0, 180.0, BatchStatus.AVAILABLE, "A-01-01", "CERT-01"),
        Batch(st.next_id("batch"), 1, "SER-N102", today - timedelta(days=30), today + timedelta(days=365), 250, 0, 185.0, BatchStatus.AVAILABLE, "A-01-01", "CERT-02"),
        Batch(st.next_id("batch"), 2, "SER-IB01", today - timedelta(days=100), today + timedelta(days=180), 300, 0, 65.0, BatchStatus.AVAILABLE, "A-01-01", "CERT-03"),
        Batch(st.next_id("batch"), 3, "SER-AM01", today - timedelta(days=400), today - timedelta(days=5), 40, 0, 350.0, BatchStatus.AVAILABLE, "A-01-01", "CERT-04"),
        Batch(st.next_id("batch"), 3, "SER-AM02", today - timedelta(days=60), today + timedelta(days=240), 120, 0, 360.0, BatchStatus.AVAILABLE, "A-01-01", "CERT-05"),
        Batch(st.next_id("batch"), 4, "SER-IN01", today - timedelta(days=20), today + timedelta(days=150), 60, 0, 1600.0, BatchStatus.AVAILABLE, "C-01-01", "CERT-06"),
    ]
    for b in batches:
        st.batches[b.id] = b

    return st
