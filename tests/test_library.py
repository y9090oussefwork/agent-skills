"""Validate the catalog, skill metadata and local Markdown links."""
import hashlib
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

import yaml

import install

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "skills"


class Library(unittest.TestCase):
    def test_ci_configuration(self):
        workflow = ROOT / ".github/workflows/validate.yml"
        data = yaml.safe_load(workflow.read_text(encoding="utf-8"))
        self.assertIn("push", data["on"])
        self.assertIn("pull_request", data["on"])
        self.assertEqual(data["permissions"], {"contents": "read"})
        for step in data["jobs"]["validate"]["steps"]:
            if "uses" in step:
                self.assertRegex(step["uses"], r"@[0-9a-f]{40}$")

    def test_discovery_and_yaml(self):
        catalog = install.discover(LIBRARY)
        self.assertEqual(set(LIBRARY.rglob("SKILL.md")), {p / "SKILL.md" for p in catalog.values()})
        self.assertFalse(list((ROOT / "standalone").rglob("SKILL.md")))
        for name, folder in catalog.items():
            with self.subTest(skill=name):
                text = (folder / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                header, divider, body = text[4:].partition("\n---\n")
                self.assertTrue(divider and body.strip())
                data = yaml.safe_load(header)
                self.assertEqual(data["name"], name)
                self.assertIsInstance(data["description"], str)
                self.assertTrue(0 < len(data["description"].strip()) <= 1024)
                if "compatibility" in data:
                    self.assertIsInstance(data["compatibility"], str)
                    self.assertLessEqual(len(data["compatibility"]), 500)
                ui = folder / "agents/openai.yaml"
                if ui.exists():
                    labels = yaml.safe_load(ui.read_text(encoding="utf-8"))["interface"]
                    self.assertTrue(labels["display_name"].strip())
                    self.assertTrue(25 <= len(labels["short_description"]) <= 64)
                    if "default_prompt" in labels:
                        self.assertIn("$" + name, labels["default_prompt"])

    def test_internal_links_and_independence(self):
        pages = [*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"),
                 *(ROOT / "standalone").rglob("*.md"), *LIBRARY.rglob("*.md")]
        for page in pages:
            boundary = LIBRARY / page.relative_to(LIBRARY).parts[0] if page.is_relative_to(LIBRARY) else ROOT
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if url.scheme == "https":
                    continue
                with self.subTest(page=page, link=link):
                    self.assertFalse(url.scheme or url.netloc)
                    path = (page.parent / unquote(url.path)).resolve()
                    self.assertTrue(path.is_relative_to(boundary) and path.exists())

    def test_distribution_contents(self):
        for folder in install.discover(LIBRARY).values():
            seen = {}
            for path in install.files(folder):
                self.assertGreater(path.stat().st_size, 0, path)
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                self.assertNotIn(digest, seen, path)
                seen[digest] = path
                self.assertNotIn(path.suffix.lower(), {".key", ".pem", ".pfx", ".bak", ".gz", ".zip"})

    def test_standalone_and_reference_parity(self):
        folder = LIBRARY / "premium-brand-studio"
        short = (ROOT / "standalone/premium-brand-studio.md").read_text(encoding="utf-8")
        full = (folder / "SKILL.md").read_text(encoding="utf-8")
        self.assertEqual(short.split("\n---\n")[0], full.split("\n---\n")[0])
        sources = (folder / "references/sources.md").read_text(encoding="utf-8")
        self.assertEqual(set(re.findall(r"https://[^) ]+", short)), set(re.findall(r"https://[^) ]+", sources)))
        brief = folder / "assets/brief-ar.md"
        self.assertIn("استمارة", brief.read_text(encoding="utf-8"))
