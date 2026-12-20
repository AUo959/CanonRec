# ACE pass: hull types for the GUMAS P2 size tiers (2026-12-20)

GUMAS fidelity packet P2 (CloudBank #1823) reads each ship class's hull type from canon. Three questions were left open. These files are the ACE evidence that settles them. Everything here is evidence, not canon. No file under `canon/` changes in this PR.

## Baselines

| Repository | Commit |
|---|---|
| ORIONCORE (ACE, `tools/ace`) | `1abe31a0` |
| CanonRec | `5aefbe8b` (registry pin) |
| aurora-cloudbank-symbolic-main | `33b78102` (registry pin) |

## Determinations

| Question | Step 1: retrieval | Step 2: field completion | Outcome |
|---|---|---|---|
| Judicator-Class hull type | `RETRIEVED_CANON`: `supercarrier` (`ace.determination.canon.1672459abe96db0fb6f8`) | not needed | **supercarrier** (already canon) |
| Sentinel-Class hull type | `EXECUTION_BLOCKED`: field open on `cls_sentinel` (`…075979a451d37dffb88f`) | commit-ready, no conflicts: `class_hull_type = special_operations_carrier` (`ace.determination.field.2fe170fe94fe5cd21573`) | **special operations carrier**, sourced from World Bible §5.1 ("Special Operations Carrier (Marshalls)"); waiting on materialization |
| Palisade-Class hull type | `EXECUTION_BLOCKED`: field open (`…308e8a6c99a48aa118ca`) | commit-ready, no conflicts: `class_hull_type = heavy_carrier` (`ace.determination.field.e07d31c812f5abfdf6bd`) | **heavy carrier**, from World Bible §5.1 ("Heavy Carrier (Military)"); waiting on materialization |
| Reliant-Class hull type | `EXECUTION_BLOCKED`: field open (`…80f481ad6c40411afe26`) | none filed: no source states one | **UNKNOWN**. Every source (World Bible §5.1 "Logistics & Support"; Ship Registry v1.0, STAGING; Judicator escort/logistics addendum) gives a role, not a hull type |
| Is a supercarrier larger than a heavy carrier? | `EXECUTION_BLOCKED`: no length, mass or displacement claim (`…35c4542e30db97070009`) | none filed | **UNKNOWN** in committed canon. The only size figures are the VISUAL STAGING lineup (`canon/L2/visuals/GUMAS_L2__VISUAL_LINEUP__GALACTIC_UNION_FIVE_SHIP_SCALE__v0.1__2026-07-21.md`: Judicator 2,100 m, Palisade 1,250 m, "not class specifications"). Class complements (2,500 SUPERSEDED against 3,500 APPROX) are not size |

## Conflict check (step 2)

- **Sentinel.** No canon record gives Sentinel-Class another hull type. The class division `special_operations` was taken from the same World Bible cell with the hull word dropped. The disputed hunter profile now sits on `cls_sentinel_hunter` (RULING-SENTINEL-HUNTER-CLASS), so it does not bear on this class. "Carrier" here states the class's type; it does not state a size.
- **Palisade.** The hull type matches the division `heavy_carrier`, and no record states otherwise.

## Materialization

Both field revisions are commit-ready packets under `step2/`. Publishing them is an owner-gated ACE commit into CanonRec (`tools/aurora_ace_field.py commit`). That commit was not made in this run, so nothing under `canon/` changed.

## Effect on the simulation (CloudBank, `gumas-size-tier-v0.1`)

None. That calibration sizes ships only by hull types that name a size class. "Special operations carrier" names a function and gives no size, so Sentinel stays at tier UNKNOWN. Reliant stays UNKNOWN as well. The supercarrier-over-heavy-carrier order in the tier table is scenario calibration. It is not a canon claim, and it is labelled that way.

## Contents

- `inputs/`: retrieval contexts. `canon_queries.py`: the run script. `canon_query_results.json`: one row per retrieval.
- `step1/<id>/`: retrieval packets and determination receipts.
- `step2/`: field-completion contexts, compiled queries and the two commit-ready packets.

Absolute paths were rewritten to `<ORIONCORE>` and `<run>`.
