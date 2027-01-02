import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

GATE = Path(__file__).resolve().parents[2] / "safety" / "check-mcp-policy.py"

class MCPTests(unittest.TestCase):
    def test_policy(self):
        valid = {"deny":["*"], "approvalRequired":True, "mcpServers":{}}
        cases = [(valid,0), ({**valid,"deny":[]},1), ({**valid,"approvalRequired":False},1), ({**valid,"approvalRequired":1},1), ({**valid,"mcpServers":[]},1), ({},1), ([],1)]
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "policy.json"
            for data, expected in cases:
                with self.subTest(data=data):
                    p.write_text(json.dumps(data))
                    r = subprocess.run([sys.executable,"-I",str(GATE),str(p)],capture_output=True,text=True,timeout=10)
                    self.assertEqual(r.returncode,expected)
                    self.assertIs(json.loads(r.stdout)["runtime_enforcement_verified"],False)
            p.write_text("{")
            self.assertEqual(subprocess.run([sys.executable,"-I",str(GATE),str(p)],capture_output=True,timeout=10).returncode,1)

if __name__ == "__main__":
    unittest.main()
