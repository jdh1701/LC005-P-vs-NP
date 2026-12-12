import json
import subprocess
import sys
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class RankEightCertificateTests(unittest.TestCase):
    def test_generator_exact_replay(self):
        subprocess.run(
            [sys.executable, str(ROOT / "experiments" / "generate_rank8_certificate.py"), "--check"],
            check=True,
        )

    def test_partition_is_eight_classes_of_four(self):
        data = json.loads((ROOT / "certificates" / "rank8_coloring.json").read_text())
        self.assertEqual([len(group) for group in data["groups"]], [4] * 8)
        self.assertEqual(len({x for group in data["groups"] for x in group}), 32)

    def test_lean_has_no_placeholders(self):
        source = (ROOT / "lean" / "LC005" / "Rank8Certificate.lean").read_text().lower()
        self.assertNotIn("sorry", source)
        self.assertNotIn("admit", source)
        self.assertNotIn("axiom ", source)


if __name__ == "__main__":
    unittest.main()
