import argparse
import io
import os
from pathlib import Path
import tempfile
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

    def test_parts_use_independent_expected_responses(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            day_dir = Path(temporary_directory) / "day01"
            day_dir.mkdir()
            (day_dir / "input.txt").write_text("shared fixture\n", encoding="utf-8")
            (day_dir / "part1_response.txt").write_text("first answer\n", encoding="utf-8")
            (day_dir / "part2_response.txt").write_text("second answer\n", encoding="utf-8")

            class FixtureSolution:
                def __init__(self, answer):
                    self.answer = answer

                def solve(self, input_text):
                    self.asserted_input = input_text
                    return self.answer

            solutions = {
                1: FixtureSolution("first answer"),
                2: FixtureSolution("second answer"),
            }
            stdout = io.StringIO()
            with patch.object(run, "TASKS_DIR", Path(temporary_directory)), patch.object(
                run, "load_solution", side_effect=lambda day, task, logger: solutions[task]
            ), redirect_stdout(stdout):
                result = run.run_tests(1, None, run.logging.getLogger("test"))

            self.assertTrue(result)
            self.assertEqual(stdout.getvalue().splitlines(), [
                "PASS day01 part1: first answer",
                "PASS day01 part2: second answer",
            ])
            self.assertEqual(solutions[1].asserted_input, "shared fixture\n")
            self.assertEqual(solutions[2].asserted_input, "shared fixture\n")

    def test_task_specific_input_overrides_shared_input(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            day_dir = Path(temporary_directory) / "day01"
            day_dir.mkdir()
            (day_dir / "input.txt").write_text("shared fixture", encoding="utf-8")
            (day_dir / "part2_input.txt").write_text("part two fixture", encoding="utf-8")
            with patch.object(run, "TASKS_DIR", Path(temporary_directory)):
                part1_args = run.build_parser().parse_args(
                    ["run", "--day", "1", "--task", "1"]
                )
                part2_args = run.build_parser().parse_args(
                    ["run", "--day", "1", "--task", "2"]
                )
                self.assertEqual(run.get_input(part1_args), "shared fixture")
                self.assertEqual(run.get_input(part2_args), "part two fixture")

    def test_test_workflow_uses_fixtures_without_puzzle_input(self):
        workflow = run.ROOT / ".github" / "workflows" / "test-solution.yml"
        content = workflow.read_text(encoding="utf-8")
        expected_command = 'run: python run.py test --day "$AOC_DAY" --task "$AOC_TASK"'
        self.assertIn(expected_command, content)
        self.assertNotIn("puzzle_input", content)
        self.assertNotIn("AOC_INPUT", content)

    def test_actions_install_only_the_selected_days_requirements(self):
        workflows = (
            run.ROOT / ".github" / "workflows" / "test-solution.yml",
            run.ROOT / ".github" / "workflows" / "run-solution.yml",
        )
        install_command = (
            'run: python -m pip install -r '
            '"tasks/day$(printf \'%02d\' "$AOC_DAY")/requirements.txt"'
        )
        for workflow in workflows:
            with self.subTest(workflow=workflow.name):
                content = workflow.read_text(encoding="utf-8")
                self.assertIn(install_command, content)

        for day in range(1, 13):
            with self.subTest(day=day):
                requirements = run.fixture_path(day, "requirements.txt")
                self.assertTrue(requirements.is_file())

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
