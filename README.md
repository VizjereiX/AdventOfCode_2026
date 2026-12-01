# Advent of Code 2026

Each task is a solution class in `tasks/dayNN/__init__.py`. Classes implement the
`Solution` strategy interface and receive a standard Python logger in their
constructor. `SumSolution` is the starter algorithm; replace or subclass it
with the algorithm for the puzzle.

## Run locally

Python 3.10 or later is required; the runner uses only the standard library.

```text
python run.py test
python run.py test --day 1 --task 1
python run.py run --day 1 --task 1
python run.py run --day 1 --task 1 --input-file path/to/input.txt
python run.py full --day 1 --task 1 --input-file path/to/input.txt
python -m unittest discover
```

Each day has a shared `input.txt`, plus a separate `part1_response.txt` and
`part2_response.txt`. Add `part1_input.txt` or `part2_input.txt` only when a
task needs a different fixture; otherwise both tasks use the shared input.
`test` compares each task's result with its own response file. `run` defaults
to that task's input fixture, and `full` tests against its fixtures before
running with the selected input. Puzzle input is read in memory and is not
copied into a fixture or output file. Use `--input-env VARIABLE` to read it
directly from an environment variable.

Each day has its own `tasks/dayNN/requirements.txt`. Add external Python
packages used by that day's solution there, one package per line (pin versions
when reproducibility matters). Both GitHub Actions workflows install only the
selected day's requirements; the starter manifests are empty, so no additional
packages are installed until needed.

## Run from GitHub Actions

The **Check Python syntax** workflow runs automatically on pushes and pull
requests. It compiles the repository's Python sources with Python 3.12, without
installing any third-party packages.

For a fixture test, open **Actions → Test Advent of Code solution → Run
workflow** and select a day and task. This test action has no puzzle-input
field: it reads the selected task's committed input and response fixtures and
runs `python run.py test --day DAY --task TASK`.

To solve with your puzzle input, open **Actions → Solve Advent of Code solution
→ Run workflow**, select a day and task, and paste the input into `Puzzle
input`. The solve workflow passes it as the step-scoped `AOC_INPUT`
environment variable; the runner does not write it to a file, artifact,
cache, or log. The variable disappears with the job. Both workflows have
read-only repository permissions.

GitHub retains workflow-dispatch event data as run metadata and makes it
available to people who can access that run. Do not enter data that must not
be retained by GitHub; for sensitive data, run locally with `--input-env`.
