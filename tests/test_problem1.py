import unittest

from solutions.problem1 import execute


class TestProblem1(unittest.TestCase):
    def test_matches_per_year(self):

        expected = {
            "2015": 2,
            "2016": 2,
            "2017": 1
        }

        self.assertEqual(execute(), expected)


TestProblem1()
