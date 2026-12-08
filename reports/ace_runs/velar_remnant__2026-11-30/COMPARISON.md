# Velar remnant ACE re-run: 2026-11-29 vs 2026-11-30

Read-only confirmation run. Nothing was materialized, committed or pushed, and no ledger entries were written.

## Baselines

| Repository | 2026-11-29 | 2026-11-30 |
|---|---|---|
| ORIONCORE root (ACE) | `8b8c2e39` | `d3daad75` (origin/main) |
| CanonRec | `0d065b3` (registry pin edited in the worktree) | `509d577f` (committed registry pin, **no edit**) |
| aurora-cloudbank-symbolic-main | `b68c4717` | `b68c4717` (registry pin) |

- **#147 (stale_manifest): confirmed fixed.** `catalog/repo_registry.yaml` at `d3daad75` pins CanonRec at `509d577f`, and ACE accepted it with no edit. Every query envelope records these three baselines.
- `make ace-check`: **5 passed, 1 skipped** (`ace-check.log`). The skip is the live vertical slice. I also ran `make ace-live-check`: **6 passed** (`ace-live-check.log`).

## Canon-fact queries

The queries were re-compiled from the 11-29 `inputs/ctx_*.json` files, unchanged, using the same field, claim and certainty paths (`scripts/canon_queries.py`).

