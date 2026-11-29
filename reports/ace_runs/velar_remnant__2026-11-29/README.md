# ACE determination receipts: Velar remnant pass (2026-11-29)

This folder holds the receipts from running the Velar remnant inferences through the Aurora Canon Engine (ACE). They are evidence, not canon. Nothing under `canon/` or `staging/` changed.

## Baselines
| Repository | Commit |
|---|---|
| ORIONCORE (ACE, `tools/ace`) | `8b8c2e39` |
| CanonRec | `0d065b3` |
| aurora-cloudbank-symbolic-main | `b68c4717` (registry pin) |

## Registry pin
The ORIONCORE registry (`catalog/repo_registry.yaml`) pins CanonRec at `72f504b`. ACE refuses an unregistered baseline (`stale_manifest`), so the CanonRec `head_sha` was set to `0d065b3`, but only inside a throwaway ORIONCORE worktree. That edit was not committed or pushed. A root pin-sync PR is the lasting fix.

## Nothing was materialized
- **Characters.** Kryss Varnai and Daela Syrix are not in canon, so retrieval came back `EXECUTION_BLOCKED`. Completion was then commit-ready, but NameService always generates a fresh name. It named both characters "Zhar'syr of Ward Tal" under new IDs, and materializing either would put a duplicate, wrongly named person into canon. Only the receipts are kept here. The character packets and CharForge capsules are left out.
- **Canon-fact queries.** The resolver is read-only. Its `RETRIEVED_CANON` results need no materialization (`not_required`). Its `EXECUTION_BLOCKED` results name no route that can fill a field on an existing record: generic entity completion only creates new entities.
- **Ledger.** No entries were written. The ACE ledger records only at materialization.

## Contents
- `SUMMARY.md`: setup notes for the run.
- `canon_query_results.json`: one row per canon-fact query, with state, value and blockers.
- `step1/`: character retrieval and completion receipts.
- `step2/`: staged-claim receipts.
- `step3/`: inventory-inference receipts. Item `a3` is a control query.

Local absolute paths in replay commands were rewritten to `~/…` for this public repository. The replay strings are not covered by the receipts' integrity hashes.
