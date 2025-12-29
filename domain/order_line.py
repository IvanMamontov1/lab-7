from dataclasses import dataclass
from .money import Money


@dataclass(frozen=True)
class OrderLine:
    product_id: str
    qty: int
    unit_price: Money

    def __post_init__(self):
        if not self.product_id:
            raise ValueError("product_id is required")
        if self.qty <= 0:
            raise ValueError("qty must be positive")

    def line_total(self) -> Money:
        return Money(self.unit_price.amount * self.qty, self.unit_price.currency)
