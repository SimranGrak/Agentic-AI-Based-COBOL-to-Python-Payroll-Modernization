from agents.reflection import ReflectionAgent

reflector=ReflectionAgent()

sample_results="""
FAILED test_hourly_rate
NameError: name 'Decimal' is not defined

FAILED test_net_pay
AttributeError: 'str' object has no attribute '__name__'
"""

suggestions=reflector.reflect(sample_results)

print("REFLECTION SUGGESTIONS:")
print(suggestions)