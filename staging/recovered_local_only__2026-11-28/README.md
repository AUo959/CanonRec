# Recovered local-only drafts (2026-11-28)

**Status:** STAGING. Nothing in this directory is canon, and adding it here promotes, demotes or re-tags nothing.
**Reconciliation:** [`reports/RECONCILIATION_REPORT__2026-11-28.md`](../../reports/RECONCILIATION_REPORT__2026-11-28.md)
**Integrity:** [MANIFEST_SHA256.txt](MANIFEST_SHA256.txt)

These drafts were found during the 2026-11-28 sweep of the owner's local workspace for Aurora material that existed on no GitHub remote. Before this commit they lived only in ignored or untracked paths of the local `Aurora_ORIONCORE_Directory_Main` clone. They are landed here so they survive and can go through the normal promotion process.

| Directory | Original local path | Files | What it is |
|---|---|---|---|
| `apple_notes_recovery__2026-03-16/` | `_staging/apple_notes_recovery__2026-03-16/` | 7 | L1/L2/L3 modules formalized on 2026-03-16 from Apple Notes written April to November 2025. These are the earliest surviving Aurora design notes. |
| `gumas_sim_2_5_recovered/draft_logic/` | `GUMAS_SIM_2.5/draft_logic/recovered/` | 4 | Simulation memory, immersion and export plans |
| `gumas_sim_2_5_recovered/draft_worldbuilding/` | `GUMAS_SIM_2.5/draft_worldbuilding/recovered/` | 5 | Galactic Union character registries, shuttlecraft registry, Halo continuity graft, THREADCORE deployment snapshot |
| `intake/` | `intake/` | 2 | Tobias Qin v2.5 profile, GUMAS staff core module rebuild |

One more recovered file, `ORION__POLICY__CANON_PROTOCOL__v2.0__2026-04-08.md`, went to [`canon/L1/station/staging_2026-04/`](../../canon/L1/station/staging_2026-04/) instead. It is the missing fourth packet of that 2026-04-08 authoring pass, and it self-declares `Status: STAGING` like its siblings.

## Edits from the originals

All files are byte-identical to the local originals except `apple_notes_recovery__2026-03-16/README.md`, which had two edits before landing in a public repository:

- The line listing categories of excluded personal notes is redacted.
- The source account is written as the owner's account instead of by name.

Its original SHA-256 was `4f75ae2a5cb19b900746c226c9c376daf5c4afb0a1fad7c52e52428a5806581f`. The manifest records the committed bytes.

## Checks

- Regex secrets/PII scan (API keys, tokens, private keys, AWS credentials, emails, phone numbers, local paths): 0 hits.
- YAML and JSON files parse.
- Conflict scan against `canon/`: see the reconciliation report. One drift entry was recorded (ORD-3/ORD-4 roles, resolved by deferring to canon).

## Promotion

Do not move files out of this directory by hand. Each candidate goes through `aurora-canon-reconciler` (conflict scan, certainty advisor, NameService for new names) per [`canon/L2/RESOLUTION_ROUTING__2026-07-21.md`](../../canon/L2/RESOLUTION_ROUTING__2026-07-21.md). The report's routing table says where each file goes next.
