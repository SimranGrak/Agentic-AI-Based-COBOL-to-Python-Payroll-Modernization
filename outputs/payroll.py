from decimal import Decimal
from pydantic import BaseModel, Field


class PayrollInput(BaseModel):
    employee_id: str = Field(..., min_length=1)
    basic_salary: Decimal = Field(..., gt=0)
    hours_worked: Decimal = Field(..., ge=0)
    tax_tier: int


class PayrollResult(BaseModel):
    employee_id: str
    overtime_hours: Decimal
    hourly_rate: Decimal
    overtime_pay: Decimal
    gross_pay: Decimal
    tax_rate: Decimal
    tax_amount: Decimal
    net_pay: Decimal


def calculate_hourly_rate(basic_salary: Decimal) -> Decimal:
    return basic_salary / Decimal("40")


def calculate_overtime_hours(hours_worked: Decimal) -> Decimal:
    return max(hours_worked - Decimal("40"), Decimal("0"))


def calculate_overtime_pay(
    overtime_hours: Decimal,
    hourly_rate: Decimal
) -> Decimal:
    return overtime_hours * hourly_rate * Decimal("1.5")


def calculate_gross_pay(
    basic_salary: Decimal,
    hours_worked: Decimal,
    overtime_pay: Decimal
) -> Decimal:

    hourly_rate = calculate_hourly_rate(basic_salary)

    if hours_worked > Decimal("40"):
        return Decimal("40") * hourly_rate + overtime_pay

    return hours_worked * hourly_rate


def calculate_tax_rate(tax_tier: int) -> Decimal:

    rates = {
        1: Decimal("10"),
        2: Decimal("20"),
        3: Decimal("30")
    }

    return rates.get(tax_tier, Decimal("35"))


def calculate_tax_amount(
    gross_pay: Decimal,
    tax_rate: Decimal
) -> Decimal:
    return gross_pay * tax_rate / Decimal("100")


def calculate_net_pay(
    gross_pay: Decimal,
    tax_amount: Decimal
) -> Decimal:
    return gross_pay - tax_amount


def calculate_employee_pay(
    employee_id: str,
    basic_salary: Decimal,
    hours_worked: Decimal,
    tax_tier: int
) -> PayrollResult:

    payroll_input = PayrollInput(
        employee_id=employee_id,
        basic_salary=basic_salary,
        hours_worked=hours_worked,
        tax_tier=tax_tier
    )

    hourly_rate = calculate_hourly_rate(payroll_input.basic_salary)

    overtime_hours = calculate_overtime_hours(
        payroll_input.hours_worked
    )

    overtime_pay = calculate_overtime_pay(
        overtime_hours, hourly_rate
    )

    gross_pay = calculate_gross_pay(
        payroll_input.basic_salary,
        payroll_input.hours_worked,
        overtime_pay
    )

    tax_rate = calculate_tax_rate(payroll_input.tax_tier)

    tax_amount = calculate_tax_amount(gross_pay, tax_rate)

    net_pay = calculate_net_pay(gross_pay, tax_amount)

    return PayrollResult(
        employee_id=payroll_input.employee_id,
        overtime_hours=overtime_hours,
        hourly_rate=hourly_rate,
        overtime_pay=overtime_pay,
        gross_pay=gross_pay,
        tax_rate=tax_rate,
        tax_amount=tax_amount,
        net_pay=net_pay
    )


def main() -> None:

    employee_id = input("Employee ID: ")
    basic_salary = Decimal(input("Basic salary: "))
    hours_worked = Decimal(input("Hours worked: "))
    tax_tier = int(input("Tax tier: "))

    result = calculate_employee_pay(
        employee_id,
        basic_salary,
        hours_worked,
        tax_tier
    )

    print(result)


if __name__ == "__main__":
    main()