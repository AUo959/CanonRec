# Canon Reconciliation Report — recovered local-only drafts

**Date:** 2026-11-28
**Input:** [`staging/recovered_local_only__2026-11-28/`](../staging/recovered_local_only__2026-11-28/) (18 files) and `canon/L1/station/staging_2026-04/ORION__POLICY__CANON_PROTOCOL__v2.0__2026-04-08.md`
**Target baseline:** CanonRec `main` at the time of this PR
**Layers:** L1 · L2 · L3
**Outcome:** all inputs land as **STAGING**. Nothing is promoted. One drift entry is recorded and resolved by deferring to canon.

---

## 0. Headline

- **The character registries are source documents for canon that already exists.** All 18 L2 characters named in `galactic_union_character_registry.md` and `zylox_and_union_command_character_profiles.md` already have `canon/L2/entities/characters/char_*.json` records, and their roles match. They add provenance and relationship detail. They add no new entities.
- **One real conflict was found:** the ORD drone fleet module recasts two drones' canon roles. Canon wins, and the conflict is recorded in `DRIFT_LOG.md`.
- **New names that canon does not have** (three staff, several protocol and module names) are listed in §3. They need NameService admission before any promotion.
- **One cross-layer ambiguity** (the GUMAS department registry) is flagged in §4.

## 1. Method

1. Secrets and PII regex scan of every input. 0 hits. One README line describing excluded personal notes was redacted before landing, because the repository is public.
2. YAML and JSON parse check.
3. Name and role scan of every named entity against `canon/L1/characters/`, `canon/L1/station/reference_sources/`, `canon/L2/entities/` and existing reports.
4. Per-file routing per [`canon/L2/RESOLUTION_ROUTING__2026-07-21.md`](../canon/L2/RESOLUTION_ROUTING__2026-07-21.md).

The certainty advisor was not run. No input is being proposed above `STAGING`, so there was no tag for it to score.

## 2. Conflict scan

| Draft claim | Canon | Finding | Resolution |
|---|---|---|---|
| `ord_drone_fleet_v1.0.py`: ORD-3 Shadowfax is "response inspection & quarantine", ORD-4 Wisp is "secure transport" | `canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md` §12: ORD-1 Gamma Swarm, Maintenance; ORD-2 Delta Scout, Reconnaissance; ORD-3 Shadowfax, Ethics Monitoring; ORD-4 Wisp, Communications | **Functional divergence.** The draft maps the fleet onto a data pipeline. ORD-1 and ORD-2 are compatible with canon; ORD-3 and ORD-4 are not. | Defer to canon. Drift entry recorded. The code is kept as an implementation sketch only. |
| ORD sub-node names Janus / Kepler / Lucent / Mira | Canon has Janus | Consistent; Kepler, Lucent and Mira are new names | NameService before any promotion |
| Julian Markov as "shuttle bay security" (shuttlecraft registry) and as station security authority (ORD module) | `ORION.ENTITY.0020__julian-markov.md`: Chief Security Officer | Narrower scope, not a contradiction | None |
| "Grand Strategist Lirian Vos" (character registry) | `lirian_vael_torin` | Existing older-name disambiguation | None |
| Zylox (profiles) | `char_zylox_rhaegos` | Match | None |
| Tobias Qin v2.5 profile: title "Principal Engineer, Narrative Logic Interface", ID `ENG_010`, clearance `L3_RESEARCH` | `ORION.ENTITY.0039__tobias-qin.md`: Code/Narrative Systems Engineer, Simulation & Cognitive Systems, `CANON_PROMOTE` | Role and division match. Title, ID and clearance are additions; the profile itself says ID alignment is unresolved. | Partial update candidate. Diff against the canon file before any merge. ID needs the L1 ledger check. |
| `GUMAS_Thermax` as the primary ethics gate (Seed Protocol) | Canon has "Thermax Doctrine" and "Thermax Precedent", no `GUMAS_Thermax` | Naming variant | L3 definition candidate |
| `GUMAS_Staff_Core_Module_Rebuild.json` staff list | All names present in canon except Amelia Rivers, Dante Valen, Keira Loomis | Three new names | NameService |
| Canon Protocol v2.0 §5 is "Conflict Handling" | `aurora-canon-reconciler/SKILL.md` cites "Canon Protocol §5" for Tertiary Canon (simulation exports) | Section numbering differs between protocol versions | If v2.0 is promoted, update the reconciler's §5 citations to the matching v2.0 section |

## 3. Names not in canon

