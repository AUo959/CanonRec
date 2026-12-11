# L3 reader re-run (2026-12-11, read-only)
Baselines: ORIONCORE 11f177b (#186), CanonRec e8e9790 (pin), CloudBank 33b7810 (pin). ace-check 5 passed, 1 skipped. No ledger writes, nothing materialized, nothing committed.

| Query | 12-09 | 12-11 re-run | Value |
|---|---|---|---|
| THREADCORE glyph agents | 5a15b27a87ce3574443f BLOCKED | d2b8a4b08033b4b3890a RETRIEVED_CANON | Glyphon, Axiomera, Sentari, Caelion, Velatrix, Harmion |
| THREADCORE version | b3e8d8d3364d02e0e48c BLOCKED | d773fa23ec1b205b570f RETRIEVED_CANON | v3.5.1_macroready |
| Anchor seed | 2d0fb9303d8ea62b08dc BLOCKED | d640c5d5384c84500740 RETRIEVED_CANON | EOS_SEED_ORION |
| EXTRA: YAML continuity seal | (not runnable) | d7b3d7c4459f2bada79d RETRIEVED_CANON | Aurora_Continuity_Seal_v2.2.5 |

All are certainty_basis "committed_location:canon/L3 (untagged)", with 0 conflicts. Question text is labelled RE-RUN.

Home paths are rewritten to `~`, so hashes in `artifact_index.json` refer to the pre-rewrite bytes.
