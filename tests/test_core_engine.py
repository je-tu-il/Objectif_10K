import unittest
from core_engine import simulate_saas_metrics

class TestObjectif10K(unittest.TestCase):
    def test_simulation(self):
        sim = simulate_saas_metrics(200, 0.20, 29.99, 0.02, 12)
        self.assertGreater(sim["final_mrr"], 200 * 29.99)
        self.assertEqual(len(sim["projection"]), 12)

if __name__ == "__main__":
    unittest.main()
