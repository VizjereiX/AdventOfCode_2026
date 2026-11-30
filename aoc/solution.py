from abc import ABC, abstractmethod
from collections.abc import Iterator
import logging


class Solution(ABC):
    """Strategy interface for one Advent of Code task."""

    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger

    @abstractmethod
    def solve(self, input_text: str) -> object:
        """Return the answer for the provided puzzle input."""

    def get_input(self, input_text: str) -> Iterator[str]:
        """Enumerate the non-empty lines of the input string."""
        for line in input_text.splitlines():
            value = line.strip()
            if not value:
                continue           
            yield value


class SumSolution(Solution):
    """Starter algorithm that sums one integer per non-empty input line."""

    def solve(self, input_text: str) -> int:
        values = []
        for line_number, line in enumerate(input_text.splitlines(), start=1):
            value = line.strip()
            if not value:
                continue
            try:
                values.append(int(value))
            except ValueError:
                raise ValueError(
                    f"input line {line_number} must contain an integer"
                ) from None

        result = sum(values)
        self.logger.info("Summed %d values", len(values))
        return result
