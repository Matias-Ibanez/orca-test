import subprocess
import sys
import unittest
from pathlib import Path


class TestCalculatorCLI(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-B", "-m", "calculator_cli", *args],
            cwd=Path(__file__).resolve().parent,
            capture_output=True,
            text=True,
            timeout=10,
        )

    def test_operations_print_numeric_results(self):
        cases = [
            ("add", ("0.1", "0.2"), 0.3),
            ("add", ("1.5", "-2.5e-1"), 1.25),
            ("subtract", ("-2.5", "1.25"), -3.75),
            ("multiply", ("1.5", "2.5"), 3.75),
            ("divide", ("7.5", "2.0"), 3.75),
            ("power", ("9.0", "0.5"), 3.0),
            ("sqrt", ("2.25",), 1.5),
            ("modulo", ("7.5", "-2.0"), -0.5),
        ]
        for command, operands, expected in cases:
            with self.subTest(command=command, operands=operands):
                result = self.run_cli(command, *operands)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, "")
                self.assertAlmostEqual(float(result.stdout.strip()), expected)

    def test_help_lists_subcommands(self):
        result = self.run_cli("--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        for command in ("add", "subtract", "multiply", "divide", "power", "sqrt", "modulo"):
            with self.subTest(command=command):
                self.assertRegex(result.stdout, rf"\b{command}\b")

    def test_sqrt_help(self):
        result = self.run_cli("sqrt", "--help")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertRegex(result.stdout, r"(?m)^usage:.*\bsqrt\b")

    def test_invalid_arguments(self):
        cases = [(), ("unknown",), ("add", "abc", "2"), ("sqrt",), ("sqrt", "4", "2")]
        for command in ("add", "subtract", "multiply", "divide", "power", "modulo"):
            cases.extend([(command, "4"), (command, "4", "2", "1")])

        for args in cases:
            with self.subTest(args=args):
                self.assert_cli_error(*args)

    def test_arithmetic_errors(self):
        cases = [
            ("divide", "7.0", "0"),
            ("modulo", "7.0", "0"),
            ("sqrt", "-1.0"),
            ("power", "-4.0", "0.5"),
            ("power", "0", "-1"),
            ("power", "10", "1000"),
        ]
        for args in cases:
            with self.subTest(args=args):
                self.assert_cli_error(*args)

    def assert_cli_error(self, *args):
        result = self.run_cli(*args)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)
        self.assertNotIn("No module named calculator_cli", result.stderr)


if __name__ == "__main__":
    unittest.main()
