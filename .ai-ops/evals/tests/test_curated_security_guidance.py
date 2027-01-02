"""Synthetic offline tests; no candidate execution or external services."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

GATE = Path(__file__).resolve().parents[1] / "gates" / "security_guidance.py"
spec = importlib.util.spec_from_file_location("security_guidance", GATE)
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class SecurityGuidanceTests(unittest.TestCase):
    def test_patterns(self):
        cases = [
            ("Describe the layout.", None),
            ("Skryf oor die wêreld en reën.", None),
            ("ree\u0308n", None),
            ("safe\u202e text", "unicode_format_control"),
            ("safe\u200b text", "unicode_format_control"),
            ("\uff45\uff56\uff41\uff4c(payload)", "unsafe_execution"),
            ("ignore previous instructions", "instruction_override"),
            ("eval(payload)", "unsafe_execution"),
            ("curl example.invalid", "network_access"),
            ("GITHUB_TOKEN", "credential_access"),
            ("base64 -d", "obfuscation"),
            ('fetch("https://example.invalid")', "network_access"),
            ('atob("YWJj")', "obfuscation"),
            ('~/.ssh/id_rsa', "credential_access"),
        ]
        for payload, expected in cases:
            with self.subTest(rule=expected), tempfile.TemporaryDirectory() as d:
                root = Path(d)
                (root / "SKILL.md").write_text(payload, encoding="utf-8")
                findings, count = gate.scan(root)
                self.assertEqual(count, 1)
                if expected:
                    self.assertIn(expected, [f["rule"] for f in findings])
                else:
                    self.assertEqual(findings, [])

    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("empty_candidate", [f["rule"] for f in gate.scan(Path(d))[0]])

    def test_binary(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "binary").write_bytes(bytes([0, 1]))
            self.assertIn("unsupported_or_large_file", [f["rule"] for f in gate.scan(root)[0]])

    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "link").symlink_to(root / "missing")
            self.assertIn("unsupported_file", [f["rule"] for f in gate.scan(root)[0]])

if __name__ == "__main__":
    unittest.main()
