# Roster alignment reports

Derived reports, certainty `STAGING`. They read committed CanonRec records and change none of them.

| File | Covers |
|---|---|
| `ORION__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.3__2026-12-20.json` | 42 L1 crew, AU, 5 relay agents and HALO (L1), 6 THREADCORE frameworks |
| `ORION__REPORT__ROSTER_RECONCILIATION__v0.3__2026-12-20.md` | Drive sheet "ORION Character Bio Profiles" and the reconstruction doc compared with canon |
| `GUMAS_L2__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.2__2026-12-20.json` | All 74 L2 character records |
| `GUMAS_L2__REPORT__CHARACTER_ALIGNMENT__v0.2__2026-12-20.md` | L2 tag counts, flagged characters, canon gaps found |

## Alignment tags

`union_alignment` is one of `UNION`, `NON_UNION`, `AMBIGUOUS`, `DUAL` (L2), or `EXTERNAL_OBSERVER` (L1 and L3, which sit outside the L2 Galactic Union frame). `flag` is true for `NON_UNION`, `AMBIGUOUS` and `DUAL`. Every tag carries a `basis` citing the canon file it rests on, and a `certainty` of `CITED`, `CITED_LAYER` or `UNSURE`.

## Rebuild

```bash
python3 reports/rosters/tools/build_orion_roster_alignment.py . reports/rosters/ORION__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.3__2026-12-20.json "$(git rev-parse --short HEAD)"
python3 reports/rosters/tools/build_l2_roster_alignment.py . reports/rosters/GUMAS_L2__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.2__2026-12-20.json "$(git rev-parse --short HEAD)"
```

The sheet comparison in the ORION builder is hand-entered from the Drive sheet (2026-02-07 sources).

---
Built for consistency, clarity, and care.
