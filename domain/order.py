from dataclasses import dataclass, field
from typing import List

from .money import Money
from .order_line import OrderLine
from .order_status import OrderStatus


class DomainError(ValueError):
    pass


@dataclass
class Order:
    order_id: str
    currency: str = "USD"
    status: OrderStatus = OrderStatus.NEW
    _lines: List[OrderLine] = field(default_factory=list)

    def add_line(self, product_id: str, qty: int, unit_price_amount: int) -> None:
        self._ensure_mutable()
        line = OrderLine(
            product_id=product_id,
            qty=qty,
            unit_price=Money(unit_price_amount, self.currency),
        )
        self._lines.append(line)

    @property
    def lines(self) -> List[OrderLine]:
        # наружу отдаём копию, чтобы нельзя было менять напрямую
        return list(self._lines)

    def total(self) -> Money:
        if not self._lines:
            return Money(0, self.currency)
        total = Money(0, self.currency)
        for ln in self._lines:
            total = total + ln.line_total()
        return total

    def pay(self) -> Money:
        # инварианты оплаты
        if len(self._lines) == 0:
            raise DomainError("cannot pay empty order")
        if self.status == OrderStatus.PAID:
            raise DomainError("order already paid")

        self.status = OrderStatus.PAID
        return self.total()

    def _ensure_mutable(self) -> None:
        if self.status == OrderStatus.PAID:
            raise DomainError("cannot modify order after payment")
