from agents.analyzer import AnalyzerAgent

analyzer=AnalyzerAgent()

#read actual cobol file
with open("benchmark/payroll.cob", "r") as file:
  cobol_code=file.read()

result=analyzer.analyze(cobol_code)

print("ANALYZER AGENT OUTPUT:")
print(result)