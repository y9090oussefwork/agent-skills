"""Exercise the public CLI against disposable homes and a two-skill checkout."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import install

REPO = Path(__file__).resolve().parents[1]
NAME = "premium-brand-studio"


def link_directory(link, folder):
    if os.name == "nt":
        subprocess.run(["cmd.exe", "/d", "/c", "mklink", "/J", str(link), str(folder)],
                       capture_output=True, check=True)
    else:
        link.symlink_to(folder, target_is_directory=True)


class Install(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.home = root / "home"
        self.project = root / "مشروع جديد"
        self.library = root / "skills"
        self.script = root / "install.py"
        self.home.mkdir()
        self.project.mkdir()
        shutil.copy2(REPO / "install.py", self.script)
        shutil.copytree(REPO / "skills" / NAME, self.library / NAME)
        self.extra = self.library / "second-skill"
        self.extra.mkdir()
        (self.extra / "SKILL.md").write_text(
            "---\nname: second-skill\ndescription: Test fixture\n---\n\nTest only.\n", encoding="utf-8")

    def cli(self, *args, code=0):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home), PYTHONUTF8="1")
        proc = subprocess.run([sys.executable, "-B", str(self.script), *map(str, args)],
                              cwd=self.project, capture_output=True, encoding="utf-8", env=env)
        self.assertEqual(proc.returncode, code, proc.stderr)
        return proc.stdout

    def test_list_and_preview(self):
        self.assertEqual(set(self.cli("--list").splitlines()), {NAME, "second-skill"})
        self.assertEqual(self.cli("all", "--project", ".", "--all", "--dry-run").count("Would copy"), 4)
        self.assertFalse(any(self.project.iterdir()))

    def test_personal_single_skill(self):
        self.cli("antigravity", "--personal", "--skill", NAME)
        target = self.home / ".agents/skills" / NAME
        self.assertTrue((target / "references/tools.md").is_file())
        self.assertFalse((target.parent / "second-skill").exists())
        self.assertFalse(any(self.project.iterdir()))

    def test_explicit_batch_and_all(self):
        self.cli("claude", "--project", ".", "--skill", NAME, "second-skill", "--skill", NAME)
        self.cli("all", "--user", "--all")
        for base in (self.project / ".claude", self.home / ".agents", self.home / ".claude"):
            for skill in self.library.iterdir():
                target = base / "skills" / skill.name
                for path in install.files(skill):
                    self.assertEqual(path.read_bytes(), (target / path.relative_to(skill)).read_bytes())
        self.assertFalse((self.project / ".agents").exists())

    def test_conflict_in_last_destination_stops_batch(self):
        old = self.project / ".claude/skills/second-skill"
        old.mkdir(parents=True)
        existing = old / "SKILL.md"
        existing.write_bytes(b"my local changes")
        self.cli("all", "--project", ".", "--all", code=2)
        self.assertEqual(existing.read_bytes(), b"my local changes")
        self.assertFalse((self.project / ".agents").exists())
        self.assertFalse((old.parent / NAME).exists())

    def test_invalid_selection_does_not_install(self):
        for args in ([], ["--skill", NAME, "../other"], ["--all", "--skill", NAME],
                     ["--skill", "missing"], ["--skill", str(self.home)]):
            self.cli("codex", "--project", ".", *args, code=2)
        self.cli("codex", "--project", self.extra, "--all", code=2)
        self.cli("claude", "--project", "missing", "--all", code=2)
        self.assertFalse(any(self.project.iterdir()))

    def test_reject_destination_link_or_junction(self):
        link_directory(self.project / ".agents", self.home)
        self.cli("codex", "--project", ".", "--all", code=2)
        self.assertFalse(any(self.home.iterdir()))

    def test_reject_linked_source_and_private_inputs(self):
        (self.extra / ".env.local").write_bytes(b"synthetic")
        self.cli("all", "--project", ".", "--all", code=2)
        link_directory(self.library / NAME / "redirect", self.home)
        self.cli("codex", "--project", ".", "--skill", NAME, code=2)
        self.assertFalse(any(self.project.iterdir()))

    def test_interrupted_copy_is_not_published(self):
        with patch.object(shutil, "copy2", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                install.install(self.extra, self.project, "codex", False)
        self.assertFalse(any((self.project / ".agents/skills").iterdir()))

    def test_damaged_copy_is_not_published(self):
        def corrupt_copy(source, dest):
            dest.write_bytes(b"damaged")

        with patch.object(shutil, "copy2", side_effect=corrupt_copy):
            with self.assertRaisesRegex(OSError, "verification failed"):
                install.install(self.extra, self.project, "claude", False)
        self.assertFalse(any((self.project / ".claude/skills").iterdir()))
