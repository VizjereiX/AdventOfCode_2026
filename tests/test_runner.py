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
