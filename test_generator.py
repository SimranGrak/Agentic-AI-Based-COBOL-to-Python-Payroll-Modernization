from agents.analyzer import AnalyzerAgent
from agents.migration_planner import MigrationPlanner
from agents.code_generator import CodeGeneratorAgent
import ast
import re
import os

#create agents
analyzer=AnalyzerAgent()
planner=MigrationPlanner()
generator=CodeGeneratorAgent()

#read cobol file

with open("benchmark/payroll.cob", "r") as file:
  cobol_code=file.read()

#step 1: analyze cobol code
analysis=analyzer.analyze(cobol_code)

#step 2: create migration plan
migration_plan=planner.plan_migration(analysis)

print("\n===== ANALYSIS =====")
print(analysis)

print("\n===== MIGRATION PLAN =====")
print(migration_plan)

#step 3: generate python code
python_code=generator.generate_code(analysis, migration_plan)

# Remove Markdown code fences
python_code = re.sub(
    r"```(?:python)?",
    "",
    python_code,
    flags=re.IGNORECASE
).strip()

# Keep only Python source starting from imports
lines = python_code.splitlines()

start = next(
    (i for i, line in enumerate(lines)
     if line.strip().startswith(("import ", "from "))),
    None
)

if start is None:
    raise ValueError("No Python source code found")

python_code = "\n".join(lines[start:]).strip()

#disply generated code
print("GENERATED PYTHON CODE:")
print(python_code)


try:
  ast.parse(python_code)
  print("\nPython syntax validation: PASSED")
except SyntaxError as e:
  print("\nPYTHON syntax validation: FAILED")
  print(e)


# Save generated Python code

os.makedirs("outputs", exist_ok=True)

with open("outputs/payroll.py", "w", encoding="utf-8") as file:
    file.write(python_code)

print("\nPython code saved to outputs/payroll.py")
