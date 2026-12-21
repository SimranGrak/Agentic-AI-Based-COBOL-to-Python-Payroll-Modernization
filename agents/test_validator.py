import ast
import inspect
import sys
import subprocess
import re
sys.path.append(".")

from agents.reflection import ReflectionAgent
from agents.test_synthesis import TestSynthesisAgent



actual_functions={}

if __name__ == "__main__":
  with open("tests/test_payroll.py", "r") as file:
    sample_code=file.read()

def validate_test_code(test_code, actual_functions):
  tree=ast.parse(test_code)

  function_names=[]
  errors=[]

  test_functions=[]

  for node in ast.walk(tree):
    if isinstance(node, ast.FunctionDef):
      if node.name.startswith("test_"):
        asserts=[
          child for child in ast.walk(node)
          if isinstance(child, ast.Assert)
        ]
        test_functions.append(node.name)
        if not asserts:
          errors.append(f"{node.name} has no assert statement")

  if not test_functions:
        errors.append("No pytest functions found")

  #count assert statements
  assert_count=0

  for node in ast.walk(tree):
    if isinstance(node, ast.Assert):
      assert_count+=1

  if assert_count==0:
    errors.append("No assert statements found in test code")

  for node in ast.walk(tree):
    if isinstance(node, ast.Call):
      if isinstance(node.func, ast.Attribute):
        if isinstance(node.func.value, ast.Name):
          if node.func.value.id=="payroll":
            function_name=node.func.attr
            function_names.append(function_name)
            if function_name not in actual_functions:
              errors.append(f"{function_name},does not exist in payroll.py")
              continue
            signature=actual_functions[function_name]
            try:
              signature.bind(*node.args, **{
                keyword.arg: ast.literal_eval(keyword.value)
                for keyword in node.keywords
              })
              print(function_name, "arguments are valid")
            except TypeError:
              print(function_name, "has invalid arguments")
              errors.append(f"{function_name} has invalid arguments")
            argument_count=len(node.args) +len (node.keywords)
            print(node.func.attr, "Arguments:", argument_count)

  print("Assert statements found:", assert_count)
  if errors:
    print("Validation failed!")
  else:
    print("All validation checks passed!")
  return errors


def get_actual_functions():
  sys.path.append("outputs")
  import payroll


  for name, function in inspect.getmembers(payroll, inspect.isfunction):
    if name!="main":
      actual_functions[name]=inspect.signature(function)

  return actual_functions

actual_functions=get_actual_functions()

with open("outputs/payroll.py", "r") as file:
  python_code=file.read()

function_details=""
for name, signature in actual_functions.items():
  function_details+=f"{name}{signature}\n"

print("Actual functions:", actual_functions)
errors=validate_test_code(sample_code, actual_functions)

print("validation errors:", errors)

if errors:
  print("Test code is invalid")
else:
  print("Test code is valid")


result=subprocess.run(
  [sys.executable, "-m", "pytest", "tests/test_payroll.py", "-v"],
  capture_output=True,
  text=True
)


test_results=result.stdout+"\n"+result.stderr

retry_result=None

if result.returncode!=0:
  reflector=ReflectionAgent()
  suggestions=reflector.reflect(test_results)

  tester=TestSynthesisAgent()

  new_test_code=tester.generate_tests(
    python_code,
    function_details,
    suggestions
  )
  import re

  new_test_code = re.sub(
      r"```python|```",
      "",
      new_test_code
  )

  lines = new_test_code.splitlines()

  start = next(
      (i for i, line in enumerate(lines)
      if line.strip().startswith(("import ", "from "))),
      None
  )

  if start is not None:
      new_test_code = "\n".join(lines[start:])

  new_test_code=(
    "import sys\n"
    "from decimal import Decimal\n"
    "sys.path.insert(0, 'outputs')\n"
    +new_test_code
  )

  print("IMPROVED TEST CODE:")
  print(new_test_code)

  with open("tests/test_payroll_retry.py", "w") as file:
    file.write(new_test_code)

  print("Improved test code saved successfully!")

  retry_result=subprocess.run(
    [sys.executable, "-m", "pytest", "tests/test_payroll_retry.py", "-v"],
    capture_output=True,
    text=True
  )

  print("RETRY TEST RESULTS:")
  print(retry_result.stdout)
  print(retry_result.stderr)

if retry_result is not None and retry_result.returncode!=0:
  print("Retry failed. Starting second correction...")

  second_suggestions=reflector.reflect(
    retry_result.stdout+ retry_result.stderr
  )

  second_test_code=tester.generate_tests(
    python_code,
    function_details,
    second_suggestions
  )

  second_test_code = re.sub(
      r"```python|```",
      "",
      second_test_code
  )

  lines = second_test_code.splitlines()

  start = next(
      (i for i, line in enumerate(lines)
      if line.strip().startswith(("import ", "from "))),
      None
  )

  if start is not None:
      second_test_code = "\n".join(lines[start:])
  
  second_test_code=(
    "import sys\n"
    "from decimal import Decimal\n"
    "sys.path.insert(0, 'outputs')\n"
    + second_test_code
  )

  with open("tests/test_payroll_retry2.py", "w") as file:
    file.write(second_test_code)

  second_result=subprocess.run(
    [sys.executable, "-m", "pytest", "tests/test_payroll_retry2.py", "-v"],
    capture_output=True,
    text=True
  )

  print("SECOND RETRY RESULTS:")
  print(second_result.stdout)
  print(second_result.stderr)