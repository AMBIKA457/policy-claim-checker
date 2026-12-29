import unittest
from checker import check_claims
from examples import REFERENCE, CASES


class CheckerTests(unittest.TestCase):
    def test_examples(self):
        for answer, expected in CASES:
            with self.subTest(expected=expected):
                results = check_claims(REFERENCE, answer)
                self.assertEqual(len(results), 1)
                self.assertEqual(results[0]['verdict'], expected)
                print(f"{expected}: {results[0]['verdict']} | {answer}")


if __name__ == '__main__':
    unittest.main(verbosity=2)
