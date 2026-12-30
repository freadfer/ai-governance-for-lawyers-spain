"""Comprueba que los enlaces internos existen y que cada documento se alcanza desde el README."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\((?!https?:|mailto:|#)([^)#\s]+)")


class Enlaces(unittest.TestCase):
    def test_enlaces_internos(self):
        for page in ROOT.rglob("*.md"):
            for link in LINK.findall(page.read_text(encoding="utf-8")):
                with self.subTest(f"{page.relative_to(ROOT)}: {link}"):
                    self.assertTrue((page.parent / link).exists())

    def test_todo_enlazado_desde_el_readme(self):
        linked = set(LINK.findall((ROOT / "README.md").read_text(encoding="utf-8")))
        for folder in ("docs", "templates", "examples"):
            for page in (ROOT / folder).glob("*.md"):
                with self.subTest(page.name):
                    self.assertIn(f"{folder}/{page.name}", linked)


if __name__ == "__main__":
    unittest.main()
