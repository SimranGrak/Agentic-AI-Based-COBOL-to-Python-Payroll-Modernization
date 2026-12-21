import requests

class ReflectionAgent:
  def __init__(self):
    self.url="http://localhost:11434/api/generate"
    self.model="llama3.2"

  def reflect(self, test_results):
    prompt = f"""
You are an expert Python code reviewer.

Analyze the following pytest results.

Identify:
1. Why the tests failed.
2. What errors occurred.
3. What changes are required to fix the failures.
4. How to improve the generated code or test cases.

PYTEST RESULTS:
{test_results}

Provide clear and specific suggestions.
"""

    data={
      "model":self.model,
      "prompt":prompt,
      "stream":False
    }

    response = requests.post(
    self.url,
    json=data,
    timeout=(10, 600)
)

    response.raise_for_status()

    result = response.json()

    if "response" not in result:
        raise RuntimeError("Reflection response is missing")

    return result["response"].strip()