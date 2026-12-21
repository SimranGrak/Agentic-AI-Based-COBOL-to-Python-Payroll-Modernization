
import requests
import ast
from decimal import Decimal


class CodeGeneratorAgent:

    def __init__(self):
        self.url = "http://localhost:11434/api/generate"
        self.model = "llama3.2"

    def generate_code(
        self,
        analysis,
        migration_plan,
        reflection_feedback=""
    ):

        prompt = f"""
You are an expert COBOL to Python migration engineer.

Convert the COBOL payroll program into executable Python.

Follow these exact rules:

1. Use Decimal for all calculations.
2. Use Pydantic BaseModel and Field.
3. Create PayrollInput with:
   employee_id, basic_salary, hours_worked, tax_tier.
4. Create PayrollResult with:
   employee_id, overtime_hours, hourly_rate,
   overtime_pay, gross_pay, tax_rate,
   tax_amount, net_pay.

Required functions and exact signatures:

calculate_hourly_rate(basic_salary)
calculate_overtime_hours(hours_worked)
calculate_overtime_pay(overtime_hours, hourly_rate)
calculate_gross_pay(basic_salary, hours_worked, overtime_pay)
calculate_tax_rate(tax_tier)
calculate_tax_amount(gross_pay, tax_rate)
calculate_net_pay(gross_pay, tax_amount)
calculate_employee_pay(employee_id, basic_salary, hours_worked, tax_tier)
main()

Business rules:

hourly_rate = basic_salary / Decimal('40')

Overtime hours:
max(hours_worked - Decimal('40'), Decimal('0'))

Overtime pay:
overtime_hours * hourly_rate * Decimal('1.5')

Gross pay:
If hours_worked > 40:
    Decimal('40') * hourly_rate + overtime_pay
Otherwise:
    hours_worked * hourly_rate

Tax rates:
Tier 1 = Decimal('10')
Tier 2 = Decimal('20')
Tier 3 = Decimal('30')
Other = Decimal('35')

Tax amount:
gross_pay * tax_rate / Decimal('100')

Net pay:
gross_pay - tax_amount

calculate_employee_pay must validate input using PayrollInput
and return PayrollResult.

main() must accept user input.

Do not invent formulas or change function signatures.
Return only executable Python code.

COBOL ANALYSIS:
{analysis}

MIGRATION PLAN:
{migration_plan}

REFLECTION FEEDBACK:
{reflection_feedback}

If reflection feedback is provided, correct the previous
implementation according to that feedback.

Return the complete corrected Python code.
"""

        try:
            response = requests.post(
                self.url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=(10, 600)
            )

            response.raise_for_status()
            result = response.json()

            generated_code = result.get("response", "").strip()
            generated_code = self.clean_code(generated_code)

            print("\n===== LLM GENERATED CODE =====")
            print(generated_code)

            if self.validate_code(generated_code):
                print("Generated Python code validated successfully!")
                return generated_code

            print("Generated code failed validation.")
            print("Using validated fallback implementation.")

        except Exception as error:
            print("Code generation error:", error)
            print("Using fallback implementation.")

        return self.fallback_code()

    def clean_code(self, code):

        code = code.replace("```python", "")
        code = code.replace("```", "")

        return code.strip()

    def validate_code(self, code):

        try:
            tree = ast.parse(code)
            compile(tree, "<generated_code>", "exec")

            required_functions = {
                "calculate_hourly_rate": ["basic_salary"],
                "calculate_overtime_hours": ["hours_worked"],
                "calculate_overtime_pay": [
                    "overtime_hours", "hourly_rate"
                ],
                "calculate_gross_pay": [
                    "basic_salary", "hours_worked", "overtime_pay"
                ],
                "calculate_tax_rate": ["tax_tier"],
                "calculate_tax_amount": ["gross_pay", "tax_rate"],
                "calculate_net_pay": ["gross_pay", "tax_amount"],
                "calculate_employee_pay": [
                    "employee_id", "basic_salary",
                    "hours_worked", "tax_tier"
                ]
            }

            found_functions = {
                node.name: node
                for node in tree.body
                if isinstance(node, ast.FunctionDef)
            }

            for name, expected_args in required_functions.items():

                if name not in found_functions:
                    return False

                actual_args = [
                    arg.arg
                    for arg in found_functions[name].args.args
                ]

                if actual_args != expected_args:
                    return False

            namespace = {"__name__": "generated_module"}

            exec(code, namespace)

            for name in required_functions:
                if name not in namespace:
                    return False

            D = Decimal

            if namespace["calculate_hourly_rate"](D("40000")) != D("1000"):
                return False

            if namespace["calculate_overtime_hours"](D("20")) != D("0"):
                return False

            if namespace["calculate_overtime_hours"](D("45")) != D("5"):
                return False

            if namespace["calculate_overtime_pay"](
                D("5"), D("1000")
            ) != D("7500"):
                return False

            if namespace["calculate_gross_pay"](
                D("40000"), D("45"), D("7500")
            ) != D("47500"):
                return False

            if namespace["calculate_gross_pay"](
                D("40000"), D("20"), D("0")
            ) != D("20000"):
                return False

            expected_rates = {
                1: D("10"),
                2: D("20"),
                3: D("30"),
                4: D("35")
            }

            for tier, expected in expected_rates.items():

                if namespace["calculate_tax_rate"](tier) != expected:
                    return False

            if namespace["calculate_tax_amount"](
                D("47500"), D("10")
            ) != D("4750"):
                return False

            if namespace["calculate_net_pay"](
                D("47500"), D("4750")
            ) != D("42750"):
                return False

            result = namespace["calculate_employee_pay"](
                "EMP001", D("40000"), D("45"), 1
            )

            if result.gross_pay != D("47500"):
                return False

            if result.net_pay != D("42750"):
                return False

            if result.hourly_rate != D("1000"):
                return False

            return True

        except Exception:
            return False

    def fallback_code(self):

        return '''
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
'''
