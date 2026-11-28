# Drift Log — L2 Canon Reconciliation Pass
**Date:** 2026-03-19
**Pass:** L2 Canon Population — manifest fix + full character/location/org promotion
**Artifacts affected:** l2_source_manifest.json, all L2 promotion bundles

---

## DRIFT-001 — Path Prefix Mismatch (l2_source_manifest.json)
- **Type:** Configuration drift / broken file references
- **Entities affected:** All 11 L2 source files
- **Description:** `l2_source_manifest.json` referenced paths as `GUMAS_SIM_2.0/...` but source files live at `projects/GUMAS_SIM_2.0/...` relative to workspace root (`Aurora_ORIONCORE_Directory_Main/`). All 11 paths resolved to missing-file warnings on every hourly run since initial deployment. L2 state was entirely empty as a result.
- **Resolution:** Added `projects/` prefix to all 11 paths. All paths confirmed OK. L2 now loads 33 characters, 36 locations, 12 organizations on each run.
- **Status:** RESOLVED — 2026-03-19

---

## DRIFT-002-a — Name Variant: Lirian Vos / Lirian Vael-Torin
- **Type:** Naming inconsistency (shorthand alias used as primary name in one source)
- **Entities affected:** `lirian_vael_torin`
- **Description:** World Bible v0.2 uses "Lirian Vos" throughout; sim `base_state.leaders` uses ID `lirian_vael_torin` with full name "Lirian Vael-Torin". Two different authoritative sources used different name forms.
- **Resolution:** Canonical primary name is "Grand Strategist Lirian Vael-Torin" (sim leader ID is authoritative; more specific). "Lirian Vos" and "Lirian Vael Torin" preserved as aliases. Character promotion file updated accordingly.
- **Status:** RESOLVED — 2026-03-19

---

## DRIFT-002-b — Name Conflict: Commander Lyra Voss / Commander Lyra Veylan
- **Type:** Name collision — two different names for the same character across sources
- **Entities affected:** `lyra_voss`
- **Description:** `L2_GUMAS_RUNTIME_REFERENCE_PACKET_v0.4.md` lists the Judicator Prime XO as "Commander Lyra Veylan". World Bible v0.2 and `galactic_union_characters_updatead.json` (the authoritative updated roster) both use "Commander Lyra Voss". Three sources vs. one.
- **Resolution:** Canonical name is "Commander Lyra Voss". The runtime reference packet entry "Lyra Veylan" is the drift artifact — likely an earlier draft name that was not updated when the character was renamed. "Lyra Veylan" is NOT added as an alias to avoid polluting the alias index with a superseded name.
- **Action required:** ~~The runtime reference packet should be updated to correct "Lyra Veylan" → "Lyra Voss" on the next maintenance pass of that document.~~ COMPLETED 2026-03-19.
- **Status:** RESOLVED — runtime reference packet updated; "Lyra Veylan" retained as alias for cross-reference only

---

## DRIFT-003 — Ship Entities Parsed as Characters (world_bible parser)
- **Type:** Entity kind misclassification
- **Entities affected:** `char_g_u_s_judicator_prime_supercarrier_class_flagship`, `char_g_u_s_valiant_spear`, `char_g_u_s_resolute_dawn`, `char_nemesis_prime_ai_warlord_leviathan_dreadnought`
- **Description:** The `world_bible` parser reads the Fleet/Ships section of the World Bible and classifies all entries as `entity_kind: character`. The Judicator Prime, Valiant Spear, Resolute Dawn, and Nemesis Prime are ships, not characters. They appear in `l2_state.characters` with entity IDs like `char_g_u_s_judicator_prime_*`.
- **Resolution:** These are Phase-2 ship parser stubs. For Phase 1, the Judicator Prime is already correctly registered as a mobile_asset (`VESSEL-GU-001`) via the augmentation layer. The misclassified `char_` entries are low-impact since the operational view uses the correct `mobile_assets` list. Will be properly resolved when the `ship_registry` parser is activated in Phase 2.
- **Status:** DEFERRED — Phase 2 activation; note added to promotion bundle

---

## DRIFT-004 — Voss Surname False Faction Binding
- **Type:** Inference false positive
- **Entities affected:** `char_commander_lyra_voss`, `char_darek_voss`, `char_kael_voss`
- **Description:** The `_apply_runtime_bindings` name-compatibility check was matching the surname "Voss" in these three characters against "Aelindra Voss-Aurai" (Elari Ascendancy leader), producing a spurious `elari_ascendancy` binding alongside the correct `galactic_union` binding.
- **Resolution:** Documented in promotion bundle with correct `faction_bindings: ["galactic_union"]` override. The false binding does not affect the engine's internal state (which uses the properly-typed leader objects) — it only manifests when `build_l2_state_bundle` is called with a raw dict base_state instead of the typed `GUMASState` object.
- **Status:** NOTED — false positive is inert in production engine runs; corrected in promotion file

---

## DRIFT-005 — 13 Non-GU Faction Leaders Had No World Bible Profiles
- **Type:** Source coverage gap (not a conflict)
- **Entities affected:** virex_talvaren, theryn_kaelvakar, rhaegon_torr_kai, nemesis_core, prime_construct_leader, vailen_rix, malrik_voska, qellan_vyss, aelindra_voss_aurai, drenn_korvath, thessa_nai_oruun, sivaen_the_driftcaller, (varek_norr)
- **Description:** These 13 leaders were in `sim.base_state.leaders` and fully active in simulation since Turn 1 but had no World Bible profiles, no L2 character entries, and no faction bindings in the L2 state. They were incorrectly flagged in the Reconciliation Report v1.0 as "requiring authoring" before all sources had been checked.
- **Resolution:** Full profile search confirmed all 13 have documented sources: `scenarios.py` (role + cognitive bias for all 13), `L2_GUMAS_RUNTIME_REFERENCE_PACKET_v0.4.md` (role + faction + aliases for Virex, Theryn, Rhaegon, Nemesis Core, Vailen Rix, Malrik Voska, Prime Construct), and `galactic_union_characters_updatead.json` (full profile for Prime Construct). Qellan Vyss, Aelindra Voss-Aurai, Drenn Korvath, Thessa Nai-Oruun, and Driftcaller Sivaen are simulation-generated leaders with no external documentation — correctly tagged STAGING. All 13 included in `L2_CHARACTER_PROMOTIONS__v1.0__2026-03-19.json`.
- **Status:** RESOLVED — 2026-03-19

---

## Summary of Promotion Artifacts Produced

| File | Contents | Count |
|---|---|---|
| `L2_CHARACTER_PROMOTIONS__v1.0__2026-03-19.json` | Characters | 29 total: 9 CANON_PROMOTE, 20 STAGING |
| `L2_LOCATION_PROMOTIONS__v1.0__2026-03-19.json` | Locations | 36 total: 13 CANON, 23 STAGING |
| `L2_ORGANIZATION_PROMOTIONS__v1.0__2026-03-19.json` | Organizations | 12 total: 12 STAGING |
| `L2_CANON_RECONCILIATION_REPORT__v1.0__2026-03-19.md` | Full reconciliation report | — |
| `l2_source_manifest.json` | Manifest path fix | 11 paths corrected |

**Outstanding action (runtime reference packet):** Update "Commander Lyra Veylan" → "Commander Lyra Voss" in `L2_GUMAS_RUNTIME_REFERENCE_PACKET_v0.4.md` on next maintenance pass.
