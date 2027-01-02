import importlib.util
from pathlib import Path
import unittest

p = Path(__file__).resolve().parents[2] / "safety" / "paid-call-preflight.py"
spec = importlib.util.spec_from_file_location("budget", p)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class BudgetTests(unittest.TestCase):
    def test_cases(self):
        for cost, external, expected in [(0,False,True),(1,False,False),(-1,False,False),(0,True,False),(False,False,False),(None,False,False),("0",False,False),(0,None,False),(0,0,False)]:
            with self.subTest(cost=cost, external=external):
                self.assertIs(gate.check(cost, external), expected)

if __name__ == "__main__":
    unittest.main()
