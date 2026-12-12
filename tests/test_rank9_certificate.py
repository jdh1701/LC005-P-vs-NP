import itertools
import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class RankNineCertificateTests(unittest.TestCase):
    def test_scaled_integer_certificate(self):
        data = json.loads((ROOT / "certificates" / "rank9_rational.json").read_text())
        common = int(data["common_denominator"])
        scale = [int(x) for x in data["coordinate_scales"]]
        u = [[int(x) for x in row] for row in data["u_integer"]]
        v = [[int(x) for x in row] for row in data["v_integer"]]
        seqs = list(itertools.product(range(2), repeat=3))
        coords = list(itertools.product(seqs, seqs))
        checked = 0
        for i, (_a, d) in enumerate(coords):
            for j, (ap, _dp) in enumerate(coords):
                if sum(x != y for x, y in zip(ap, d)) > 1:
                    got = sum(scale[k] * u[i][k] * v[k][j] for k in range(9))
                    self.assertEqual(got, common * int(i == j))
                    checked += 1
        self.assertEqual(checked, 2048)

    def test_rank_nine_lean_has_no_placeholders(self):
        source = (ROOT / "lean" / "LC005" / "Rank9Certificate.lean").read_text().lower()
        self.assertNotIn("sorry", source)
        self.assertNotIn("admit", source)
        self.assertNotIn("axiom ", source)


if __name__ == "__main__":
    unittest.main()
