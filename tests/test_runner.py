import argparse
import io
import os
from contextlib import redirect_stderr, redirect_stdout
import unittest
from unittest.mock import patch

import run


class RunnerTests(unittest.TestCase):
    def test_day_validation(self):
        self.assertEqual(run.parse_day("1"), 1)
        with self.assertRaises(argparse.ArgumentTypeError):
            run.parse_day("13")

    def test_input_can_be_read_from_environment(self):
        args = run.build_parser().parse_args(
            ["run", "--day", "1", "--task", "1", "--input-env", "AOC_TEST_INPUT"]
        )
        with patch.dict(os.environ, {"AOC_TEST_INPUT": "42\n"}):
            self.assertEqual(run.get_input(args), "42\n")

    def test_test_mode_checks_all_templates(self):
        stdout = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(io.StringIO()):
            result = run.main(["test"])
        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().count("PASS "), 24)

    def test_test_mode_checks_selected_repository_fixture(self):
        stdout = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(io.StringIO()):
            result = run.main(["test", "--day", "12", "--task", "2"])
        self.assertEqual(result, 0)
        self.assertEqual(stdout.getvalue().strip(), "PASS day12 part2: 55")

    def test_test_workflow_uses_fixtures_without_puzzle_input(self):
        workflow = run.ROOT / ".github" / "workflows" / "test-solution.yml"
        content = workflow.read_text(encoding="utf-8")
        expected_command = 'run: python run.py test --day "$AOC_DAY" --task "$AOC_TASK"'
        self.assertIn(expected_command, content)
        self.assertNotIn("puzzle_input", content)
        self.assertNotIn("AOC_INPUT", content)

    def test_solve_does_not_log_raw_environment_input(self):
        private_input = "private-puzzle-data"
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.dict(os.environ, {"AOC_TEST_INPUT": private_input}):
            with redirect_stdout(stdout), redirect_stderr(stderr):
                result = run.main(
                    ["run", "--day", "1", "--task", "1", "--input-env", "AOC_TEST_INPUT"]
                )
        self.assertEqual(result, 1)
        self.assertNotIn(private_input, stdout.getvalue() + stderr.getvalue())

    def test_environment_input_is_not_printed_on_missing_variable(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch.dict(os.environ, {}, clear=True):
            with redirect_stdout(stdout), redirect_stderr(stderr):
                result = run.main(
                    ["run", "--day", "1", "--task", "1", "--input-env", "MISSING"]
                )
        self.assertEqual(result, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("environment variable MISSING is not set", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
