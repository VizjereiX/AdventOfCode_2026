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

`run` defaults to that day's dummy `input.txt`. `full` first checks the
selected task against `response.txt`, then runs it with the chosen input.
Puzzle input is read in memory and is not copied into a fixture or output file.
Use `--input-env VARIABLE` to read it directly from an environment variable.

## Run from GitHub Actions

Open **Actions → Run Advent of Code solution → Run workflow**, select a day
and task, and paste the input into `Puzzle input`. The workflow passes the
value as the step-scoped `AOC_INPUT` environment variable; the runner does not
write it to a file, artifact, cache, or log. The variable disappears with the
job. The workflow has read-only repository permissions.

GitHub retains workflow-dispatch event data as run metadata and makes it
available to people who can access that run. Do not enter data that must not
be retained by GitHub; for sensitive data, run locally with `--input-env`.
