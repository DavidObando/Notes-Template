import tempfile
import unittest
from pathlib import Path

import importlib.util


spec = importlib.util.spec_from_file_location("check_kb", Path(__file__).with_name("check-kb.py"))
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class CheckKnowledgeBaseTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_document_metadata_requires_valid_type_and_status(self):
        self.write("valid.md", "---\ntitle: Note\ntype: report\nstatus: draft\n---\n")
        self.write("invalid.md", "---\ntitle: Note\ntype: memo\n---\n")
        errors = checker.check(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(any("invalid type" in error for error in errors))
        self.assertTrue(any("missing status" in error for error in errors))

    def test_skills_can_use_non_document_frontmatter(self):
        self.write(".github/skills/example/SKILL.md", "---\nname: example\ndescription: Example\n---\n")
        self.assertEqual(checker.check(self.root), [])

    def test_missing_local_link_fails_but_code_and_remote_links_are_ignored(self):
        self.write("exists.md", "# Exists\n")
        self.write(
            "note.md",
            "[local](exists.md#section) [remote](https://example.com/a)\n"
            "[missing](missing.md)\n```\n[example](missing-in-code.md)\n```\n",
        )
        errors = checker.check(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("missing.md", errors[0])

    def test_required_readmes_for_area_project_and_investigation(self):
        self.write("Areas/Service/README.md", "# Area\n")
        self.write("Areas/Service/investigations/2026/2026-01-question/evidence.md", "# Evidence\n")
        self.write("Projects/2026/work/plan.md", "# Plan\n")
        errors = checker.check(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("missing README.md" in error for error in errors))

    def test_secret_values_are_redacted_and_ignored_directories_are_skipped(self):
        fake = "gh" + "p_" + ("a" * 36)
        self.write("note.md", fake)
        self.write("node_modules/example/data.txt", fake)
        errors = checker.check(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("possible GitHub token", errors[0])
        self.assertNotIn(fake, errors[0])

    def test_unterminated_frontmatter_is_an_error(self):
        self.write("note.md", "---\ntitle: Missing delimiter\n")
        self.assertTrue(any("unterminated" in error for error in checker.check(self.root)))


if __name__ == "__main__":
    unittest.main()
