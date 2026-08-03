import unittest

from solutions.problem4 import execute


class TestProblem4(unittest.TestCase):

    def test_top_economical_bowlers(self):

        expected = {
            "Zaheer Khan": 22.0,
            "Ashish Nehra": 24.0
        }

        self.assertEqual(execute(), expected)


TestProblem4()