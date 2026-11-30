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
- `inputs/ctx_*.json`: the context each query was compiled from: subject, `evidence_refs` and layers.
- `step1/`: character receipts.
  - Both retrievals (`*_retrieval/`) include their full read-only packet.
  - The two completions (`*_completion/`) keep only `determination_receipt.json`. Their candidate packets and CharForge capsules are withheld.
- `step2/`: staged-claim packets.
- `step3/`: inventory-inference packets. Item `a3` is a control query.

Each canon-fact or retrieval packet folder holds:

| File | What it is |
|---|---|
| `query_envelope.json` | The exact compiled query: question, `field_path`, `claim_path`, `certainty_path`, `evidence_refs`, baselines. |
| `determination_receipt.json` | ACE's determination and integrity hashes. |
| `capability_index.json` | The capability index ACE resolved against. |
| `artifact_index.json` | Hashes of every packet artifact. |
| `evidence/canon_claims.json` | Canon queries: each claim read, with source path, source SHA-256, certainty and value. |
| `evidence/character_retrieval.json` | Character retrievals: the character identity index and candidate discovery. |
| `receipts/execution_summary.json` | Step timing and outcome. |

## Replaying a query
Use an ORIONCORE checkout at `8b8c2e39`. ACE checks these baselines and refuses to run if they differ:
- CanonRec at `0d065b3`, at `GUMAS_SIM_2.5/CanonRec`;
- CloudBank at `b68c4717`;
- the CanonRec registry pin set to `0d065b3`, as noted above.

Then run:

```sh
python3 tools/aurora_ace.py resolve \
  --query <this folder>/step3/<item>/query_envelope.json \
  --out <new output directory>
```

The new `determination_receipt.json` should match the committed one on `integrity.query_sha256` and `integrity.semantic_answer_sha256`. Timestamps and IDs will differ. This was checked for `a1` and `a3` before this folder was committed.

## The a1 / a3 certainty-path difference
Both queries read the same value, `cls_judicator.typical_complement` = 2500. They differ only in `certainty_path`, which is visible in each `query_envelope.json` under `subject.context.certainty_path`:

| Item | `certainty_path` | Certainty read | Determination |
|---|---|---|---|
| `a1` | `typical_complement_certainty` | `SUPERSEDED` | `EXECUTION_BLOCKED`. No authoritative claim, so RULING-JUDICATOR-CREW-COUNT is honoured. |
| `a3` | `certainty` (record level) | `CANON` | `RETRIEVED_CANON` 2500. The superseded class baseline is returned as canon. |

`evidence/canon_claims.json` in each folder shows the certainty value ACE read. The resolver applies a ruling encoded as field-level certainty only when the caller names that field's certainty path. Nothing in ACE selects it automatically.

Local absolute paths were rewritten to `~/…` for this public repository. The replay strings are not covered by the receipts' integrity hashes.
