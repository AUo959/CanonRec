#!/usr/bin/env python3
"""Flag canon records that assert a name canon has ruled superseded."""

# Conflict scans compare a candidate against existing entity records. They do
# not read the rulings that declare a name superseded, so a rename passes
# cleanly while a duplicate string is caught. On 2026-07-20 canon ruled
# "Galactic Security Bureau" -> canonical Union Intelligence Bureau; on
# 2026-07-21 char_sarina_vael was promoted as "Director of the Galactic Security
# Bureau (GSB)" with a scan recording zero collisions, because the scan never
# read the ruling.
#
# A superseded name in an identity field (name, canonical_name, role, title) is
# a finding: the record is asserting it. The same string elsewhere (aliases,
# conflict blocks, career history) is canon recording its own drift and is
# correct. A record is also exempt when it documents the name as historical: a
# field that mentions the name and either marks a tenure "former" or carries a
# status beginning "RESOLVED". char_sarina_vael is that case: the owner ruled on
# 2026-11-30 that her tenure was under the agency's earlier name.
#
# Two ruling shapes are indexed, both read from whitespace-normalised markdown
# because canon wraps them across lines:
#   early surname "Zylox Verrin" -> canonical **Zylox Rhaegos**
#   under the earlier title **"Director of the Galactic Marshals"** ...
#   subsequently retitled **Chief Marshal**

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path
from typing import Any

CANON_L2 = Path(__file__).resolve().parents[2] / "canon" / "L2"

RENAME = re.compile(
    r'(early (?:[a-z]+ )?(?:name|surname|title)|earlier title)\s*'
    r'"([^"]+)"\s*(?:→|->)\s*canonical\s*\*\*([^*]+)\*\*',
    re.IGNORECASE,
)
RETITLE = re.compile(
    r'earlier title\s*\*\*"([^"]+)"\*\*'
    r'(?:(?!earlier title).){0,600}?'
    r'retitled\s*\*\*([^*]+)\*\*',
    re.IGNORECASE,
)
IDENTITY_FIELDS = ("name", "canonical_name", "role", "title")


def _ruling(kind: str, superseded: str, canonical: str, authority: str) -> dict[str, str]:
    """Build one ruling record."""
    return {
        "kind": kind.strip().lower(),
        "superseded": superseded.strip(),
        "canonical": canonical.strip(),
        "authority": authority,
    }


def rulings_in_text(text: str, authority: str) -> list[dict[str, str]]:
    """Return every superseded-name ruling declared in one markdown text."""
    body = " ".join(text.split())
    found = [_ruling(m.group(1), m.group(2), m.group(3), authority) for m in RENAME.finditer(body)]
    found += [
        _ruling("retitled office", m.group(1), m.group(2), authority)
        for m in RETITLE.finditer(body)
    ]
    return found


def load_rulings(canon: Path = CANON_L2) -> list[dict[str, str]]:
    """Index every superseded-name ruling declared in canon markdown."""
    rulings: list[dict[str, str]] = []
    if not canon.is_dir():
        return rulings
    for path in sorted(canon.rglob("*.md")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        rulings += rulings_in_text(text, path.relative_to(canon).as_posix())
    return rulings


def _documents_as_historical(data: dict[str, Any], needle: str) -> bool:
    """Return True when a non-identity field records the name as former or resolved."""
    for field, value in data.items():
        if field in IDENTITY_FIELDS or not isinstance(value, dict):
            continue
        if needle not in json.dumps(value, ensure_ascii=False).lower():
            continue
        if str(value.get("tenure", "")).lower() == "former":
            return True
        if str(value.get("status", "")).upper().startswith("RESOLVED"):
            return True
    return False


def entity_violations(data: dict[str, Any], rulings: list[dict[str, str]]) -> list[dict[str, str]]:
    """Return the identity fields of one record that assert a superseded name."""
    out = []
    for ruling in rulings:
        needle = ruling["superseded"].lower()
        if _documents_as_historical(data, needle):
            continue
        for field in IDENTITY_FIELDS:
            value = data.get(field)
            if isinstance(value, str) and needle in value.lower():
                out.append({"field": field, "value": value, **ruling})
    return out


def _records(canon: Path) -> Iterator[tuple[Path, dict[str, Any]]]:
    """Yield (path, record) for every entity record outside capsules."""
    for path in sorted(canon.rglob("*.json")):
        if "/capsule/" in path.as_posix():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(data, dict) and data.get("entity_kind"):
            yield path, data


def find_violations(canon: Path = CANON_L2) -> list[dict[str, str]]:
    """Return every record that asserts a superseded name in an identity field."""
    rulings = load_rulings(canon)
    out = []
    for path, data in _records(canon):
        entity_id = data.get("entity_id") or data.get("canonical_id") or ""
        for violation in entity_violations(data, rulings):
            out.append({"entity_id": str(entity_id), "file": path.relative_to(canon).as_posix(), **violation})
    return out


def main(argv: list[str] | None = None) -> int:
    """Print the ruling index or the violations; exit 1 when any record asserts one."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--canon", type=Path, default=CANON_L2)
    ap.add_argument("--rulings", action="store_true", help="print the ruling index and exit")
    args = ap.parse_args(argv)
    if args.rulings:
        for ruling in load_rulings(args.canon):
            print(f"{ruling['superseded']!r} -> {ruling['canonical']!r} [{ruling['kind']}] {ruling['authority']}")
        return 0
    violations = find_violations(args.canon)
    for v in violations:
        print(f"{v['entity_id']}.{v['field']}: {v['value']!r} uses {v['superseded']!r}, "
              f"superseded by {v['canonical']!r} ({v['authority']})")
    print(f"superseded-names: {len(violations)} violation(s)")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
