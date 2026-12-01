from aoc.solution import Solution
from collections import defaultdict


class Part1(Solution):
    def solve(self, input_text: str) -> int:
        counts = defaultdict(int)
        for line in self.get_input(input_text):  
            counts[line] += 1
        counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        return int(counts[0][0]) * int(counts[1][0]) * int(counts[2][0])    
        

class Part2(Solution):
    def solve(self, input_text: str) -> int:
        counts = defaultdict(int)
        for line in self.get_input(input_text):  
            counts[line] += 1
        counts = sorted(counts.items(), key=lambda x: x[1])
        return int(counts[0][0]) * int(counts[1][0]) * int(counts[2][0])    
