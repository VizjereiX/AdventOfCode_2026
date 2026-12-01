from aoc.solution import Solution
from collections import defaultdict
import logging

class BaseDay1(Solution):
    """ Create a base solution for both parts at once, they are doing the same job, only sorting direction is diffirent"""
    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger
        self.reverse = True
        
    def solve(self, input_text: str, reverse=True) -> int:
        # defaultdict will prevent us from keyerror for non-existing keys
        counts = defaultdict(int)
        for line in self.get_input(input_text):  
            counts[line] += 1
        # we are getting 3 top-frequent or 3 least-frequent based on "reverse"
        counts = sorted(counts.items(), key=lambda x: x[1], reverse=self.reverse)
        return int(counts[0][0]) * int(counts[1][0]) * int(counts[2][0])    

class Part1(BaseDay1):
    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger
        self.reverse = True
        

class Part2(BaseDay1):
    def __init__(self, logger: logging.Logger) -> None:
        self.logger = logger
        self.reverse = False
