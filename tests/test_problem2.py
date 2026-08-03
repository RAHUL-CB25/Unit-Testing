import unittest

from solutions.problem2 import execute


class TestProblem2(unittest.TestCase):

    def test_matches_won_per_year(self):

        expected = {
            "2015": {
                "Chennai Super Kings": 1,
                "Royal Challengers Bangalore": 1
            },
            "2016": {
                "Kolkata Knight Riders": 1,
                "Rajasthan Royals": 1
            },
            "2017": {
                "Gujarat Titans": 1
            }
        }

        self.assertEqual(execute(), expected)


TestProblem2()
