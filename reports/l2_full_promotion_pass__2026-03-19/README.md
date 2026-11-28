# L2 Full Promotion Pass — 2026-03-19 (provenance records)

These files are the working records of the March 2026 L2 promotion pass. That pass locked the GUMAS L2 characters, locations, organizations and mobile assets now under `canon/L2/entities/`.

The entities themselves are already in this repository, and their lock record is [`canon/L2/entities/CANON_LOCK_RECORD__2026-03-19.json`](../../canon/L2/entities/CANON_LOCK_RECORD__2026-03-19.json). The reconciliation report, the drift log and the promotion manifests behind that lock existed only in the owner's local workspace, under `Aurora_ORIONCORE_Directory_Main/GUMAS_SIM_2.5/SIM_ENGINE_OUTPUTS/`. They are added here so the lock can be traced back to its evidence.

| File | What it is |
|---|---|
| [L2_CANON_RECONCILIATION_REPORT__v1.0__2026-03-19.md](L2_CANON_RECONCILIATION_REPORT__v1.0__2026-03-19.md) | Reconciler report for the pass: 66 entities, the `l2_source_manifest.json` path-prefix root cause, and promotion readiness by class |
| [DRIFT_LOG__L2_Canon_Pass__2026-03-19.md](DRIFT_LOG__L2_Canon_Pass__2026-03-19.md) | Drift entries recorded during the pass |
| `L2_{CHARACTER,LOCATION,ORGANIZATION}_PROMOTIONS__v1.0__2026-03-19.json` | Per-class promotion manifests |
| `L2_ENTITY_PROMOTION_BUNDLE__v1.0__2026-03-19.json` | Combined promotion bundle |
| `L2_FULL_PROMOTION_RECEIPT__20260320.json` | Execution receipt, `2026-03-20T02:03:35Z`, verdict `PROMOTE`, 78 new canon entities |

## Status and boundaries

- **Historical records only.** Adding them does not promote, demote or re-tag any entity. Where these records and the current files under `canon/` disagree, the current canon files win. Later passes edited some of them; for example, `org_tactical_enforcement_officers.json` in canon has moved on from the pass output.
- `source_refs` paths inside these files point at the owner's pre-2026-07 workspace layout (`projects/GUMAS_SIM_2.0/...`). They are kept as written.
- The files are byte-identical to the originals. See [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt).
- They were found during the 2026-11-28 local-only material sweep. A regex secrets/PII scan (keys, tokens, private keys, AWS credentials, emails, phone numbers, local paths) found 0 hits.
