# ACE re-run: Velar remnant pass (2026-11-30)

A read-only confirmation run of the [2026-11-29 Velar remnant pass](../velar_remnant__2026-11-29/README.md), made after the ACE fixes in ORIONCORE #151–#155 and the CanonRec rulings in #18 and #19. These files are evidence, not canon. Nothing under `canon/` or `staging/` changed. No ledger entries were written and nothing was materialized.

The findings in [COMPARISON.md](COMPARISON.md) (F1–F3: class/vessel equivalence crossing record boundaries, owner-ruled APPROX figures becoming unretrievable, and a recovery route that would undo RULING-SENTINEL-HUNTER-CLASS) are the regressions fixed in ORIONCORE #159. F4 (vessel `class_entity_id`) was closed by CanonRec #20. F5 (character-candidate naming receipts) is still open.

## Baselines

| Repository | Commit |
|---|---|
| ORIONCORE (ACE, `tools/ace`) | `d3daad75` |
| CanonRec | `509d577f` (committed registry pin, no worktree edit) |
| aurora-cloudbank-symbolic-main | `b68c4717` (registry pin) |

## Contents

- `COMPARISON.md`: 11-29 vs 11-30, query by query, with findings F1–F5.
- `canon_query_results.json`, `character_results.json`: one row per query.
- `inputs/ctx_*.json`: the 11-29 compile contexts, unchanged, plus `sourced_name` on the two character-completion contexts (addendum v0.15).
- `step1/`: character packets. Retrievals keep the full read-only packet. Completions keep only `determination_receipt.json`; their candidate packets and CharForge capsules are withheld, as on 11-29, because the candidate ids are still role-derived (F5).
- `step2/`, `step3/`: staged-claim and inventory-inference packets, same layout as 11-29.
- `scripts/`: the run scripts. `ace-check.log` (5 passed, 1 skipped) and `ace-live-check.log` (6 passed).

## Provenance

Copied from the owner's local review folder `~/dev/aurora-ace-reviews/velar-remnant-20261130/` during the 2026-12-08 local-only sweep. Absolute home-directory paths were rewritten to `~`, so hashes in `artifact_index.json` refer to the pre-rewrite bytes. The per-step `*.ace-invocation.json` wrapper files were left out, as on 11-29. Replay as described in the 11-29 README, with the baselines above.
