import unittest
from vial_aliquot_planner import calculate_stock, plan_aliquots, serial_dilution

class TestPlanner(unittest.TestCase):
    def test_all(self):
        self.assertEqual(calculate_stock(10.0, 2.0)["concentration_ug_per_ml"], 5000.0)
        self.assertEqual(plan_aliquots(10.0, 2.0, 100.0, 50.0)["aliquot_count"], 19)
        self.assertEqual(serial_dilution(5000.0, 10.0, 1000.0, 3)[2]["concentration_ug_per_ml"], 5.0)

if __name__ == "__main__":
    unittest.main()
