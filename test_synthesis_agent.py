from agents.analyzer import AnalyzerAgent
from agents.migration_planner import MigrationPlanner
from agents.code_generator import CodeGeneratorAgent
from agents.test_synthesis import TestSynthesisAgent
import inspect
import sys
sys.path.append("outputs")

function_details=""

#create agents
analyzer=AnalyzerAgent()
planner=MigrationPlanner()
generator=CodeGeneratorAgent()
tester=TestSynthesisAgent()

for name, function in inspect.getmembers(
  __import__("payroll"), inspect.isfunction
):
  if name!="main":
    function_details+=f"{name}{inspect.signature(function)}\n"

#read cobol file

with open("benchmark/payroll.cob", "r") as file:
  cobol_code=file.read()

#step 1: analyze cobol code
analysis=analyzer.analyze(cobol_code)

#step 2: create migration plan
migration_plan=planner.plan_migration(analysis)

#step 3: generate python code
python_code=generator.generate_code(analysis, migration_plan)

#step 4: generate pytest test cases
test_code=tester.generate_tests(python_code, function_details)

#disply generated code
print("GENERATED TEST CODE:")
print(test_code)

with open("tests/test_payroll.py", "w") as file:
  file.write(test_code)

print("Test cases saved successfully!")
