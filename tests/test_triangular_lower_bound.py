import sys
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

from triangular_lower_bound import (
    maximum_triangular_witness_length,
    verify_anchor,
)


class TriangularLowerBoundTests(unittest.TestCase):
    def test_anchor_is_unit_upper_triangular_on_fixed_entries(self):
        verify_anchor()

    def test_this_witness_method_stops_at_eight(self):
        self.assertEqual(maximum_triangular_witness_length(), 8)


if __name__ == "__main__":
    unittest.main()
