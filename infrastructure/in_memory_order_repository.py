from domain.order import Order, DomainError
from application.interfaces import OrderRepository


class InMemoryOrderRepository(OrderRepository):
    def __init__(self):
        self._store: dict[str, Order] = {}

    def add(self, order: Order) -> None:
        self._store[order.order_id] = order

    def get_by_id(self, order_id: str) -> Order:
        if order_id not in self._store:
            raise DomainError("order not found")
        return self._store[order_id]

    def save(self, order: Order) -> None:
        self._store[order.order_id] = order
