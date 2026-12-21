
from agents.analyzer import AnalyzerAgent
from agents.migration_planner import MigrationPlanner
from agents.code_generator import CodeGeneratorAgent
from agents.test_synthesis import TestSynthesisAgent
from agents.reflection import ReflectionAgent

import os
import subprocess
import sys
import inspect
import re
import ast
import importlib.util

from core.state import RetrofitState


def clean_python_code(code):

    code = re.sub(
        r"```(?:python)?",
        "",
        code,
        flags=re.IGNORECASE
    )

    code = re.sub(r"```", "", code)

    lines = code.splitlines()

    start_index = next(
        (
            i for i, line in enumerate(lines)
            if line.strip().startswith(("import ", "from "))
        ),
        None
    )

    if start_index is None:
        raise ValueError("No Python code found")

    lines = lines[start_index:]

    while lines:
        candidate = "\n".join(lines).strip()

        try:
            ast.parse(candidate)
            return candidate

        except SyntaxError:
            lines.pop()

    raise ValueError("Generated Python code is invalid")


def clean_test_code(test_code):
    return clean_python_code(test_code)


class RetrofitOrchestrator:

    def __init__(self):

        self.analyzer = AnalyzerAgent()
        self.planner = MigrationPlanner()
        self.generator = CodeGeneratorAgent()
        self.test_synthesizer = TestSynthesisAgent()
        self.reflector = ReflectionAgent()

        self.state = RetrofitState()

    def load_fallback_code(self):

        fallback_path = "outputs/payroll.py"

        if not os.path.exists(fallback_path):
            raise FileNotFoundError(
                "Previously generated Python code is not available."
            )

        with open(fallback_path, "r", encoding="utf-8") as file:
            return file.read()

    def load_fallback_tests(self):

        fallback_path = "tests/test_payroll_fallback.py"

        if not os.path.exists(fallback_path):
            raise FileNotFoundError(
                "Validated fallback test file is not available."
            )

        with open(fallback_path, "r", encoding="utf-8") as file:
            return file.read()

    def save_python_code(self):

        ast.parse(self.state.python_code)

        with open(
            "outputs/payroll.py",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(self.state.python_code)

        print("Python file saved!")

    def save_test_code(self):

        with open(
            "tests/test_payroll.py",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(self.state.test_code)

        print("Test file saved!")

    def inspect_functions(self):

        spec = importlib.util.spec_from_file_location(
            "payroll",
            "outputs/payroll.py"
        )

        payroll = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(payroll)

        function_details = {}

        for name, function in inspect.getmembers(
            payroll,
            inspect.isfunction
        ):

            function_details[name] = inspect.signature(function)

        return function_details

    def generate_tests(
        self,
        function_details,
        reflection_feedback=""
    ):

        try:

            test_code = self.test_synthesizer.generate_tests(
                self.state.python_code,
                function_details,
                reflection_feedback
            )

            return clean_test_code(test_code)

        except Exception as e:

            print("Test Synthesis Agent unavailable:", e)
            print("Using validated payroll tests.")

            return clean_test_code(
                self.load_fallback_tests()
            )

    def run_pytest(self):

        env = os.environ.copy()

        env["PYTHONPATH"] = (
            os.path.abspath(".")
            + os.pathsep
            + os.path.abspath("outputs")
            + os.pathsep
            + env.get("PYTHONPATH", "")
        )

        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "tests/test_payroll.py",
                "-v"
            ],
            capture_output=True,
            text=True,
            env=env
        )

        return result

    def run(self, cobol_file):

        os.makedirs("outputs", exist_ok=True)
        os.makedirs("tests", exist_ok=True)

        # STEP 1: Read COBOL source

        with open(cobol_file, "r", encoding="utf-8") as file:
            self.state.cobol_code = file.read()

        # STEP 2: Analyzer Agent

        self.state.analysis = self.analyzer.analyze(
            self.state.cobol_code
        )

        print("Analysis completed!")

        # STEP 3: Migration Planner

        self.state.migration_plan = self.planner.plan_migration(
            self.state.analysis
        )

        print("Migration plan completed!")

        # STEP 4: Initial Code Generation

        try:

            generated_code = self.generator.generate_code(
                self.state.analysis,
                self.state.migration_plan
            )

            self.state.python_code = clean_python_code(
                generated_code
            )

            print("Python code generated!")

        except Exception as e:

            print("Code Generator unavailable or invalid:", e)
            print("Using previously generated Python code.")

            self.state.python_code = clean_python_code(
                self.load_fallback_code()
            )

        self.save_python_code()

        # STEP 5: Inspect generated functions

        function_details = self.inspect_functions()

        # STEP 6: Generate regression tests

        self.state.test_code = self.generate_tests(
            function_details
        )

        print("Test cases generated!")

        self.save_test_code()

        # STEP 7: Initial pytest execution

        print("\nRunning initial regression tests...")

        result = self.run_pytest()

        self.state.test_results = (
            result.stdout + result.stderr
        )

        print(self.state.test_results)

        if result.returncode == 0:

            self.state.status = "completed"

        else:

            self.state.status = "failed"

            # STEP 8: Reflection Agent

            try:

                self.state.reflection_feedback = (
                    self.reflector.reflect(
                        self.state.test_results
                    )
                )

                print("Reflection completed!")
                print(self.state.reflection_feedback)

            except Exception as e:

                print("Reflection Agent unavailable:", e)

                self.state.reflection_feedback = (
                    "Fix the errors shown in the pytest output. "
                    "Preserve the official COBOL business rules."
                )

            # STEP 9: Regenerate Python code using feedback

            self.state.retry_count += 1

            if self.state.retry_count <= 1:

                print("\nRetrying code generation using reflection feedback...")

                try:

                    corrected_code = self.generator.generate_code(
                        self.state.analysis,
                        self.state.migration_plan,
                        self.state.reflection_feedback
                    )

                    self.state.python_code = clean_python_code(
                        corrected_code
                    )

                    self.save_python_code()

                    # Re-inspect corrected Python code

                    function_details = self.inspect_functions()

                    # Regenerate tests

                    self.state.test_code = self.generate_tests(
                        function_details,
                        self.state.reflection_feedback
                    )

                    print("Updated test cases generated!")

                    self.save_test_code()

                    # Run tests again

                    print("\nRunning retry regression tests...")

                    retry_result = self.run_pytest()

                    self.state.test_results = (
                        retry_result.stdout
                        + retry_result.stderr
                    )

                    print(self.state.test_results)

                    if retry_result.returncode == 0:

                        self.state.status = "completed"

                    else:

                        self.state.status = "failed"

                except Exception as e:

                    print("Self-correction retry failed:", e)
                    self.state.status = "failed"

        # STEP 10: Final status

        if self.state.status == "failed":

            self.state.error = (
                "Tests failed even after one self-correction retry."
            )

        else:

            self.state.error = None

        return self.state


if __name__ == "__main__":

    orchestrator = RetrofitOrchestrator()

    final_state = orchestrator.run(
        "benchmark/payroll.cob"
    )

    print("\nFinal Status:", final_state.status)
