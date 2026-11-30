import argparse
import importlib
import logging
import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
TASKS_DIR = ROOT / "tasks"
TASK_NUMBERS = (1, 2)


def parse_day(value: str) -> int:
    try:
        day = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("day must be a number from 1 to 12") from None
    if not 1 <= day <= 12:
        raise argparse.ArgumentTypeError("day must be a number from 1 to 12")
    return day


def add_selection_arguments(parser: argparse.ArgumentParser, required: bool) -> None:
    parser.add_argument("--day", type=parse_day, required=required, help="day number (1-12)")
    parser.add_argument("--task", type=int, choices=TASK_NUMBERS, required=required,
                        help="task number (1 or 2)")


def add_input_arguments(parser: argparse.ArgumentParser) -> None:
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--input-file", type=Path, help="read puzzle input from a file")
    group.add_argument(
        "--input-env",
        metavar="VARIABLE",
        help="read puzzle input from an environment variable without writing it to disk",
    )


def load_solution(day: int, task: int, logger: logging.Logger):
    module = importlib.import_module(f"tasks.day{day:02d}")
    solution_type = getattr(module, f"Part{task}")
    return solution_type(logger)


def fixture_path(day: int, name: str) -> Path:
    return TASKS_DIR / f"day{day:02d}" / name


def task_fixture_path(day: int, task: int, kind: str) -> Path:
    task_path = fixture_path(day, f"part{task}_{kind}.txt")
    if kind == "input" and not task_path.exists():
        return fixture_path(day, "input.txt")
    return task_path


def selected_tasks(day: int | None, task: int | None):
    days = (day,) if day is not None else range(1, 13)
    for selected_day in days:
        tasks = (task,) if task is not None else TASK_NUMBERS
        for selected_task in tasks:
            yield selected_day, selected_task


def run_tests(day: int | None, task: int | None, logger: logging.Logger) -> bool:
    passed = True
    for selected_day, selected_task in selected_tasks(day, task):
        input_text = task_fixture_path(selected_day, selected_task, "input").read_text(
            encoding="utf-8"
        )
        expected = task_fixture_path(selected_day, selected_task, "response").read_text(
            encoding="utf-8"
        ).strip()
        solution = load_solution(selected_day, selected_task, logger)
        actual = str(solution.solve(input_text)).strip()
        label = f"day{selected_day:02d} part{selected_task}"
        if actual == expected:
            print(f"PASS {label}: {actual}")
        else:
            print(f"FAIL {label}: expected {expected}, got {actual}", file=sys.stderr)
            passed = False
    return passed


def get_input(args: argparse.Namespace) -> str:
    if args.input_env:
        if args.input_env not in os.environ:
            raise ValueError(f"environment variable {args.input_env} is not set")
        return os.environ[args.input_env]

    path = args.input_file or task_fixture_path(args.day, args.task, "input")
    return path.read_text(encoding="utf-8")


def run_solution(args: argparse.Namespace, logger: logging.Logger) -> None:
    solution = load_solution(args.day, args.task, logger)
    print(solution.solve(get_input(args)))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run Advent of Code solutions.")
    modes = parser.add_subparsers(dest="mode", required=True)

    test_parser = modes.add_parser("test", help="check the sample fixtures")
    add_selection_arguments(test_parser, required=False)

    run_parser = modes.add_parser("run", help="run one day and task")
    add_selection_arguments(run_parser, required=True)
    add_input_arguments(run_parser)

    full_parser = modes.add_parser("full", help="test, then run one day and task")
    add_selection_arguments(full_parser, required=True)
    add_input_arguments(full_parser)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logger = logging.getLogger("aoc")
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    if args.mode == "test":
        return 0 if run_tests(args.day, args.task, logger) else 1

    if args.mode == "full" and not run_tests(args.day, args.task, logger):
        return 1
    try:
        run_solution(args, logger)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
