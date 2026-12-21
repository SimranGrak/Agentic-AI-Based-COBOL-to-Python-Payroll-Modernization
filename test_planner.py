from agents.analyzer import AnalyzerAgent
from agents.migration_planner import MigrationPlanner


analyzer=AnalyzerAgent()
planner=MigrationPlanner()

with open("benchmark/payroll.cob", "r") as file:
  cobol_code=file.read()

#analyze cobol code
analysis=analyzer.analyze(cobol_code)

print("ANALYSIS COMPLETED")

#create migration plan
plan=planner.plan_migration(analysis)

print("\nMIGRATION PLAN:")
print(plan)
