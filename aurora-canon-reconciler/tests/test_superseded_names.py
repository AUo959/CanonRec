"""Rename rulings are indexed from canon and enforced on identity fields."""

import tempfile
import unittest
from pathlib import Path

import superseded_names as sn
import validate_entity

RENAME_TEXT = 'Superseded-draft notes: early agency name\n"Galactic Security Bureau" -> canonical **Union Intelligence Bureau**.'
RETITLE_TEXT = (
    'Kael Durn led the Marshals under the earlier title **"Director of the Galactic Marshals"**\n'
    '(alias "The Iron Sentinel"). The office was subsequently\nretitled **Chief Marshal** and passed to Saros.'
)


class RulingIndexTests(unittest.TestCase):
    """Both ruling shapes are read from wrapped markdown."""

    def test_rename_form_across_a_line_break(self):
        """The arrow form is found even when the sentence wraps."""
        found = sn.rulings_in_text(RENAME_TEXT, "a.md")
        self.assertEqual([(r["superseded"], r["canonical"]) for r in found],
                         [("Galactic Security Bureau", "Union Intelligence Bureau")])

    def test_retitle_form(self):
        """The 'earlier title ... retitled' form is found."""
        found = sn.rulings_in_text(RETITLE_TEXT, "b.md")
        self.assertEqual([(r["superseded"], r["canonical"], r["kind"]) for r in found],
                         [("Director of the Galactic Marshals", "Chief Marshal", "retitled office")])

    def test_live_canon_indexes_the_known_rulings(self):
        """CanonRec's own canon declares the Zylox, GSB and Durn rulings."""
        pairs = {(r["superseded"], r["canonical"]) for r in sn.load_rulings()}
        self.assertIn(("Galactic Security Bureau", "Union Intelligence Bureau"), pairs)
        self.assertIn(("Zylox Verrin", "Zylox Rhaegos"), pairs)
        self.assertIn(("Director of the Galactic Marshals", "Chief Marshal"), pairs)


class ViolationTests(unittest.TestCase):
    """Identity fields count; documented history does not."""

    rulings = sn.rulings_in_text(RENAME_TEXT, "a.md")

    def test_identity_field_assertion_is_a_violation(self):
        """A role naming the superseded agency is reported."""
        record = {"entity_kind": "character", "role": "Analyst, Galactic Security Bureau"}
        self.assertEqual([v["field"] for v in sn.entity_violations(record, self.rulings)], ["role"])

    def test_alias_mention_is_not_a_violation(self):
        """Aliases and notes record drift and are left alone."""
        record = {"entity_kind": "organization", "name": "Union Intelligence Bureau",
                  "aliases": ["Galactic Security Bureau"]}
        self.assertEqual(sn.entity_violations(record, self.rulings), [])

    def test_former_tenure_documents_history(self):
        """A role under the earlier name is allowed when a tenure block marks it former."""
        record = {"entity_kind": "character", "role": "Director of the Galactic Security Bureau (GSB)",
                  "office_tenure": {"office": "Director of the Galactic Security Bureau (GSB)",
                                    "tenure": "former"}}
        self.assertEqual(sn.entity_violations(record, self.rulings), [])

    def test_resolved_conflict_documents_history(self):
        """A RESOLVED conflict block that names the old name also documents it."""
        record = {"entity_kind": "character", "role": "Galactic Security Bureau liaison",
                  "agency_name_conflict": {"question": "Galactic Security Bureau vs UIB",
                                           "status": "RESOLVED 2026-11-30: sequence."}}
        self.assertEqual(sn.entity_violations(record, self.rulings), [])

    def test_live_canon_has_no_violations(self):
        """Every current record is canonical or documents the old name as history."""
        self.assertEqual(sn.find_violations(), [])

    def test_find_violations_reads_a_canon_tree(self):
        """A record in a canon tree is checked against that tree's rulings."""
        with tempfile.TemporaryDirectory() as tmp:
            canon = Path(tmp)
            (canon / "rulings.md").write_text(RENAME_TEXT, encoding="utf-8")
            (canon / "rec.json").write_text(
                '{"entity_kind": "character", "entity_id": "x", "title": "Galactic Security Bureau chief"}',
                encoding="utf-8")
            self.assertEqual([v["entity_id"] for v in sn.find_violations(canon)], ["x"])


class ValidateEntityTests(unittest.TestCase):
    """Promotion validation blocks a superseded identity."""

    def test_superseded_role_blocks(self):
        """validate_entity reports SUPERSEDED_NAME_ASSERTED at BLOCK severity."""
        data = {"entity_kind": "character", "name": "Jor Tal", "role": "Analyst, Galactic Security Bureau"}
        report = validate_entity.validate_entity(data, "L2", "character")
        codes = {(f["severity"], f["code"]) for f in report.findings}
        self.assertIn(("BLOCK", "SUPERSEDED_NAME_ASSERTED"), codes)


if __name__ == "__main__":
    unittest.main()
