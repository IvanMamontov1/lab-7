from dataclasses import dataclass

from domain.order import Order
from application.interfaces import OrderRepository, PaymentGateway


@dataclass(frozen=True)
class PayOrderResult:
    order_id: str
    payment_id: str
    amount: int
    currency: str


class PayOrderUseCase:
    def __init__(self, repo: OrderRepository, gateway: PaymentGateway):
        self._repo = repo
        self._gateway = gateway

    def execute(self, order_id: str) -> PayOrderResult:
        order: Order = self._repo.get_by_id(order_id)

        money = order.pay()  # доменная операция + инварианты

        payment_id = self._gateway.charge(order_id, money)

        self._repo.save(order)

        return PayOrderResult(
            order_id=order.order_id,
            payment_id=payment_id,
            amount=money.amount,
            currency=money.currency,
        )
