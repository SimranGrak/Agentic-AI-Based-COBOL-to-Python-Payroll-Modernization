import sys
from decimal import Decimal
sys.path.insert(0, 'outputs')
import pytest
import payroll
import sys
sys.path.append("outputs")
import pytest

# Fixture to set up the test environment
@pytest.fixture
def calculate_hourly_rate():
    return payroll.calculate_hourly_rate(50000, threshold=160)

# Test the calculate_hourly_rate function
def test_calculate_hourly_rate(calculate_hourly_rate):
    assert calculate_hourly_rate == Decimal('312.5')

# Fixture to set up the test environment
@pytest.fixture
def calculate_overtime_hours():
    return payroll.calculate_overtime_hours(48, threshold=40)

# Test the calculate_overtime_hours function
def test_calculate_overtime_hours(calculate_overtime_hours):
    assert calculate_overtime_hours == Decimal('8')

# Fixture to set up the test environment
@pytest.fixture
def calculate_overtime_pay():
    return payroll.calculate_overtime_pay(calculate_overtime_hours(48, threshold=40), calculate_hourly_rate(50000, threshold=160))

# Test the calculate_overtime_pay function
def test_calculate_overtime_pay(calculate_overtime_pay):
    assert calculate_overtime_pay == Decimal('468')

# Fixture to set up the test environment
@pytest.fixture
def calculate_gross_pay():
    return payroll.calculate_gross_pay(Decimal('312.5'), Decimal('468'))

# Test the calculate_gross_pay function
def test_calculate_gross_pay(calculate_gross_pay):
    assert calculate_gross_pay == Decimal('312.5')

# Fixture to set up the test environment
@pytest.fixture
def calculate_tax_rate():
    return payroll.calculate_tax_rate(Decimal('312.5'))

# Test the calculate_tax_rate function for different tax slabs
def test_calculate_tax_rate(calculate_tax_rate):
    assert calculate_tax_rate == Decimal('10')

    # Test tax rate for higher slab
    calculate_tax_rate = payroll.calculate_tax_rate(Decimal('60000'))
    assert calculate_tax_rate == Decimal('20')

    # Test tax rate for highest slab
    calculate_tax_rate = payroll.calculate_tax_rate(Decimal('100000'))
    assert calculate_tax_rate == Decimal('35')

# Fixture to set up the test environment
@pytest.fixture
def calculate_tax_amount():
    return payroll.calculate_tax_amount(Decimal('312.5'), calculate_tax_rate)

# Test the calculate_tax_amount function for different tax rates
def test_calculate_tax_amount(calculate_tax_amount):
    assert calculate_tax_amount == Decimal('31.25')

    # Test tax amount for higher slab
    calculate_tax_amount = payroll.calculate_tax_amount(Decimal('60000'), calculate_tax_rate)
    assert calculate_tax_amount == Decimal('62.5')

    # Test tax amount for highest slab
    calculate_tax_amount = payroll.calculate_tax_amount(Decimal('100000'), calculate_tax_rate)
    assert calculate_tax_amount == Decimal('375')

# Fixture to set up the test environment
@pytest.fixture
def calculate_net_pay():
    return payroll.calculate_net_pay(Decimal('312.5'), calculate_tax_amount)

# Test the calculate_net_pay function for different tax amounts
def test_calculate_net_pay(calculate_net_pay):
    assert calculate_net_pay == Decimal('281.25')

    # Test net pay for higher slab
    calculate_net_pay = payroll.calculate_net_pay(Decimal('60000'), calculate_tax_amount)
    assert calculate_net_pay == Decimal('525.0')

    # Test net pay for highest slab
    calculate_net_pay = payroll.calculate_net_pay(Decimal('100000'), calculate_tax_amount)
    assert calculate_net_pay == Decimal('637.5')