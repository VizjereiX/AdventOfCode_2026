from aoc.solution import Solution
from collections import defaultdict
import logging

class Part1(Solution):
    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger
        self.grid = []

    def solve(self, input_text: str) -> str:
        responses  = []
        for line in self.get_input(input_text):
            if line.startswith("="):
                responses.append(self.solve_grid())
                continue
            self.grid.append(list(line))
        if len(self.grid) > 0:
            responses.append(self.solve_grid())
        return "\n".join(str(r) for r in responses)

    def clear_grid(self) -> None    :
        self.grid = []

    def solve_grid(self) -> int:
        rows = len(self.grid)
        cols = len(self.grid[0])
        count = 0

        for r in range(rows-1):
            for c in range(cols-1):
                if self.grid[r][c] != "#":
                    continue
                for w in range(1, cols):
                    if r + w >= rows or c + w >= cols:
                        break
                    self.logger.debug(f"Checking square with top-left corner at ({r}, {c}) and width {w}")
                    self.logger.debug(f"# {self.grid[r][c+w]}\n{self.grid[r+w][c]} {self.grid[r+w][c+w]}")
                    if self.grid[r][c+w] != "#":
                        continue
                    if self.grid[r+w][c] != "#":
                        continue
                    if self.grid[r+w][c+w] != "#":
                        continue
                    
                    self.logger.debug(f"Got square at ({r}, {c}) with width {w}!\n")
                    count = count + 1

        self.logger.info(f"Number of squares: {count}")
        self.clear_grid()
        return count

class Part2(Solution):
    def solve(self, input_text: str) -> str:
        return ""
