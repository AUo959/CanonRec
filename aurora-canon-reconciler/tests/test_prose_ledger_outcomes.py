"""Every canon record with a prose-ledger triage block names its outcome.

The outcome vocabulary (enriched / corroborated / no_content / misresolved)
arrived partway through the 2026 prose-claim ledger pass. Records triaged
before it were backfilled from their existing content; this test keeps any
new triage block from omitting the term or writing a sentence in its place.
"""

import json
import unittest
from pathlib import Path

VOCABULARY = {"enriched", "corroborated", "no_content", "misresolved"}
CANON = Path(__file__).resolve().parents[2] / "canon"


class ProseLedgerOutcomeTests(unittest.TestCase):
    def test_every_triage_block_uses_the_outcome_vocabulary(self):
        checked = 0
        problems = []
        for path in sorted(CANON.rglob("*.json")):
            text = path.read_text(encoding="utf-8")
            if "prose_ledger_triage" not in text:
                continue
            triage = json.loads(text).get("prose_ledger_triage")
            if not isinstance(triage, dict):
                continue
            checked += 1
            outcome = triage.get("outcome")
            if outcome not in VOCABULARY:
                problems.append(f"{path.relative_to(CANON.parent)}: {outcome!r}")
        self.assertGreater(checked, 0, "no triage blocks found under canon/")
        self.assertEqual(problems, [], "triage outcomes outside the vocabulary")


if __name__ == "__main__":
    unittest.main()
