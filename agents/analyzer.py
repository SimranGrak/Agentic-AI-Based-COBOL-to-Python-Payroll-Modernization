import requests

class AnalyzerAgent:
    def __init__(self):
        self.url = "http://localhost:11434/api/generate"
        self.model = "llama3.2"

    def analyze(self, cobol_code):

        prompt = f"""
You are an expert COBOL code analysis agent.

Analyze the complete COBOL source code carefully.
Your goal is to extract the EXACT business logic for
migration into Python.

STRICT RULES:
1. Read the complete COBOL code before analyzing.
2. Do not skip any variable, condition, calculation or branch.
3. Do not assume or invent business rules.
4. Preserve the exact formulas and boundary conditions.
5. Clearly explain both IF and ELSE branches.
6. Do not generate Python code.

Provide the analysis in the following structure:

1. PROGRAM PURPOSE
Explain what the program does.

2. VARIABLES
List every variable with:
- COBOL variable name
- PIC definition
- Purpose
- Suggested Python data type

3. INPUT FIELDS
Identify all input variables.

4. OUTPUT FIELDS
Identify all calculated output variables.

5. BUSINESS LOGIC
Explain the complete execution flow in order.

6. CONDITIONS AND CALCULATIONS

For every IF condition:
- Write the exact condition.
- Explain what happens when the condition is TRUE.
- Explain what happens when the condition is FALSE.
- Include every calculation in both branches.

For every EVALUATE statement:
- List every WHEN condition.
- List its exact calculation.
- Explain the WHEN OTHER case.

7. IMPORTANT BUSINESS RULES

Explicitly identify:
- Overtime threshold
- Overtime calculation
- Overtime multiplier
- Hourly rate divisor
- Normal working hours calculation
- All tax rates and their exact conditions
- Net pay calculation

8. EXACT FORMULAS

Write every formula using the original COBOL variables.

9. PYTHON MIGRATION REQUIREMENTS

Identify:
- Variables requiring Decimal
- Variables requiring int or str
- Functions that may be needed
- Input and output validation requirements

10. UNCLEAR OR MISSING RULES

Mention any unclear logic. Do not guess.

COBOL SOURCE CODE:
{cobol_code}
"""

        data = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            self.url,
            json=data,
            timeout=(10,600)
        )

        response.raise_for_status()

        result = response.json()

        if "response" not in result:
            raise RuntimeError("Analyzer response is missing")

        return result["response"].strip()