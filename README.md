# Lab 7 — Layered Architecture + DDD-lite (Order Payment)

Проект демонстрирует слоистую архитектуру и DDD-lite на примере оплаты заказа.

## Layers
- Domain: доменная модель (Order, OrderLine, Money, OrderStatus) и инварианты.
- Application: use-case PayOrderUseCase.
- Infrastructure: InMemoryOrderRepository и FakePaymentGateway.
- Tests: тесты use-case и доменных правил без реальной БД.

## Business rules (invariants)
- нельзя оплатить пустой заказ
- нельзя оплатить заказ повторно
- после оплаты нельзя менять строки заказа
- итоговая сумма равна сумме строк
