# ACE intake remainder — read-only retrieval pass (2026-12-09)

Read-only. No ledger entries, no materialization, no characters created, nothing committed or pushed.
All possible name matches are left UNKNOWN pending Travis's ruling.

## Baselines
| Repo | SHA | Note |
|---|---|---|
| ORIONCORE | 78dafec5d3fb71307cd5eb2b89d1bb2b96b91db1 | origin/main at run time |
| CanonRec | 821b88ac470bcd0e6ec3496767f6ce5df3b816ff | registry pin. origin/main is e92c805 (+1 commit, reports/ only: Velar 11-30 receipts #21). ACE fails closed (stale_manifest) if HEAD != pin, so I used the pin. Canon content is the same. Repin is still pending. |
| CloudBank | b68c4717332f57b5bca0d07e06b448380ad3b76d | registry pin (origin/main 33b7810) |

Worktree: ~/dev/aurora-ace-worktrees/orioncore-intake-20261209 (detached HEAD, nested repos are worktrees at the pins; the tree is still clean after the run).
ace-check: 5 passed, 1 skipped. ace-live-check: 6 passed.

## Main finding: capability gaps
1. **Character retrieval only indexes L2** (`canon/L2/entities/characters`, `*/capsule/identity.json`). The L1 Orion Station records (`canon/L1/characters/ORION.ENTITY.*.md`) are not indexed, so every L1 lookup returns "no existing record". Julian Markov is the clearest case: he is canon (ORION.ENTITY.0020).
2. **The canon resolver reads JSON only, and each record needs a `certainty` field.** The L3 THREADCORE payload and the L1 staff registry JSON have no certainty field, so every claim is skipped (`missing certainty_path certainty`). The .md, .txt and .yaml sources (CICADA, SHADOWFAX, continuity seal, macrodrift .js, Helios-9) cannot be queried by ACE at all.

## Character retrievals (step1/, all EXECUTION_BLOCKED / no_prior_record)
| Item | Determination | Manual evidence (not ACE) | Candidate equivalence |
|---|---|---|---|
| Keira Loomis, Visual Concepts Lead | ace.determination.character.retrieve.605db2489dc679b1cb26 | Only in staging intake copy + RECONCILIATION_REPORT 2026-11-28 §3 ("new name, NameService") | ORION.ENTITY.0023 Keira Halden, Lead Visual Concept Designer (same first name, near-same role) — UNKNOWN |
| Dante Valen, Group Comms Facilitator | ...216bd5f14fe862a2093a | same as above | ORION.ENTITY.0009 Dante Kyros, UX Architect — weak (first name and division only) — UNKNOWN |
| Dr. Amelia Rivers | ...cf501651e2261cfd0085 | DRIFT_LOG.md:716 rules her a meta dev-panel persona (excluded) | none; existing drift ruling applies |
| Elira (quantum.elira.v1) | ...91af2daf91f177c6bfaa | No canon record of the agent id. The seed memory refers to "Noor's question" | ORION.ENTITY.0012 Dr. Elira Noor — relation UNKNOWN (agent named after her, or the same person?) |
| Julian Markov role | ...d72d797e4df0ef082fc5 | ORION.ENTITY.0020 + canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json: Chief Security Officer | The same person. The "propulsion & power" role is a session fabrication that the source itself flags. No canon conflict. |

## Canon retrievals (step2/, all EXECUTION_BLOCKED: no accepted certainty)
| Item | Determination | Manual evidence | Conflicts |
|---|---|---|---|
| Markov role (staff registry JSON) | ace.determination.canon.2dc05032e88c26d06f35 | position = "Chief Security Officer (CSO)" | none with canon |
| CSO name check | ...8501ee200fe09dc10cb1 | name = Julian Markov | none |
| THREADCORE glyph agents | ...5a15b27a87ce3574443f | L3 payload v3.5.1 lists Glyphon/Axiomera/Sentari/Caelion (+Velatrix, Harmion), same roles as the capsule | consistent subset; RECONCILIATION_REPORT 11-28 §3 still lists them as "not in canon" (stale against L3) |
| THREADCORE version | ...b3e8d8d3364d02e0e48c | L3 = v3.5.1_macroready; capsule = v3.5_macroready; recovered v3.6 macrodrift in staging .js | version lineage, not a conflict; v3.6 is STAGING |
| Anchor seed | ...2d0fb9303d8ea62b08dc | canonical_validation.yaml anchor_seed EOS_SEED_ORION = transfer node | consistent |

## Not runnable in ACE (no JSON evidence) — manual retrieval only
| Item | Finding |
|---|---|
| Bridgewalker / SHADOWFAX | Bridgewalker: 0 hits in CanonRec. SHADOWFAX = ORD-3 drone, Ethics Monitoring (CREW_MANIFEST §12, technical readout). The link file names EmergentEcho and SYNTHETHICS, neither of which is in canon. No canon relation Bridgewalker↔SHADOWFAX: UNKNOWN |
| CICADA / Drift Lore 808-C | Only AURORA_FLEET_MODULE_v1-1.txt:83 "CICADA: Passive Listening Active". 808-C has 0 hits. Consistent with the module (passive listening). No conflict. |
| Threadseal v2.3.0 (Text_109) | 0 hits. canon/L3/canonical_validation.yaml pins continuity_seal Aurora_Continuity_Seal_v2.2.5. The v2.3.0 seal is newer and unrecorded; versus the v2.2.5 pin: UNKNOWN |
| THREADCORE v3.6 macrodrift (thread_core_v_3.md) | Pairs with staging .js. Still STAGING; the 11-28 report routes it to a threadcore-governor version-alignment check |
| Restore capsule GUMAS_Master_Transfer_Bundle_v1_RC | 0 hits for the bundle id or ORION_REWEAVE_MASTER. Its glyph agents match L3 (above) |
| Noor's journals | Not in canon. The only handwritten-journal canon is a different character (EVA hull tech, technical addendum ~l.946). No conflict. Noor's record has a "Mirrorfield Tests" personal log, which is compatible |
| Helena Vu background (moved 11 times, soup) | Not in canon. Canon background: organizational psychologist (HR_001). No conflict |
| Jiro Tanaka / named Helios-9 cores | Canon: twin Helios-9 micro-fusion cores, 1.2 GW (ENVIRONMENT v2.0 staging). No named cores. In the session, the named-cores quote is attributed to Markov (under the fabricated role), not Tanaka. Owner of the quote: UNKNOWN |

## threadcore-governor (step3/, read-only, balanced)
The scanner reads only .json, plus .md/.txt files that carry a beacon header. On the raw sources/ folder it detected 0 artifacts. To get coverage I wrote scratch JSON conversions to step3/converted/; the sources are untouched. The Text_109 copy is classified as payload_capsule only because its filename contains "threadcore". The macrodrift .js file, the .md manifests and thread_core_v_3.md are not scannable.

| Artifact | Family / identity | Verdict | Findings |
|---|---|---|---|
| canon/L3 THREADCORE payload v3.5.1 (committed) | payload_capsule / THREADCORE::v3.5.1_macroready | PASS, READY | 0 |
| staging L3 macrodrift .js | not scanned (.js) | — | — |
| Master_Restore_v1_RC (YAML→JSON) | payload_capsule / THREADCORE::v3.5_macroready | BLOCK | missing anchor_seed and ethics_protocol (3 BLOCK); no beacon_contact / threadreflect (2 WARN) |
| Threadseal v2.3.0 (Text_109) | payload_capsule / no identity | BLOCK | missing identity, role, anchor_seed, ethics_protocol (5 BLOCK); 2 WARN |

Values the scanner proposes (for example ethics_protocol = Picard_Delta_3) were NOT applied. Filling them would be a canon determination. Note that the sibling transfer node already declares Picard_Delta_3 and EOS_SEED_ORION, which matches the L3 canon values (INFERRED_FROM_CANON, not ruled).

## Provenance and owner rulings (added when this folder was committed to CanonRec)
Copied from the owner's local review folder `~/dev/aurora-ace-reviews/intake-remainder-20261209/`. Home paths are rewritten to `~`. `sources/` (the raw intake files) and `step3/converted/` are not committed. These files are evidence, not canon.

The owner ruled on 2026-12-10; see DRIFT_LOG 2026-12-10:
- Keira Loomis is Keira Halden (0023), and Dante Valen is Dante Kyros (0009). These are name reconciliations only.
- Amelia Rivers is first crew, not a meta persona. This supersedes the "existing drift ruling" line in the character table above.

## Verification re-runs (2026-12-11)
- [`verify-l1guard-20261211/`](verify-l1guard-20261211/README.md): after ORIONCORE #185, the L1 character lookups return `out_of_scope_layer` (route to Aurora) instead of `no_prior_record`.
- [`verify-l3readers-20261211/`](verify-l3readers-20261211/README.md): after ORIONCORE #186, the three L3 THREADCORE lookups that were blocked on 12-09 return RETRIEVED_CANON (glyph agents; v3.5.1_macroready; EOS_SEED_ORION), and the YAML continuity seal reads Aurora_Continuity_Seal_v2.2.5.
