from typing import Any, Generator

from aoc.solution import Solution
import logging

class Day3Base(Solution):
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

    def point_in_grid(self, r: int, c: int) -> bool:
        return 0 <= r < len(self.grid) and 0 <= c < len(self.grid[0])

    def get_square_coord(self, r: int, c: int, w: int) -> Generator[tuple[Any, Any, Any, Any]]:
        candidate = ((r, c), (r, c + w), (r + w, c), (r + w, c + w))
        for r_coord, c_coord in candidate:
            if not self.point_in_grid(r_coord, c_coord):
                return
        yield candidate

    def solve_grid(self) -> int:
        rows = len(self.grid)
        cols = len(self.grid[0])
        count = 0

        for r in range(rows-1):
            for c in range(cols-1):
                if self.grid[r][c] != "#":
                    continue
                for w in range(1, cols):
                    for coord in self.get_square_coord(r, c, w):
                        top_left, top_right, bottom_left, bottom_right = coord
                        if self.grid[top_left[0]][top_left[1]] != "#":
                            continue
                        self.logger.info(f"Checking square with top-left corner at ({top_left[0]}, {top_left[1]}) and width {w}")
                        self.logger.info(f"{self.grid[top_left[0]][top_left[1]]} {self.grid[top_right[0]][top_right[1]]}\n{self.grid[bottom_left[0]][bottom_left[1]]} {self.grid[bottom_right[0]][bottom_right[1]]}")

                        for cd in coord:
                            if self.grid[cd[0]][cd[1]] != "#":
                                break
                        else:
                            self.logger.debug(f"Got square at ({r}, {c}) with width {w}!\n")
                            count = count + 1
                            continue
                    

        self.logger.info(f"Number of squares: {count}")
        self.clear_grid()
        return count

class Part1(Day3Base):
    pass

class Part2(Day3Base):
    def get_square_coord(self, r: int, c: int, w: int) -> Generator[tuple[Any, Any, Any, Any]]:
        for diff in range(len(self.grid[0])):
            candidate = ((r, c + diff), (r + diff, c + w - diff), (r + w - diff, c), (r + w, c + w - diff))
            for r_coord, c_coord in candidate:
                if not self.point_in_grid(r_coord, c_coord):
                    break
            else:
                yield candidate
        
