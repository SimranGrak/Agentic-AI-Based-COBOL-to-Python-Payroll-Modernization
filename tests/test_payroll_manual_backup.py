import sys
import pytest
from decimal import Decimal
sys.path.append("outputs")
import payroll

def test_calculate_hourly_rate():
    hourly_rate = payroll.calculate_hourly_rate(Decimal('50000'))
    assert hourly_rate == Decimal('312.5')

def test_calculate_hourly_rate_threshold():
    hourly_rate = payroll.calculate_hourly_rate(Decimal('40000'))
    assert hourly_rate == Decimal('250')

def test_calculate_overtime_pay():
    overtime_pay = payroll.calculate_overtime_pay(Decimal('20'), Decimal('312.5'))
    assert overtime_pay == Decimal('9375')

def test_calculate_gross_pay():
    gross_pay = payroll.calculate_gross_pay(Decimal('50000'), Decimal('150'))
    assert gross_pay == Decimal('50150')

def test_calculate_tax_amount():
    tax_amount = payroll.calculate_tax_amount(Decimal('55000'), Decimal('20'))
    assert tax_amount == Decimal('11000')

def test_calculate_net_pay():
    net_pay = payroll.calculate_net_pay(Decimal('55550'), Decimal('11000'))
    assert net_pay == Decimal('44550')

def test_get_tax_rate():
    tax_rate = payroll.get_tax_rate(Decimal('30000'))
    assert tax_rate == Decimal('10')

def test_get_tax_rate_boundary():
    tax_rate = payroll.get_tax_rate(Decimal('40000'))
    assert tax_rate == Decimal('20')

def test_get_tax_rate_middle():
    tax_rate = payroll.get_tax_rate(Decimal('60000'))
    assert tax_rate == Decimal('20')

def test_get_tax_rate_high():
    tax_rate = payroll.get_tax_rate(Decimal('100000'))
    assert tax_rate == Decimal('30')

def test_calculate_tax_amount_high():
    tax_amount = payroll.calculate_tax_amount(Decimal('150000'), Decimal('35'))
    assert tax_amount == Decimal('52500')

def test_calculate_net_pay_high():
    net_pay = payroll.calculate_net_pay(Decimal('150000'), Decimal('52500'))
    assert net_pay == Decimal('97500')