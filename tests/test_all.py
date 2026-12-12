"""Автотесты для проверки практической реализации всех модулей (unittest)."""

from __future__ import annotations

import unittest
from datetime import date, timedelta

from src.chatbot_nlp import PharmacyChatbotNLP
from src.evaluation import compare_software_products
from src.medstore import MedProduct, MedStoreSystem
from src.mobile_app import MobilePharmacyApp
from src.models import BatchStatus, OrderStatus
from src.storage import SQLiteStorage, seed_demo_storage
from src.warehouse_service import AccessDeniedError, BusinessRuleError, WarehouseService


class TestPharmacySystem(unittest.TestCase):
    def setUp(self) -> None:
        self.st = seed_demo_storage()
        self.wh = WarehouseService(self.st)
        self.manager = self.st.users[2]
        self.storekeeper = self.st.users[3]
        self.pharmacist = self.st.users[4]

    def test_quarantine_expired_and_fefo_allocation(self) -> None:
        # Партия 4 (SER-AM01) просрочена -> должна уйти в карантин
        quarantined = self.wh.scan_and_quarantine_expired()
        self.assertEqual(len(quarantined), 1)
        self.assertEqual(quarantined[0].series_number, "SER-AM01")

        # Заказ 130 шт Нурофена должен взять 100 из SER-N101 (ближе срок) и 30 из SER-N102
        order = self.wh.create_order_fefo(self.manager, client_id=1, requested_items=[(1, 130)])
        self.assertEqual(order.status, OrderStatus.CONFIRMED)
        self.assertEqual(len(order.items), 2)
        self.assertEqual(self.st.batches[order.items[0].batch_id].series_number, "SER-N101")
        self.assertEqual(order.items[0].quantity, 100)
        self.assertEqual(order.items[1].quantity, 30)

        self.wh.assemble_and_ship_order(self.storekeeper, order.id)
        self.assertEqual(order.status, OrderStatus.SHIPPED)

    def test_expired_client_license_and_rbac(self) -> None:
        with self.assertRaises(BusinessRuleError):
            self.wh.create_order_fefo(self.manager, client_id=2, requested_items=[(1, 1)])
        with self.assertRaises(AccessDeniedError):
            self.wh.create_order_fefo(self.storekeeper, client_id=1, requested_items=[(1, 1)])

    def test_supply_decomposition_and_return_act(self) -> None:
        batch, log = self.wh.receive_supply(
            self.storekeeper,
            supplier_id=1,
            medicine_id=1,
            series_number="SER-NEW",
            manufacture_date=date.today(),
            expiry_date=date.today() + timedelta(days=180),
            quantity=50,
            purchase_price=190.0,
            certificate_no="CERT-NEW",
        )
        self.assertEqual(len(log), 4)
        self.assertEqual(batch.status, BatchStatus.AVAILABLE)

        act = self.wh.return_batch_to_supplier(
            self.pharmacist, batch.id, supplier_id=1, reason="Брак упаковки", supplier_approved=True
        )
        self.assertEqual(batch.status, BatchStatus.RETURNED)
        self.assertTrue(act.approved_by_supplier)

    def test_medstore_warranty(self) -> None:
        store = MedStoreSystem()
        store.add_product(MedProduct(1, "Тонометр", "Диагностика", "M", 3000.0, 3, warranty_months=24))
        sale = store.sell_product(1, 1, "+79001234567", serial_numbers=["SN-001"])
        self.assertEqual(sale.total, 3000.0)
        self.assertIn("SN-001", store.warranties)

    def test_mobile_app_and_prescription_delivery_block(self) -> None:
        app = MobilePharmacyApp(self.wh)
        app.login("+79990001122")
        app.add_to_cart(3, 1)  # Амоксиклав — рецептурный
        with self.assertRaises(ValueError):
            app.checkout("Доставка")
        receipt = app.checkout("Самовывоз")
        self.assertTrue(receipt.pickup_qr.startswith("QR-"))

    def test_chatbot_nlp_intents(self) -> None:
        bot = PharmacyChatbotNLP(self.wh)
        nlu_search, ans_search = bot.reply("Есть ли Нурофен 200 мг?")
        self.assertEqual(nlu_search.intent, "search_medicine")
        self.assertIn("Нурофен", ans_search)

        nlu_book, ans_book = bot.reply("Забронируйте 2 уп Нурофен")
        self.assertEqual(nlu_book.intent, "book_medicine")
        self.assertIn("4501", ans_book)

    def test_sqlite_storage_and_evaluation(self) -> None:
        db = SQLiteStorage(":memory:")
        db.save_medicine(self.st.medicines[1])
        db.save_batch(self.st.batches[1])
        rows = db.get_available_batches_fefo(1)
        self.assertEqual(len(rows), 1)
        db.close()

        scores = compare_software_products()
        self.assertGreater(scores[0]["total_score"], scores[1]["total_score"])


if __name__ == "__main__":
    unittest.main()
