import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2] / "safety"
spec = importlib.util.spec_from_file_location("assessment", ROOT / "check-curated-assessment.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class AssessmentTests(unittest.TestCase):
    def test_evidence(self):
        data = json.loads((ROOT / "curated-assessment.template.json").read_text())
        self.assertFalse(gate.check(data))
        data["candidate"].update(team=3,name="Taste",upstream="https://example.invalid/repo",revision="a"*40,sha256="b"*64)
        data["assessment"].update(license="MIT",license_compatible=True,dependency_inventory="synthetic",security_evidence="synthetic",rollback="synthetic",estimated_additional_cost_zar=0)
        data["review"].update(implementer="synthetic-a",independent_reviewer="synthetic-b")
        self.assertTrue(gate.check(data))
        cases = [
            ("candidate","revision","main"),
            ("candidate","name","Unregistered synthetic tool"),
            ("candidate","team",4),
            ("candidate","sha256","invalid"),
            ("candidate","upstream","http://example.invalid"),
            ("candidate","upstream","https://user@example.invalid"),
            ("assessment","license_compatible",False),
            ("assessment","estimated_additional_cost_zar",1),
            ("assessment","estimated_additional_cost_zar",False),
            ("assessment","network_scope",["external"]),
            ("assessment","data_scope",["production"]),
            ("review","independent_reviewer"," SYNTHETIC-A "),
            ("review","owner_decision","approved"),
        ]
        for section,key,value in cases:
            with self.subTest(section=section,key=key,value=value):
                changed = copy.deepcopy(data)
                changed[section][key] = value
                self.assertFalse(gate.check(changed))
        for key in ("activation_authorized","release_authorized"):
            changed = copy.deepcopy(data)
            changed[key] = True
            self.assertFalse(gate.check(changed))

if __name__ == "__main__":
    unittest.main()
