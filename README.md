# Agentic AI-Based COBOL to Python Payroll Modernization

## 1. Project Overview

This project demonstrates an Agentic AI-based approach to modernizing a legacy COBOL payroll program into Python.

The system follows a multi-agent workflow to analyze COBOL source code, prepare a migration plan, generate Python code, create regression tests, and validate the migrated implementation.

Ollama with Llama 3.2 is used for AI-powered analysis, planning, and reflection. The code generator also includes a validated fallback implementation to ensure reliable payroll calculations.

## 2. Project Architecture

The system consists of the following components:

1. **Analyzer Agent:** Analyzes COBOL source code and identifies program purpose, variables, business logic, conditions, and calculations.
2. **Migration Planner Agent:** Creates a structured plan for converting COBOL logic into Python.
3. **Code Generator Agent:** Generates Python code using the analysis and migration plan. It performs syntax, structure, and runtime validation and provides a fallback implementation when generated code fails validation.
4. **Test Synthesis Agent:** Creates COBOL-based regression test cases to verify the migrated payroll calculations.
5. **Reflection Agent:** Analyzes failed test results and provides feedback to guide code regeneration.
6. **Orchestrator:** Manages the workflow, maintains project state, executes tests, and controls the retry process.

### Workflow Diagram

```mermaid
flowchart TD
    A[COBOL Payroll Source] --> B[Analyzer Agent]
    B --> C[Migration Planner Agent]
    C --> D[Code Generator Agent]
    D --> E[Python Payroll Code]
    E --> F[Test Synthesis Agent]
    F --> G[Pytest Validation]
    G --> H{Tests Passed?}
    H -->|Yes| I[Completed]
    H -->|No| J[Reflection Agent]
    J --> K[Regenerate Python Code]
    K --> F
```

## 3. Project Structure

```text
project-retrofit/
├── agents/
│   ├── analyzer.py
│   ├── migration_planner.py
│   ├── code_generator.py
│   ├── test_synthesis.py
│   └── reflection.py
├── benchmark/
│   └── payroll.cob
├── core/
│   ├── orchestrator.py
│   └── state.py
├── outputs/
│   └── payroll.py
├── tests/
│   └── test_payroll.py
├── requirements.txt
├── README.md
└── ARCHITECTURE.md
```

## 4. Technologies Used

- Python 3.12
- Ollama
- Llama 3.2
- Pydantic
- Pytest
- Requests
- Abstract Syntax Tree (AST)
- Regular Expressions

## 5. Payroll Business Logic

The migrated Python implementation follows these payroll rules:

- Hourly Rate = Basic Salary / 40
- Overtime Hours = Maximum of (Hours Worked - 40, 0)
- Overtime Pay = Overtime Hours × Hourly Rate × 1.5
- Gross Pay = Regular Pay + Overtime Pay
- Tax rates:
  - Tier 1: 10%
  - Tier 2: 20%
  - Tier 3: 30%
  - Other tiers: 35%
- Tax Amount = Gross Pay × Tax Rate / 100
- Net Pay = Gross Pay - Tax Amount

## 6. Installation and Setup

### Prerequisites

- Python 3.12
- Ollama installed and running
- Llama 3.2 model

### Install Dependencies

Create and activate a virtual environment