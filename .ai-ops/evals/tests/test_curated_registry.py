import copy
import importlib.util
import json
from pathlib import Path
import unittest

SAFETY = Path(__file__).resolve().parents[2] / "safety"
spec = importlib.util.spec_from_file_location("registry", SAFETY / "check-curated-registry.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class RegistryTests(unittest.TestCase):
    def test_registry(self):
        data = json.loads((SAFETY / "curated-tool-registry.json").read_text())
        self.assertTrue(gate.check(data))
        mutations = [
            lambda d: d.update(default_activation=True),
            lambda d: d.update(additional_budget_zar=1),
            lambda d: d.update(additional_budget_zar=False),
            lambda d: d.update(schema_version=2),
            lambda d: d.update(schema_version=True),
            lambda d: d["entries"][0].update(approval_pr="synthetic"),
            lambda d: d["entries"][0].update(scan_evidence="synthetic"),
            lambda d: d["entries"][0].pop("approval_pr"),
            lambda d: d["entries"][0].update(team=11, name="synthetic misplaced candidate"),
            lambda d: d["entries"].pop(),
            lambda d: d["entries"].__setitem__(1, copy.deepcopy(d["entries"][0])),
            lambda d: d["entries"][0].update(activation=True),
            lambda d: d["entries"][0].update(status="approved"),
            lambda d: d["entries"][0].update(team=12),
            lambda d: d["entries"][0].update(name=""),
        ]
        for i, mutate in enumerate(mutations):
            with self.subTest(case=i):
                candidate = copy.deepcopy(data)
                mutate(candidate)
                self.assertFalse(gate.check(candidate))

if __name__ == "__main__":
    unittest.main()
