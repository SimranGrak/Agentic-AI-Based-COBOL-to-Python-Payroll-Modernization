import decimal

def calculate_hourly_rate(basic_salary):
    return decimal.Decimal(basic_salary) / decimal.Decimal('160')

def calculate_overtime_pay(overtime_hours, hourly_rate):
    return decimal.Decimal(overtime_hours) * decimal.Decimal(hourly_rate) * decimal.Decimal('1.5')

def calculate_gross_pay(basic_salary, overtime_pay):
    return decimal.Decimal(basic_salary) + decimal.Decimal(overtime_pay)

def calculate_tax_amount(gross_pay, tax_rate):
    return decimal.Decimal(gross_pay) * decimal.Decimal(tax_rate) / decimal.Decimal('100')

def calculate_net_pay(gross_pay, tax_amount):
    return decimal.Decimal(gross_pay) - decimal.Decimal(tax_amount)

def get_tax_rate(gross_pay):
    gross_pay = decimal.Decimal(gross_pay)

    if gross_pay <= decimal.Decimal('30000'):
        return decimal.Decimal('10')
    elif gross_pay <= decimal.Decimal('60000'):
        return decimal.Decimal('20')
    elif gross_pay <= decimal.Decimal('100000'):
        return decimal.Decimal('30')
    else:
        return decimal.Decimal('35')

def main():
    basic_salary = decimal.Decimal(input("Enter basic salary: "))
    hours_worked = decimal.Decimal(input("Enter hours worked: "))
    overtime_hours = decimal.Decimal(input("Enter overtime hours: "))

    hourly_rate = calculate_hourly_rate(basic_salary)
    overtime_pay = calculate_overtime_pay(overtime_hours, hourly_rate)

    gross_pay = calculate_gross_pay(basic_salary, overtime_pay)
    tax_rate = get_tax_rate(gross_pay)

    tax_amount = calculate_tax_amount(gross_pay, tax_rate)
    net_pay = calculate_net_pay(gross_pay, tax_amount)

    print(f"Gross pay: ${gross_pay:.2f}")
    print(f"Tax amount: ${tax_amount:.2f}")
    print(f"Net pay: ${net_pay:.2f}")

if __name__ == "__main__":
    main()