> **Update 2026-12-10:** Two lines below are out of date. (1) Amelia Rivers, Dante Valen and Keira Loomis are resolved: Rivers is now `ORION.ENTITY.0055`; Valen and Loomis are aliases of Dante Kyros and Keira Halden. (2) All six glyph agents (Glyphon, Axiomera, Sentari, Caelion, Velatrix, Harmion) and `LOOMFIELD_ACTIVE` (as `glyph_resonance_layer`) are already in canon: `canon/L3/THREADCORE_UPGRADED_PAYLOAD_v3.5.1_loom_unification.json` carries them with the same roles, so they need no NameService admission. The staged v3.6 `macrodrift` implementation itself remains unpromoted. See `DRIFT_LOG.md`, entry 2026-12-10.

Quantum Agent Forge; Immersive Directive; THREADCORE `macrodrift` (v3.6+) and its six glyph agents (Glyphon, Axiomera, Sentari, Caelion, Velatrix, Harmion); `LOOMFIELD_ACTIVE`; WISP-07; the Halo / Secret Fire / Silvan Ranger modules; ORD sub-nodes Kepler, Lucent, Mira; staff Amelia Rivers, Dante Valen, Keira Loomis; Empathy & Ethics unit.

None is admitted by this PR. Each needs NameService admission if it is promoted.

## 4. Cross-layer flag

`L2/GUMAS_DEPARTMENT_REGISTRY_v1.0.md` is filed as L2 but describes the GUMAS development and simulation environment, including product variants (Aurora Lite, Aurora for Education). That is closer to L3 system scope than to L2 worldbuilding. Confirm the intended layer before promotion.

## 5. Routing and promotion readiness

| File | Layer | Readiness | Next step |
|---|---|---|---|
| `apple_notes_recovery__2026-03-16/L1/AURORA_SEED_PROTOCOL_v1.0.md` | L1 | STAGING | Reconcile `GUMAS_Thermax` against Thermax Doctrine |
| `apple_notes_recovery__2026-03-16/L1/ord_drone_fleet_v1.0.py` | L1 | STAGING, conflicted | Not promotable while ORD-3/ORD-4 diverge. Kept as code reference. |
| `apple_notes_recovery__2026-03-16/L2/GUMAS_DEPARTMENT_REGISTRY_v1.0.md` | L2 (disputed) | STAGING | Layer decision (§4) |
| `apple_notes_recovery__2026-03-16/L2/QUANTUM_AGENT_FORGE_PROTOCOL_v1.0.md` | L2 | STAGING | NameService; compare with CloudBank `quantum_forge` |
| `apple_notes_recovery__2026-03-16/L2/MULTILINGUAL_BEAMFORMING_ARRAY_SEED.md` | L2 | STAGING | Seed only |
| `apple_notes_recovery__2026-03-16/L3/THREADCORE_v3.6_macrodrift_plus.js` | L3 | STAGING | `threadcore-governor` version alignment against existing THREADCORE packets |
| `gumas_sim_2_5_recovered/draft_logic/*` (4) | L2 sim logic | STAGING | Design reference; not entity canon |
| `gumas_sim_2_5_recovered/draft_worldbuilding/galactic_union_character_registry.md` | L2 | Provenance for existing canon | Link from the matching `char_*.json` records if wanted; no promotion needed |
| `gumas_sim_2_5_recovered/draft_worldbuilding/zylox_and_union_command_character_profiles.md` | L2 | Provenance for existing canon | As above |
| `gumas_sim_2_5_recovered/draft_worldbuilding/aurora_shuttlecraft_registry.md` | L1/L2 | STAGING | Check shuttle designations against the crew manifest |
| `gumas_sim_2_5_recovered/draft_worldbuilding/halo_continuity_graft_005.yaml` | L3 | STAGING | NameService for Halo modules |
| `gumas_sim_2_5_recovered/draft_worldbuilding/threadcore_symbolic_deployment_snapshot.yaml` | L3 | STAGING | `threadcore-governor` |
| `intake/TOBIAS_QIN_CHARACTER_PROFILE.md` | L1 | Partial-update candidate | Diff against `ORION.ENTITY.0039`; resolve `ENG_010` |
| `intake/GUMAS_Staff_Core_Module_Rebuild.json` | L1/L2 | STAGING | NameService for the three new staff |
| `canon/L1/station/staging_2026-04/ORION__POLICY__CANON_PROTOCOL__v2.0__2026-04-08.md` | L1 policy | STAGING (self-declared) | Promote with its three siblings; then fix §5 citations |

## 6. Not asserted

- That the draft ORD roles are wrong as engineering. They are wrong only as canon.
- That the new names should or should not be admitted.
- That `ENG_010` is Tobias Qin's correct ID.
