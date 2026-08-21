import unittest

from solutions.problem3 import execute


class TestProblem3(unittest.TestCase):

    def test_extra_runs(self):

        expected = {
            "Royal Challengers Bangalore": 1,
            "Kolkata Knight Riders": 0
        }

        self.assertEqual(execute(), expected)


TestProblem3()
