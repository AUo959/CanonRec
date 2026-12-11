# L1 boundary-guard verification (2026-12-11, read-only)
Baselines: ORIONCORE f1b82fc9 (#185), CanonRec e8e9790 (pin), CloudBank 33b7810 (pin). The ACE tests (test_aurora_ace + test_aurora_ace_l1_boundary) gave 15 passed, 1 skipped. No ledger writes, nothing materialized.

The 12-09 character contexts (`../inputs/ctx_char_*.json`) were re-run with the question labelled as an L1-guard verification:

| Subject | 12-09 | 12-11 |
|---|---|---|
| Julian Markov | EXECUTION_BLOCKED, no_prior_record=true | EXECUTION_BLOCKED, blocker `out_of_scope_layer`, no_prior_record=false |
| Keira Loomis | same as above | same as above |
| Amelia Rivers | same as above | same as above |

L1 subjects now route to Aurora (RULING-ACE-SCOPE-L1) instead of inviting ACE completion. Home paths are rewritten to `~`, so hashes in `artifact_index.json` refer to the pre-rewrite bytes.
