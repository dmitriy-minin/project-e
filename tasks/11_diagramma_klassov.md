# Задание 11. Диаграмма классов

**Вопрос:** Разработать диаграмму классов системы учета лекарственных препаратов.

---

## 1. Описание диаграммы классов
Диаграмма классов (Class Diagram) в UML показывает статическую структуру системы учета лекарственных препаратов: классы, их поля (с типами данных), методы и кардинальность связей. В центре модели находится учет препаратов в разрезе партий (серий), складских ячеек, поставок и отгрузок.

## 2. Диаграмма классов (UML Class Diagram)

```mermaid
classDiagram
    class Medicine {
        +int id
        +string tradeName
        +string inn
        +string dosageForm
        +string manufacturer
        +bool isPrescription
        +bool isVitalJNVLP
        +string barcode
        +getDetails() MedicineInfo
    }

    class Batch {
        +int id
        +string seriesNumber
        +date manufactureDate
        +date expiryDate
        +int totalQty
        +int reservedQty
        +decimal purchasePrice
        +string qualityStatus
        +reserve(int qty) bool
        +checkExpiry() int
    }

    class WarehouseCell {
        +int id
        +string zoneCode
        +string rackCode
        +string tempMode
        +int capacity
        +assignBatch(Batch b) void
    }

    class StockMovement {
        +int id
        +datetime movedAt
        +string movementType
        +int quantity
        +string documentRef
        +recordMovement() void
    }

    class Supplier {
        +int id
        +string name
        +string inn
        +string licenseNo
        +verifyLicense() bool
    }

    class SupplyInvoice {
        +int id
        +string invoiceNumber
        +date supplyDate
        +decimal totalAmount
        +string status
        +postInvoice() void
    }

    class Client {
        +int id
        +string name
        +string inn
        +string licenseNo
        +decimal creditLimit
        +checkLimit(decimal sum) bool
    }

    class ClientOrder {
        +int id
        +string orderNumber
        +datetime orderDate
        +string status
        +decimal totalSum
        +confirmOrder() void
        +cancelOrder() void
    }

    class OrderLine {
        +int id
        +int quantity
        +decimal unitPrice
        +getLineTotal() decimal
    }

    Medicine "1" --> "0..*" Batch : "имеет серии"
    WarehouseCell "1" o-- "0..*" Batch : "хранит"
    Batch "1" --> "0..*" StockMovement : "движение по"
    Supplier "1" --> "0..*" SupplyInvoice : "выставляет"
    SupplyInvoice "1" *-- "1..*" Batch : "создает партии"
    Client "1" --> "0..*" ClientOrder : "размещает"
    ClientOrder "1" *-- "1..*" OrderLine : "содержит"
    OrderLine "*" --> "1" Batch : "списывает из"
```

## 3. Пояснение ключевых связей
- **Композиция (`*--`):** `ClientOrder` владеет `OrderLine`; `SupplyInvoice` порождает `Batch`.
- **Агрегация (`o--`):** `WarehouseCell` временно содержит партии `Batch` (при отгрузке ячейка освобождается, а партия остается в истории).
- **Отслеживаемость (`StockMovement`):** Каждое изменение остатка партии фиксируется в журнале движений для аудита и МДЛП.

## 4. Краткая презентация ответа (тезисы)
1. **Полнота модели:** 9 классов полностью описывают жизненный цикл препарата на складе.
2. **Фармацевтическая специфика:** Учтены признаки рецептурности (`isPrescription`), ЖНВЛП (`isVitalJNVLP`), температурный режим ячейки (`tempMode`) и срок годности (`expiryDate`).
3. **Готовность к реализации:** Атрибуты и методы напрямую транслируются в таблицы реляционной БД и классы backend-кода.
