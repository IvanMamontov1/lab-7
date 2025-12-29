import pytest

from application.pay_order_use_case import PayOrderUseCase
from domain.order import Order, DomainError
from domain.order_status import OrderStatus
from infrastructure.in_memory_order_repository import InMemoryOrderRepository
from infrastructure.fake_payment_gateway import FakePaymentGateway


def make_repo_with_order(order: Order):
    repo = InMemoryOrderRepository()
    repo.add(order)
    return repo


def test_success_payment():
    order = Order("o1", currency="USD")
    order.add_line("p1", qty=2, unit_price_amount=50)  # 100
    order.add_line("p2", qty=1, unit_price_amount=30)  # 30 => total 130

    repo = make_repo_with_order(order)
    gw = FakePaymentGateway()
    uc = PayOrderUseCase(repo, gw)

    res = uc.execute("o1")

    assert res.amount == 130
    assert res.currency == "USD"
    assert res.payment_id.startswith("pay_")
    assert repo.get_by_id("o1").status == OrderStatus.PAID
    assert len(gw.calls) == 1


def test_error_empty_order():
    order = Order("o2", currency="USD")  # no lines
    repo = make_repo_with_order(order)
    gw = FakePaymentGateway()
    uc = PayOrderUseCase(repo, gw)

    with pytest.raises(DomainError):
        uc.execute("o2")

    assert len(gw.calls) == 0


def test_error_double_payment():
    order = Order("o3", currency="USD")
    order.add_line("p1", qty=1, unit_price_amount=10)
    repo = make_repo_with_order(order)
    gw = FakePaymentGateway()
    uc = PayOrderUseCase(repo, gw)

    uc.execute("o3")
    with pytest.raises(DomainError):
        uc.execute("o3")


def test_cannot_modify_after_payment():
    order = Order("o4", currency="USD")
    order.add_line("p1", qty=1, unit_price_amount=10)
    repo = make_repo_with_order(order)
    gw = FakePaymentGateway()
    uc = PayOrderUseCase(repo, gw)

    uc.execute("o4")

    with pytest.raises(DomainError):
        repo.get_by_id("o4").add_line("p2", qty=1, unit_price_amount=5)


def test_total_equals_sum_of_lines():
    order = Order("o5", currency="USD")
    order.add_line("a", qty=3, unit_price_amount=7)   # 21
    order.add_line("b", qty=2, unit_price_amount=9)   # 18 => 39

    assert order.total().amount == 39
