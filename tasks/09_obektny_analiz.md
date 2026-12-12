# Задание 9. Объектный анализ

**Вопрос:** Определить классы, атрибуты, методы и связи для системы аптечного склада.

---

## 1. Описание объектного анализа
Объектно-ориентированный анализ (ООА) предметной области «Аптечный склад» выделяет ключевые сущности реального мира, их состояние (**атрибуты**), поведение (**методы**) и отношения между ними (**ассоциации, агрегация, композиция, наследование**).

## 2. Спецификация классов, атрибутов и методов

| Класс | Атрибуты | Методы | Назначение |
|---|---|---|---|
| **User (Пользователь)** *(базовый)* | `id`, `fullName`, `login`, `passwordHash`, `role`, `isActive` | `authenticate()`, `hasPermission()`, `changePassword()` | Учетная запись сотрудника в системе |
| **Medicine (Препарат)** | `id`, `name`, `inn` (МНН), `dosage`, `form`, `storageTemp`, `isPrescription`, `barcode` | `getInfo()`, `checkStorageRules()`, `findAnalogs()` | Справочная карточка лекарственного средства |
| **Batch (Партия / Серия)** | `id`, `medicineId`, `seriesNumber`, `manufactureDate`, `expiryDate`, `quantity`, `reservedQty`, `purchasePrice`, `status` (Доступна/Карантин/Брак) | `reserve(qty)`, `release(qty)`, `isExpired()`, `moveToQuarantine()` | Конкретная партия препарата с учетом срока годности |
| **Supplier (Поставщик)** | `id`, `companyName`, `inn`, `licenseNumber`, `address`, `phone` | `validateLicense()`, `getSupplyHistory()` | Контрагент, поставляющий ЛП |
| **Client (Клиент)** | `id`, `companyName`, `inn`, `licenseNumber`, `creditLimit`, `currentDebt`, `deliveryAddress` | `checkCreditLimit(sum)`, `validateLicense()`, `updateDebt(sum)` | Аптека или ЛПУ, закупающая ЛП |
| **Order (Заказ клиента)** | `id`, `orderNumber`, `clientId`, `managerId`, `createdAt`, `status`, `totalSum` | `addItem()`, `calculateTotal()`, `confirm()`, `cancel()`, `generateInvoice()` | Оптовый заказ клиента |
| **OrderItem (Позиция заказа)** | `id`, `orderId`, `batchId`, `quantity`, `unitPrice` | `getSubtotal()`, `allocateBatch()` | Строка заказа, привязанная к конкретной серии |
| **SupplyDocument (Приходная накладная)** | `id`, `docNumber`, `supplierId`, `receivedAt`, `status` | `acceptSupply()`, `verifyCertificates()`, `postToStock()` | Документ поступления товара на склад |

## 3. Связи между классами
1. **Наследование (Обобщение):** `Manager`, `Storekeeper`, `Pharmacist`, `Admin` наследуются от `User`.
2. **Ассоциация (1 ко многим):** `Medicine` `1` $\leftrightarrow$ `0..*` `Batch` (у одного препарата может быть много серий).
3. **Ассоциация (1 ко многим):** `Client` `1` $\leftrightarrow$ `0..*` `Order` (клиент оформляет множество заказов).
4. **Композиция:** `Order` `1` $\blacklozenge$— `1..*` `OrderItem` (строки заказа не существуют без самого заказа).
5. **Ассоциация:** `OrderItem` `*` $\rightarrow$ `1` `Batch` (каждая позиция резервируется из конкретной партии).
6. **Ассоциация:** `Supplier` `1` $\leftrightarrow$ `0..*` `SupplyDocument` (поставщик формирует приходные накладные).

## 4. Краткая схема связей (обзорная)

```mermaid
classDiagram
    User <|-- Manager
    User <|-- Storekeeper
    User <|-- Admin
    Client "1" --> "0..*" Order : оформляет
    Order "1" *-- "1..*" OrderItem : содержит
    OrderItem "*" --> "1" Batch : резервирует
    Medicine "1" --> "0..*" Batch : имеет партии
    Supplier "1" --> "0..*" SupplyDocument : поставляет
    SupplyDocument "1" --> "1..*" Batch : оприходует
```

## 5. Краткая презентация ответа (тезисы)
1. **Инкапсуляция:** Каждый класс хранит свои данные и бизнес-правила (например, `Batch.reserve()` или `Client.checkCreditLimit()`).
2. **Ключевое разделение:** Справочник `Medicine` отделен от физической `Batch` (серии), что критично для фармацевтики.
3. **Наследование и композиция:** Роли пользователей наследуются от `User`, а `OrderItem` жестко связан композицией с `Order`.
