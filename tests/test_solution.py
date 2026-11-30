import logging
import unittest

from aoc.solution import SumSolution


class SumSolutionTests(unittest.TestCase):
    def setUp(self):
        self.solution = SumSolution(logging.getLogger("test"))

    def test_sums_integer_lines(self):
        self.assertEqual(self.solution.solve("1\n2\n3\n"), 6)

    def test_ignores_blank_lines(self):
        self.assertEqual(self.solution.solve("1\n\n 2 \n"), 3)

    def test_invalid_line_does_not_echo_input(self):
        with self.assertRaisesRegex(ValueError, "input line 2 must contain an integer"):
            self.solution.solve("1\nprivate-puzzle-value\n")
