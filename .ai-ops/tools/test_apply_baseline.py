import tempfile, subprocess, unittest
from pathlib import Path
from apply_baseline import apply
class Tests(unittest.TestCase):
    def test_idempotent_no_overwrite(self):
        with tempfile.TemporaryDirectory() as p:
            subprocess.run(["git","init","-q","-b","review/test",p],check=True)
            self.assertEqual([x["status"] for x in apply(p,"main")],["WOULD_CREATE"]*2)
            self.assertEqual([x["status"] for x in apply(p,"main",True)],["CREATED"]*2)
            self.assertEqual([x["status"] for x in apply(p,"main",True)],["PRESERVED"]*2)
            config=Path(p)/".mcp.json"
            config.write_text('{"mcpServers":{},"deny":[],"approvalRequired":false}')
            self.assertEqual(apply(p,"main",True)[0]["status"],"REVIEW_REQUIRED")
            self.assertIn('"deny":[]',config.read_text())
    def test_default_branch_blocked(self):
        with tempfile.TemporaryDirectory() as p:
            subprocess.run(["git","init","-q","-b","main",p],check=True)
            with self.assertRaises(ValueError):apply(p,"main",True)
    def test_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as p:
            (Path(p)/".mcp.json").symlink_to("/tmp/nonexistent")
            with self.assertRaises(ValueError):apply(p,"main")
if __name__=="__main__": unittest.main()
