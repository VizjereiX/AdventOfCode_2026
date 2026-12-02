from aoc.solution import Solution
import logging

class BaseDay2(Solution):
    """ Create a base solution for both parts at once"""
    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger
        self.waypoints = "roygbv"
        
    def solve(self, input_text: str) -> int:
        reponse = []
        for line in self.get_input(input_text):
            reponse.append(str(self.solve_line(line)))
        return "\n".join(reponse)

    def solve_line(self, line: str) -> int:
        length = 0
        current_waypoint = 0
        for char in self.make_line(line):
            char_index = self.waypoints.index(char)
            jump =  char_index - current_waypoint
            if jump <= 0:
                jump += len(self.waypoints)
            current_waypoint = char_index
            length += jump
        return length

    def make_line(self, line: str) -> str:
        return line


class Part1(BaseDay2):
    pass

class Part2(BaseDay2):
    def make_line(self, line: str) -> str:
        new_line = sorted(list(line), key=lambda x: 6 if x == 'r' else self.waypoints.index(x), reverse=True)
        return "".join(new_line)
