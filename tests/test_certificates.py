from pathlib import Path
import unittest

import sympy as sp

from experiments.generate_certificates import rank_factorization, symmetric_completion


class CertificateTests(unittest.TestCase):
    def test_q3_exact_rank_and_factorization(self):
        matrix = symmetric_completion(3)
        left, right = rank_factorization(matrix)
        self.assertEqual(matrix.rank(), 10)
        self.assertEqual(left * right, matrix)


    def test_generated_lean_has_no_placeholders(self):
        source = (Path(__file__).parents[1] / "lean" / "LC005" / "RankCertificates.lean").read_text()
        lowered = source.lower()
        self.assertNotIn("sorry", lowered)
        self.assertNotIn("admit", lowered)
        self.assertNotIn("axiom ", lowered)


if __name__ == "__main__":
    unittest.main()