| id | 11-29 status / value | 11-30 status / value | Changed |
|---|---|---|---|
| clm001_talvaren_org_ids | RETRIEVED_CANON `[]` | RETRIEVED_CANON `[]` | no |
| clm001_loyalists_leadership | RETRIEVED_CANON "UNCONFIRMED linkage …" | RETRIEVED_CANON "UNCONFIRMED linkage …" | no |
| clm010_tyren_org_ids | RETRIEVED_CANON `[]` | RETRIEVED_CANON `[]` | no |
| a1 judicator class complement (field cert) | EXECUTION_BLOCKED, generic recovery | **RETRIEVED_CANON "3,500+ personnel, including Fleet Admiral, AI Analysts, and Carrier Division"** | **yes, unexpected (see F1)** |
| a2 Judicator Prime crew | RETRIEVED_CANON 12000 | **EXECUTION_BLOCKED**: `crew_approx` excluded as APPROX; recovery names field completion on `cls_judicator.json` | **yes, regression (see F2)** |
| a3 judicator class complement (record cert, control) | RETRIEVED_CANON 2500 | EXECUTION_BLOCKED: field marker SUPERSEDED honoured; generic recovery | yes, expected (#146) |
| b1 Warspite class | RETRIEVED_CANON `null` | RETRIEVED_CANON `cls_aegis` | yes, expected (CanonRec #18) |
| b2 Indomitable class | RETRIEVED_CANON `null` | RETRIEVED_CANON `cls_aegis` | yes, expected |
| b3 Reliant class | RETRIEVED_CANON `null` | RETRIEVED_CANON `cls_aegis` | yes, expected |
| b4 three vessels `class_entity_id` | EXECUTION_BLOCKED, generic recovery | EXECUTION_BLOCKED: recovery names `ace.capability.canonrec.complete.field` for the three vessel records | recovery only (#144); value still open (see F4) |
| c1 Umbra Stalker inherited complement | RETRIEVED_CANON 450 | RETRIEVED_CANON 450 | no |
| c2 Sentinel class complement | RETRIEVED_CANON 450 | **EXECUTION_BLOCKED**: `typical_complement_certainty` APPROX excluded; generic recovery | **yes (see F2)** |
| c3 Sentinel recovered-profile crew | RETRIEVED_CANON "40 specialized operatives" | **EXECUTION_BLOCKED**: `recovered_profile` gone from `cls_sentinel` (moved to `cls_sentinel_hunter`); the declared equivalent `typical_complement` 450 is APPROX; recovery names field completion on `cls_sentinel.json` | yes (see F3) |
| c4 Umbra Stalker role vs class | RETRIEVED_CANON "Covert operations, rapid Sentinel deployment, counterinsurgency" | same | no |

**TRUE_CONFLICT (#145): none raised by any query.** #145 stays open. The Sentinel 450 / 40 case no longer arises, because the two values now live on separate classes. But a1 now has a SUPERSEDED 2500, a CANON "3,500+" and the ruling's 12,000 in play, and still no conflict is raised.

## Characters

| id | 11-29 | 11-30 | Changed |
|---|---|---|---|
| kryss_retrieval | EXECUTION_BLOCKED, no canon record | EXECUTION_BLOCKED, no canon record | no |
| kryss_completion (candidate only) | "Zhar'syr of Ward Tal", id `…_0d9572989cb6` | **"High Warden Kryss Varnai"**, id `char_supreme_commander_of_the_velar_i_6ede14669b7a`, `name_provenance.mode = recovered_source` | yes, expected (#143) |
| daela_retrieval | EXECUTION_BLOCKED, no canon record | EXECUTION_BLOCKED, no canon record | no |
| daela_completion (candidate only) | "Zhar'syr of Ward Tal", id `…_5f714c62ef86` | **"Mistress Daela Syrix"**, id `char_velar_high_operative_chief_of_im_a2901e6f7a27`, `recovered_source` | yes, expected (#143) |

Both completions are `EXECUTION_BLOCKED` with `materialization_authority_missing` and a `commit_ready` packet, as on 11-29. Neither was materialized.

The sourced name was passed as `sourced_name` in the completion context (addendum v0.15): `{name, source_refs, basis}`. `name` is the staged `canonical_name`, and `source_refs` cites the CanonRec staging entity and the 2025-03 lore thread. Inputs: `inputs/ctx_{kryss,daela}_completion.json`.

## Field-completion route (#144)

Offered now. On a2, b4 and c3, the recovery action names `ace.capability.canonrec.complete.field (tools/aurora_ace_field.py)` and the open records. On a3 and c2 the field holds a value that is not canonical (SUPERSEDED or APPROX), so the recovery stays the generic "Route the unresolved field …" text.

## Findings

- **F1. a1 answers a class question with a vessel's recovered profile.** `typical_complement` ↔ `recovered_profile.crew_complement` is now a built-in equivalence. a1's evidence includes `vessel_gu_001.json`, so ACE returns that vessel's archived string "3,500+ personnel …" as RETRIEVED_CANON for `cls_judicator`. That breaks the class/vessel boundary. It also contradicts RULING-JUDICATOR-CREW-COUNT ("~12,000 GOVERNS", recorded in `vessel_gu_001.crew_approx_note`), and `recovered_profile` has no field-certainty marker to stop it. The equivalence should probably apply only within a single record (or class), and a ruling-governed figure should outrank it.
- **F2. Owner-ruled APPROX figures can no longer be retrieved.** The #146 fix now applies field-level markers automatically. APPROX is not an accepted canonical certainty, so `vessel_gu_001.crew_approx` 12000 (a2) and `cls_sentinel.typical_complement` 450 (c2) now block. The 12,000 is the ruled figure, so a2 went from the correct answer to blocked. Either APPROX needs to be accepted, maybe as an "approximate canon" answer, or the ruling needs encoding as CANON. a2's recovery action also points at the wrong record. It names `cls_judicator.json` as "open" only because it was a skipped source with no `crew_approx` path. The vessel's own field is not open.
- **F3. c3's recovery points at a field that was deliberately moved.** CanonRec #19 moved the hunter profile to `cls_sentinel_hunter`, so `cls_sentinel` has no `recovered_profile`. ACE then suggests completing it on `cls_sentinel.json`. Following that would undo the owner ruling. The correct query is now `cls_sentinel_hunter.typical_complement` = 40. Note that `cls_sentinel_hunter.json` sits at `canon/L2/entities/` root, not in `ship_classes/` like the other classes.
- **F4. b4 is still open.** b1–b3 now give `class_id` `cls_aegis`, but the vessel records still have no `class_entity_id`. That field is what the Judicator and Sentinel vessels use (`vessel_gu_001/002.class_entity_id`).
- **F5. Small character-candidate notes:**
  - `naming_receipt.selection_mode` still says `generated` for a forced sourced candidate. The receipt on `cls_sentinel_hunter` does the same.
  - `aliases` comes back empty. The staged aliases ("Kryss Varnai", "Varnai"; "Daela Syrix", "Syrix") are dropped.
  - `canonical_id` is still role-derived (`char_supreme_commander_of_the_velar_i_…`), not the staged `char_kryss_varnai` / `char_daela_syrix`.
  - The id hash changed from 11-29 because `sourced_name` is now part of the query hash.

## Files

- `canon_query_results.json`: canon-fact rows, with full blockers and conflicts.
- `character_results.json`: character rows.
- `step1/`, `step2/`, `step3/`: full packets, same layout as 11-29.
- `inputs/`: the 11-29 contexts, plus `sourced_name` on the two completion contexts.
- `scripts/`: the run scripts.
- `ace-check.log`, `ace-live-check.log`, `canon_queries.log`.
