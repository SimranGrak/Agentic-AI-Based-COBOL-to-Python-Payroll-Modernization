import sys
sys.path.append("outputs")

import payroll
import inspect

function_details=""


for name, function in inspect.getmembers(payroll, inspect.isfunction):
  if name!="main":
    signature=inspect.signature(function)
    function_details+=f"""
    Function Name:{name}
    Parameters:{signature}
    """
  print("FUNCTION DETAILS:")
  print(function_details)