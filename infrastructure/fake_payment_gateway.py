from application.interfaces import PaymentGateway
from domain.money import Money


class FakePaymentGateway(PaymentGateway):
    def __init__(self):
        self.calls: list[tuple[str, Money]] = []
        self._n = 0

    def charge(self, order_id: str, money: Money) -> str:
        self.calls.append((order_id, money))
        self._n += 1
        return f"pay_{self._n}"
