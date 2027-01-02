"""Validate documentation-only AEC routing records; no native runtime."""
from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[2]
PINS = {
    "omnibridge-mcp": "ebebd21ac97abde2ed42d90e257c49de2cfaf296",
    "skills": "0e84a1c10e07414867720bc162471ddc62b0aad5",
    "archi-studio": "3a9b421d5ade830b9e73756ad949a6fbf1995501",
    "ECC": "8d676841d8f344e6d352f548e18edc9a955cecd5",
}


class AecRoutingRegistry(unittest.TestCase):
    def test_routes_are_docs_only(self):
        for route in ("archicad", "aec"):
            root = ROOT / ".mcp" / "servers" / route
            self.assertEqual(sorted(p.name for p in root.iterdir()), ["README.md"])
            file = root / "README.md"
            self.assertTrue(file.is_file() and not file.is_symlink())
            text = file.read_text("utf-8")
            for phrase in ("inactive", "NOT TESTED", "no installation", "separate approval"):
                self.assertIn(phrase.lower(), text.lower())
            self.assertNotRegex(text, r"(?im)^\s*(?:pip install|uv run|npm install|git clone|curl|wget)\b")

    def test_canonical_pin_references(self):
        archicad = (ROOT / ".mcp/servers/archicad/README.md").read_text()
        aec = (ROOT / ".mcp/servers/aec/README.md").read_text()
        for repo, sha in PINS.items():
            link = f"https://github.com/lwoityczka-ops/{repo}/commit/{sha}"
            self.assertIn(link, aec)
        for repo in ("omnibridge-mcp", "skills", "ECC"):
            self.assertIn(f"https://github.com/lwoityczka-ops/{repo}/commit/{PINS[repo]}", archicad)

    def test_existing_approval_boundary(self):
        config = json.loads((ROOT / ".mcp.json").read_text())
        self.assertIs(config.get("approvalRequired"), True)
        self.assertIsInstance(config.get("mcpServers"), dict)
        self.assertTrue(isinstance(config.get("deny"), list) and config["deny"])
        self.assertNotIn("aec", config["mcpServers"])
        self.assertNotIn("archicad", config["mcpServers"])


if __name__ == "__main__":
    unittest.main()
