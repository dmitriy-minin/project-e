# Экзаменационный проект: «Проектирование приложений ИС»

**Модуль:** Анализ, моделирование, проектирование и управление информационными системами.  
**Реализация:** Теория + диаграммы Mermaid (`tasks/`) и практическая реализация на **Python 3.12** (`src/`, `scripts/`, `tests/`).

---

## Быстрый старт (Python)

```powershell
# Запуск полной демонстрации всех модулей
.\.venv\Scripts\python.exe main.py

# Запуск любого конкретного задания (01..30)
.\.venv\Scripts\python.exe scripts\06_dfd_verkhnego_urovnya.py
.\.venv\Scripts\python.exe scripts\29_nlp_v_chat_bote.py

# Интерактивный режим NLP-чат-бота
.\.venv\Scripts\python.exe main.py --chat

# Запуск автотестов
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

### Основные модули ядра (`src/`)
- [src/models.py](src/models.py) — объектная модель: `User`, `Role`, `Permission` (RBAC), `Medicine`, `Batch`, `WarehouseCell`, `Supplier`, `Client`, `ClientOrder`, `ReturnAct`
- [src/storage.py](src/storage.py) — хранение в памяти (`InMemoryStorage`) и опционально на SQLite (`SQLiteStorage`)
- [src/warehouse_service.py](src/warehouse_service.py) — бизнес-логика склада (FEFO, приемка, карантин, возврат ТОРГ-2, RBAC)
- [src/medstore.py](src/medstore.py) — модель медицинского магазина (Задание 8)
- [src/mobile_app.py](src/mobile_app.py) — симулятор мобильного приложения заказа лекарств (Задания 23, 27)
- [src/chatbot_nlp.py](src/chatbot_nlp.py) — чат-бот с NLU/NLP (Задания 28, 29)
- [src/evaluation.py](src/evaluation.py) — методика оценки ПО и сравнение архитектур (Задания 22, 24, 25)

---

## Таблица соответствия заданий (1–30)

| № | Тема задания | Описание и диаграммы (Markdown) | Пронумерованный Python-скрипт |
|---|---|---|---|
| 1 | Аптечный склад (приложения, пользователи, компоненты) | [01_aptechny_sklad.md](tasks/01_aptechny_sklad.md) | [01_aptechny_sklad.py](scripts/01_aptechny_sklad.py) |
| 2 | Продажа лекарственных препаратов | [02_prodazha_lekarstv.md](tasks/02_prodazha_lekarstv.md) | [02_prodazha_lekarstv.py](scripts/02_prodazha_lekarstv.py) |
| 3 | Классификация ИС | [03_klassifikaciya_is.md](tasks/03_klassifikaciya_is.md) | [03_klassifikaciya_is.py](scripts/03_klassifikaciya_is.py) |
| 4 | ИС оптовой торговли | [04_is_optovoy_torgovli.md](tasks/04_is_optovoy_torgovli.md) | [04_is_optovoy_torgovli.py](scripts/04_is_optovoy_torgovli.py) |
| 5 | Работа в RAMUS (контекстная IDEF0) | [05_ramus_kontekstnaya_diagramma.md](tasks/05_ramus_kontekstnaya_diagramma.md) | [05_ramus_kontekstnaya_diagramma.py](scripts/05_ramus_kontekstnaya_diagramma.py) |
| 6 | DFD верхнего уровня: «Оформление заказа клиента» | [06_dfd_verkhnego_urovnya.md](tasks/06_dfd_verkhnego_urovnya.md) | [06_dfd_verkhnego_urovnya.py](scripts/06_dfd_verkhnego_urovnya.py) |
| 7 | DFD декомпозиция: «Поставка лекарственных препаратов» | [07_dfd_dekompoziciya.md](tasks/07_dfd_dekompoziciya.md) | [07_dfd_dekompoziciya.py](scripts/07_dfd_dekompoziciya.py) |
| 8 | Учебный проект: медицинский магазин | [08_uchebny_proekt_medmagazin.md](tasks/08_uchebny_proekt_medmagazin.md) | [08_uchebny_proekt_medmagazin.py](scripts/08_uchebny_proekt_medmagazin.py) |
| 9 | Объектный анализ | [09_obektny_analiz.md](tasks/09_obektny_analiz.md) | [09_obektny_analiz.py](scripts/09_obektny_analiz.py) |
| 10 | Диаграмма вариантов использования (Use Case) | [10_use_case_diagram.md](tasks/10_use_case_diagram.md) | [10_use_case_diagram.py](scripts/10_use_case_diagram.py) |
| 11 | Диаграмма классов | [11_diagramma_klassov.md](tasks/11_diagramma_klassov.md) | [11_diagramma_klassov.py](scripts/11_diagramma_klassov.py) |
| 12 | Диаграмма деятельности: возврат поставщику | [12_diagramma_deyatelnosti_vozvrat.md](tasks/12_diagramma_deyatelnosti_vozvrat.md) | [12_diagramma_deyatelnosti_vozvrat.py](scripts/12_diagramma_deyatelnosti_vozvrat.py) |
| 13 | ТЗ: «Общие сведения» | [13_tz_obshchie_svedeniya.md](tasks/13_tz_obshchie_svedeniya.md) | [13_tz_obshchie_svedeniya.py](scripts/13_tz_obshchie_svedeniya.py) |
| 14 | ТЗ: «Назначение и цели создания системы» | [14_tz_naznachenie_i_celi.md](tasks/14_tz_naznachenie_i_celi.md) | [14_tz_naznachenie_i_celi.py](scripts/14_tz_naznachenie_i_celi.py) |
| 15 | ТЗ: функциональные требования | [15_tz_funkcionalnye_trebovaniya.md](tasks/15_tz_funkcionalnye_trebovaniya.md) | [15_tz_funkcionalnye_trebovaniya.py](scripts/15_tz_funkcionalnye_trebovaniya.py) |
| 16 | Источники информации для ТЗ | [16_istochniki_informacii_tz.md](tasks/16_istochniki_informacii_tz.md) | [16_istochniki_informacii_tz.py](scripts/16_istochniki_informacii_tz.py) |
| 17 | Пример заполнения ТЗ (сроки годности) | [17_primer_zapolneniya_tz.md](tasks/17_primer_zapolneniya_tz.md) | [17_primer_zapolneniya_tz.py](scripts/17_primer_zapolneniya_tz.py) |
| 18 | Спецификация настроек пользователей и ролей | [18_specifikaciya_nastroek_rolej.md](tasks/18_specifikaciya_nastroek_rolej.md) | [18_specifikaciya_nastroek_rolej.py](scripts/18_specifikaciya_nastroek_rolej.py) |
| 19 | Спецификация справочников | [19_specifikaciya_spravochnikov.md](tasks/19_specifikaciya_spravochnikov.md) | [19_specifikaciya_spravochnikov.py](scripts/19_specifikaciya_spravochnikov.py) |
| 20 | Клиент-серверная архитектура | [20_klient_servernaya_arhitektura.md](tasks/20_klient_servernaya_arhitektura.md) | [20_klient_servernaya_arhitektura.py](scripts/20_klient_servernaya_arhitektura.py) |
| 21 | Трехуровневая архитектура | [21_trehurovnevaya_arhitektura.md](tasks/21_trehurovnevaya_arhitektura.md) | [21_trehurovnevaya_arhitektura.py](scripts/21_trehurovnevaya_arhitektura.py) |
| 22 | Сравнение архитектур | [22_sravnenie_arhitektur.md](tasks/22_sravnenie_arhitektur.md) | [22_sravnenie_arhitektur.py](scripts/22_sravnenie_arhitektur.py) |
| 23 | Пример ТЗ для мобильного приложения | [23_primer_tz_mobilnoe_prilozhenie.md](tasks/23_primer_tz_mobilnoe_prilozhenie.md) | [23_primer_tz_mobilnoe_prilozhenie.py](scripts/23_primer_tz_mobilnoe_prilozhenie.py) |
| 24 | Оценка программного продукта | [24_ocenka_programmnogo_produkta.md](tasks/24_ocenka_programmnogo_produkta.md) | [24_ocenka_programmnogo_produkta.py](scripts/24_ocenka_programmnogo_produkta.py) |
| 25 | Сравнительный анализ двух ПП | [25_sravnitelny_analiz_po.md](tasks/25_sravnitelny_analiz_po.md) | [25_sravnitelny_analiz_po.py](scripts/25_sravnitelny_analiz_po.py) |
| 26 | Объектно-ориентированное моделирование (UML) | [26_oop_modelirovanie_uml.md](tasks/26_oop_modelirovanie_uml.md) | [26_oop_modelirovanie_uml.py](scripts/26_oop_modelirovanie_uml.py) |
| 27 | Проектирование мобильного приложения | [27_proektirovanie_mobilnogo_prilozheniya.md](tasks/27_proektirovanie_mobilnogo_prilozheniya.md) | [27_proektirovanie_mobilnogo_prilozheniya.py](scripts/27_proektirovanie_mobilnogo_prilozheniya.py) |
| 28 | Разработка чат-бота | [28_razrabotka_chat_bota.md](tasks/28_razrabotka_chat_bota.md) | [28_razrabotka_chat_bota.py](scripts/28_razrabotka_chat_bota.py) |
| 29 | NLP в чат-боте | [29_nlp_v_chat_bote.md](tasks/29_nlp_v_chat_bote.md) | [29_nlp_v_chat_bote.py](scripts/29_nlp_v_chat_bote.py) |
| 30 | Комплексное задание (мини-проект ИС) | [30_kompleksnoe_zadanie.md](tasks/30_kompleksnoe_zadanie.md) | [30_kompleksnoe_zadanie.py](scripts/30_kompleksnoe_zadanie.py) |

---

## Итоговая презентация проекта
- [presentation.md — Сводная презентация проекта ИС «Аптечный склад» для защиты](presentation.md)
