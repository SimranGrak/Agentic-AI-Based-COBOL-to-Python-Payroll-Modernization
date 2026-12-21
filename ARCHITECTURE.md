# ARCHITECTURE.md

# Autonomous Legacy Code Modernization Agent

## 1. Project Overview

This project modernizes a legacy COBOL payroll program into Python using a multi-agent architecture.

The system analyzes COBOL source code, prepares a migration plan, generates Python code, creates regression tests, executes tests, and uses reflection feedback for a correction retry.

The payroll implementation uses Python Decimal for financial calculations and Pydantic models for input and output validation.

## 2. System Architecture

The project contains five main agents:

1. **Analyzer Agent:** Reads COBOL source code and identifies variables, business rules, calculations, and conditions.
2. **Migration Planner:** Converts the analysis into a structured Python migration plan.
3. **Code Generator Agent:** Uses an LLM to generate Python code. It validates generated code and provides a fallback implementation when validation fails.
4. **Test Synthesis Agent:** Generates regression tests based on the official COBOL payroll business rules.
5. **Reflection Agent:** Analyzes pytest failures and provides suggestions for correcting the generated implementation.

### Architecture Flow

```mermaid
flowchart TD
    A[COBOL Source] --> B[Analyzer Agent]
    B --> C[Migration Planner]
    C --> D[Code Generator Agent]
    D --> E[Python Code Validation]
    E --> F[Save Python Code]
    F --> G[Test Synthesis Agent]
    G --> H[Pytest Execution]
    H --> I{Tests Passed?}
    I -->|Yes| J[Completed]
    I -->|No| K[Reflection Agent]
    K --> L[Code Regeneration with Feedback]
    L --> M[Regenerate Tests]
    M --> H
```

## 3. State Management

The `RetrofitState` class in `core/state.py` maintains the pipeline state using Pydantic.

It stores:

- COBOL source code
- Analysis results
- Migration plan
- Generated Python code
- Generated test code
- Pytest execution results
- Reflection feedback
- Retry count
- Final status and error information

The orchestrator manages the execution sequence and updates the state after each stage.

## 4. Prompt Engineering

The agents use structured prompts to guide the local LLM.

The code generation prompt specifies:

- Required Python functions and signatures
- Decimal-based financial calculations
- Pydantic input and output models
- Official COBOL payroll rules
- Required return values and validation behavior

The reflection feedback is passed to the Code Generator during the retry stage to guide corrections.

## 5. Validation and Testing

Generated Python code is checked using:

- Python AST parsing
- Compilation checks
- Required function and signature validation
- Runtime checks for payroll calculations

Regression tests are executed using pytest through Python subprocess execution.

The test suite checks hourly rate, overtime calculations, gross pay, tax rates, tax amount, net pay, employee payroll results, and invalid inputs.

The current regression suite contains 13 passing test cases.

## 6. Self-Correction Mechanism

When the initial regression tests fail:

1. The orchestrator captures pytest output.
2. The Reflection Agent analyzes the failure details.
3. Reflection feedback is stored in the project state.
4. The Code Generator receives the feedback and regenerates Python code.
5. The updated code is saved.
6. Regression tests are regenerated and executed again.
7. The final state is marked completed or failed.

The orchestrator currently supports one retry.

## 7. Failure Handling and Security

The project includes several failure-handling mechanisms:

- Invalid generated code is rejected through validation.
- A validated fallback implementation is available.
- LLM request failures are caught and handled.
- Test execution is performed through a subprocess.
- Test results and errors are captured for reflection.

**Security limitation:** The current implementation uses a local subprocess and is not a fully isolated Docker sandbox. Production deployment should use a restricted container, resource limits, and filesystem/network access controls when executing untrusted generated code.

## 8. Technology Stack

- Python 3.12
- Ollama with Llama 3.2
- Pydantic
- Decimal
- Pytest
- Requests
- Python AST
- Subprocess

## 9. Execution

Activate the virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Run the modernization pipeline:

```bash
python -m core.orchestrator
```

Run regression tests:

```bash
python -m pytest tests/test_payroll.py -v
```

## 10. Conclusion

The project demonstrates a multi-agent approach to legacy COBOL modernization using analysis, planning, code generation, validation, regression testing, and reflection-based correction.

The implementation uses a custom Python orchestrator and a local LLM to perform the modernization workflow.
