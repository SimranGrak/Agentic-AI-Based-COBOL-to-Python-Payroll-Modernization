
import requests


class MigrationPlanner:
    def __init__(self):
        self.url = "http://localhost:11434/api/generate"
        self.model = "llama3.2"

    def plan_migration(self, analysis):

        prompt = f"""
You are an expert COBOL-to-Python migration architect.

Create a migration plan for the provided COBOL payroll program.

Use ONLY the business rules extracted in the analysis.
Do not invent additional calculations or functions.

IMPORTANT BUSINESS RULES:

1. hourly_rate = basic_salary / Decimal('40')

2. If hours_worked > Decimal('40'):
   overtime_hours = hours_worked - Decimal('40')
   overtime_pay = overtime_hours * hourly_rate * Decimal('1.5')
   gross_pay = Decimal('40') * hourly_rate + overtime_pay

3. Otherwise:
   overtime_hours = Decimal('0')
   overtime_pay = Decimal('0')
   gross_pay = hours_worked * hourly_rate

4. Tax tiers:
   1 = Decimal('10')
   2 = Decimal('20')
   3 = Decimal('30')
   other = Decimal('35')

5. tax_amount = gross_pay * tax_rate / Decimal('100')
6. net_pay = gross_pay - tax_amount

REQUIREMENTS:

- Use Decimal for salary, hours and all monetary calculations.
- Employee ID must be str.
- Tax tier must be int.
- Use Pydantic models for input and output.
- Preserve all IF/ELSE and tax tier conditions.
- Do not use float.
- Do not invent extra business rules.
- Do not generate Python source code.

Create the plan using these sections:

1. Program overview
2. Data type mapping
3. Input and output fields
4. Required Python functions
5. Business logic conversion
6. Exact calculations
7. Validation requirements
8. Pydantic model design
9. Pytest testing strategy

Required functions:
- calculate_hourly_rate
- calculate_overtime_hours
- calculate_overtime_pay
- calculate_gross_pay
- calculate_tax_rate
- calculate_tax_amount
- calculate_net_pay
- calculate_employee_pay
- main

MANDATORY:
- Every monetary and fractional numeric field MUST use Decimal.
- Never recommend float.
- WS-BASE-SALARY and WS-HOURS-WORKED must also use Decimal.
- calculate_tax_rate must accept tax_tier, not tax_rate.
- calculate_overtime_hours accepts hours_worked only.
- calculate_gross_pay accepts basic_salary, hours_worked, overtime_pay.
- calculate_employee_pay accepts basic_salary, hours_worked, tax_tier.
- Include main() in the function list.
- Do not create EmployeeData or EmployeePay models.
  Use PayrollInput and PayrollResult.
- The ELSE formula must be explicitly documented:
  gross_pay = hours_worked * (basic_salary / Decimal('40'))

COBOL ANALYSIS:
{analysis}
"""

        data = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            self.url,
            json=data,
            timeout=(10, 600)
        )

        response.raise_for_status()

        result = response.json()

        if "response" not in result:
            raise RuntimeError("Migration plan is missing")

        return result["response"].strip()
