"""Pruebas sin red y sin información personal."""
import itertools
import unittest
from cooperation_lab import Result, Scenario, SCENARIOS, recommend


class CooperationLabTest(unittest.TestCase):
    def test_predefined_scenarios(self):
        expected = {
            "isolated": Result.REVIEW,
            "unverified": Result.REVIEW,
            "corroborated": Result.VERIFY,
            "expired": Result.STANDARD,
            "corrected": Result.STANDARD,
            "unrelated": Result.STANDARD,
            "assistance": Result.ASSIST,
        }
        for scenario, result in expected.items():
            with self.subTest(scenario=scenario):
                self.assertEqual(recommend(SCENARIOS[scenario]), result)

    def test_all_boolean_combinations(self):
        for bits in itertools.product([False, True], repeat=6):
            s = Scenario(*bits)
            result = recommend(s)
            with self.subTest(s=bits):
                if s.affected_person:
                    self.assertEqual(result, Result.ASSIST)
                elif not s.relevant_pattern or not s.current or s.corrected:
                    self.assertEqual(result, Result.STANDARD)
                elif s.official_corroboration and s.editorial_review:
                    self.assertEqual(result, Result.VERIFY)
                else:
                    self.assertEqual(result, Result.REVIEW)

    def test_no_adverse_operation(self):
        self.assertSetEqual(set(Result), {
            Result.STANDARD, Result.REVIEW, Result.VERIFY, Result.ASSIST,
        })
        self.assertFalse(any("bloqueo" in r.value.lower() or "rechazo" in r.value.lower() for r in Result))


if __name__ == "__main__":
    unittest.main(verbosity=2)
