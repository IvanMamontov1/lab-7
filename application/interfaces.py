from abc import ABC, abstractmethod
from domain.money import Money
from domain.order import Order


class OrderRepository(ABC):
    @abstractmethod
    def get_by_id(self, order_id: str) -> Order:
        raise NotImplementedError

    @abstractmethod
    def save(self, order: Order) -> None:
        raise NotImplementedError


class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, order_id: str, money: Money) -> str:
        """Returns payment id / transaction id"""
        raise NotImplementedError
