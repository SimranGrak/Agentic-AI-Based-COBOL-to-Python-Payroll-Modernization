
import pytest
from decimal import Decimal
import outputs.payroll as payroll


def test_calculate_hourly_rate():
    assert payroll.calculate_hourly_rate(Decimal("40000")) == Decimal("1000")


def test_calculate_overtime_hours():
    assert payroll.calculate_overtime_hours(Decimal("45")) == Decimal("5")


def test_overtime_at_40_hours():
    assert payroll.calculate_overtime_hours(Decimal("40")) == Decimal("0")


def test_calculate_overtime_pay():
    assert payroll.calculate_overtime_pay(
        Decimal("5"), Decimal("1000")
    ) == Decimal("7500.0")


def test_gross_pay_with_overtime():
    assert payroll.calculate_gross_pay(
        Decimal("40000"), Decimal("45"), Decimal("7500")
    ) == Decimal("47500")


def test_gross_pay_without_overtime():
    assert payroll.calculate_gross_pay(
        Decimal("40000"), Decimal("40"), Decimal("0")
    ) == Decimal("40000")


@pytest.mark.parametrize("tier, expected", [
    (1, Decimal("10")),
    (2, Decimal("20")),
    (3, Decimal("30")),
    (4, Decimal("35")),
])
def test_calculate_tax_rate(tier, expected):
    assert payroll.calculate_tax_rate(tier) == expected


def test_calculate_tax_amount():
    assert payroll.calculate_tax_amount(
        Decimal("47500"), Decimal("10")
    ) == Decimal("4750")


def test_calculate_net_pay():
    assert payroll.calculate_net_pay(
        Decimal("47500"), Decimal("4750")
    ) == Decimal("42750")


def test_calculate_employee_pay():
    result = payroll.calculate_employee_pay(
        "EMP001", Decimal("40000"), Decimal("45"), 1
    )

    assert result.gross_pay == Decimal("47500")
    assert result.tax_amount == Decimal("4750")
    assert result.net_pay == Decimal("42750")
