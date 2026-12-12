"""Точка входа: практическая реализация всех 30 заданий по ИС «Аптечный склад» на Python."""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta

from src.chatbot_nlp import PharmacyChatbotNLP
from src.evaluation import compare_architectures, compare_software_products
from src.medstore import run_medstore_demo
from src.mobile_app import MobilePharmacyApp
from src.models import BatchStatus
from src.storage import SQLiteStorage, seed_demo_storage
from src.warehouse_service import AccessDeniedError, BusinessRuleError, WarehouseService


def print_header(title: str) -> None:
    print(f"\n{'=' * 72}")
    print(f"  {title}")
    print(f"{'=' * 72}")


def run_full_demo() -> None:
    """Демонстрирует практическую работу всех модулей (Задания 1-30)."""
    st = seed_demo_storage()
    wh = WarehouseService(st)

    admin = st.users[1]
    manager = st.users[2]
    storekeeper = st.users[3]
    pharmacist = st.users[4]

    # 1. Классификация ИС (Задание 3)
    print_header("Задания 1-4: Классификация и структура ИС «Аптечный склад»")
    for k, v in wh.classify_is().items():
        print(f"  • {k}: {v}")
    print(f"  Загружено: пользователей={len(st.users)}, препаратов={len(st.medicines)}, партий={len(st.batches)}")

    # 2. Декомпозиция приемки поставки (Задание 7)
    print_header("Задание 7: Декомпозиция процесса «Поставка ЛП» (4 подпроцесса)")
    new_batch, supply_steps = wh.receive_supply(
        storekeeper=storekeeper,
        supplier_id=1,
        medicine_id=4,
        series_number="SER-IN99",
        manufacture_date=date.today() - timedelta(days=5),
        expiry_date=date.today() + timedelta(days=300),
        quantity=30,
        purchase_price=1620.0,
        certificate_no="CERT-2026-99",
    )
    for step in supply_steps:
        print(f"  {step}")

    # 3. Контроль сроков годности и карантин (Задание 17)
    print_header("Задание 17: Контроль сроков годности («Светофор» и автокарантин)")
    quarantined = wh.scan_and_quarantine_expired()
    print(f"  Автоматически переведено в карантин (просрочено): {len(quarantined)} партия(и)")
    for row in wh.get_expiry_report():
        print(
            f"  • {row['medicine']} [{row['series']}] | До: {row['expiry_date']} | "
            f"{row['indicator']} | Статус: {row['status']} | Остаток: {row['available_qty']}"
        )

    # 4. Заказ клиента по FEFO + Сборка/Отгрузка (Задания 2, 6, 10, 15, 26)
    print_header("Задания 2, 6, 15, 26: Оформление заказа клиента по FEFO и отгрузка")
    order = wh.create_order_fefo(manager=manager, client_id=1, requested_items=[(1, 130)])
    print(f"  Создан заказ {order.order_number} на сумму {order.total_sum} руб. (статус: {order.status.value})")
    for item in order.items:
        b = st.batches[item.batch_id]
        print(f"    -> Списано из серии {b.series_number} (срок до {b.expiry_date}): {item.quantity} шт.")
    wh.assemble_and_ship_order(storekeeper=storekeeper, order_id=order.id)
    print(f"  Кладовщик собрал и отгрузил заказ {order.order_number}: новый статус = {order.status.value}")

    # Проверка блокировки просроченной лицензии клиента и RBAC (Задания 18, 19)
    try:
        wh.create_order_fefo(manager=manager, client_id=2, requested_items=[(1, 5)])
    except BusinessRuleError as exc:
        print(f"  [Блокировка клиента] {exc}")
    try:
        wh.create_order_fefo(manager=storekeeper, client_id=1, requested_items=[(1, 5)])
    except AccessDeniedError as exc:
        print(f"  [RBAC-защита] {exc}")

    # 5. Возврат брака поставщику (Задание 12)
    print_header("Задание 12: Процесс возврата товара поставщику (ТОРГ-2)")
    bad_batch = next(b for b in st.batches.values() if b.status == BatchStatus.QUARANTINE)
    act = wh.return_batch_to_supplier(
        pharmacist=pharmacist,
        batch_id=bad_batch.id,
        supplier_id=1,
        reason="Истек срок годности при проверке",
        supplier_approved=True,
    )
    print(f"  Акт #{act.id}: партия {bad_batch.series_number}, кол-во={act.quantity} -> {act.resolution}")

    # 6. Опциональное хранение в SQLite (Задание 21)
    print_header("Задание 21: Уровень БД (проверка SQLiteStorage)")
    sqlite_db = SQLiteStorage(":memory:")
    for m in st.medicines.values():
        sqlite_db.save_medicine(m)
    for b in st.batches.values():
        sqlite_db.save_batch(b)
    fefo_rows = sqlite_db.get_available_batches_fefo(1)
    print(f"  SQLite FEFO-запрос для препарата ID=1 вернул {len(fefo_rows)} доступных партий.")
    sqlite_db.close()

    # 7. Учебный проект: Медицинский магазин (Задание 8)
    print_header("Задание 8: Учебный проект «Медицинский магазин»")
    print(f"  {run_medstore_demo()}")

    # 8. Мобильное приложение (Задания 23, 27)
    print_header("Задания 23, 27: Мобильное приложение заказа лекарств")
    mobile = MobilePharmacyApp(wh)
    mobile.login("+7-999-555-44-33")
    analogs = mobile.get_analogs("Нурофен")
    print("  Подбор аналогов для «Нурофен» по МНН:")
    for med, qty in analogs:
        print(f"    • {med.trade_name} ({med.inn}) — {med.base_price} руб., остаток {qty} уп.")
    mobile.add_to_cart(2, 2)
    receipt = mobile.checkout("Самовывоз")
    print(f"  Оформлен мобильный заказ {receipt.order_code}: {receipt.total_amount} руб., QR={receipt.pickup_qr}")

    # 9. Чат-бот с NLP (Задания 28, 29)
    print_header("Задания 28, 29: Чат-бот с NLP для поиска препаратов")
    bot = PharmacyChatbotNLP(wh)
    sample_phrases = [
        "Здравствуйте!",
        "Есть ли у вас Нурофен 200 мг?",
        "А есть аналоги подешевле?",
        "Забронируйте 2 уп. Ибупрофен",
        "Где мой заказ №4501?",
    ]
    for phrase in sample_phrases:
        nlu, answer = bot.reply(phrase)
        print(f"  [Пользователь]: {phrase}")
        print(f"  [NLU]: intent={nlu.intent} ({nlu.confidence}), entities={nlu.entities}")
        print(f"  [Бот]: {answer}\n")

    # 10. Оценка ПО и сравнение архитектур (Задания 22, 24, 25, 30)
    print_header("Задания 22, 24, 25, 30: Оценка ПО и сравнение архитектур")
    for p in compare_software_products():
        print(f"  • {p['name']}: итоговый балл = {p['total_score']} / 10 ({p['verdict']})")
    print("  Сравнение архитектур:")
    for arch in compare_architectures():
        print(f"    - {arch['architecture']}: масштабируемость={arch['scalability']}, {arch['use_case']}")

    print(f"\n[OK] Все практические модули успешно отработали (админ: {admin.full_name}).")


def run_interactive_chat() -> None:
    st = seed_demo_storage()
    wh = WarehouseService(st)
    wh.scan_and_quarantine_expired()
    bot = PharmacyChatbotNLP(wh)
    print("Интерактивный NLP-чат-бот аптеки (введите 'выход' для завершения):")
    while True:
        user_msg = input("Вы: ").strip()
        if user_msg.lower() in {"exit", "quit", "выход"}:
            break
        nlu, answer = bot.reply(user_msg)
        print(f"[intent={nlu.intent}] Бот: {answer}\n")


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="ИС «Аптечный склад» — практическая реализация на Python")
    parser.add_argument("--chat", action="store_true", help="Запустить интерактивный режим чат-бота")
    args = parser.parse_args()

    if args.chat:
        run_interactive_chat()
    else:
        run_full_demo()


if __name__ == "__main__":
    main()
