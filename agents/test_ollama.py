import requests

url="http://localhost:11434/api/generate"

data={
  "model": "llama3.2",
  "prompt":"Explain COBOL in simple words",
  "stream": False
}


response=requests.post(url, json=data)

result=response.json()

print(result["response"])