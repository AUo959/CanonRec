# L2 Canon Reconciliation Report
**Date:** 2026-03-19
**Input:** All active L2 source files referenced in `l2_source_manifest.json`
**Layer:** L2 (GUMAS)
**Entities processed:** 66 total (16 characters, 8 ships, 35 locations, 7 organizations)
**Prepared by:** Aurora Canon Reconciler — Turn 182 session

---

## Executive Summary

The L2 layer in the sim is entirely empty at Turn 182 — not because the source content is missing, but because of a **path prefix mismatch** in the `l2_source_manifest.json`. All 11 source files exist on disk but are unreachable by the engine. Fixing one line pattern restores all active parsers immediately.

Beyond the path fix, this report identifies:
- **8 GU faction leaders** fully matched between the World Bible and `sim.base_state.leaders` — ready for L2 character promotion.
- **8 Judicator Prime crew** present in the World Bible but absent from the sim's leader roster — these are the highest-value L2 additions for visualization (named ops actors tied to the GU's most powerful ship).
- **13 non-GU faction leaders** in the sim with no World Bible profiles yet — require authored profiles before L2 promotion.
- **35 locations** in the Location Authority Table, 13 CANON-tagged, 22 STAGING — ready to inject into the `locations` dict.
- **3 phase-2 parsers** (ship_registry, runtime_reference_packet, origin_dossier_logistics) are no-op stubs — ships require a separate phase to activate.

---

## Section 1: Root Cause — Path Prefix Mismatch

**File:** `GUMAS_SIM_2.5/FORGE__GUMAS_v3.0__2026-02-19/l2_source_manifest.json`

The engine computes `workspace_root` as `Aurora_ORIONCORE_Directory_Main/`. Source files exist at `Aurora_ORIONCORE_Directory_Main/projects/GUMAS_SIM_2.0/...`. The manifest references them as `GUMAS_SIM_2.0/...` — missing the `projects/` prefix.

| Manifest path (broken) | Actual path (working) |
|---|---|
| `GUMAS_SIM_2.0/03_SIMULATION/Location_Data/...` | `projects/GUMAS_SIM_2.0/03_SIMULATION/Location_Data/...` |
| `GUMAS_SIM_2.0/02_DEVELOPMENT/Project_Main/...` | `projects/GUMAS_SIM_2.0/02_DEVELOPMENT/Project_Main/...` |
| `GUMAS_SIM_2.0/03_SIMULATION/Entity_Profiles/...` | `projects/GUMAS_SIM_2.0/03_SIMULATION/Entity_Profiles/...` |
| `GUMAS_SIM_2.0/03_SIMULATION/Mission_Logs/...` | `projects/GUMAS_SIM_2.0/03_SIMULATION/Mission_Logs/...` |
| `GUMAS_SIM_2.0/04_DOCUMENTATION/...` | `projects/GUMAS_SIM_2.0/04_DOCUMENTATION/...` |

**Fix required:** Add `projects/` prefix to all 11 paths in the manifest. This is a data config change, not a source code modification.

**Effect:** Immediately unblocks all 5 active parsers (`world_bible`, `location_authority_table`, `marshals_ledger`, `marshals_sim_capture`, `mission_csv`) on the next hourly run.

---

## Section 2: Parser Status

| Source ID | Parser | Status | Entities it loads |
|---|---|---|---|
| `world_bible` | `_parse_world_bible` | **ACTIVE** | Characters + Organizations |
| `location_authority_table` | `_parse_location_authority_table` | **ACTIVE** | Locations |
| `marshals_ledger` | `_parse_marshals_ledger` | **ACTIVE** | Characters (Marshals), Organizations, Ships |
| `marshals_sim_capture` | `_parse_marshals_sim_capture` | **ACTIVE** | Characters (Marshals) |
| `varek_norr_profile` | `_parse_mission_csv` | **ACTIVE** | Characters (Norr profile) |
| `obsidian_dawn_briefing` | `_parse_mission_csv` | **ACTIVE** | Characters, Locations (mission context) |
| `obsidian_dawn_execution` | `_parse_mission_csv` | **ACTIVE** | Characters, Locations |
| `obsidian_dawn_outcome` | `_parse_mission_csv` | **ACTIVE** | Characters, Locations |
| `runtime_reference_packet` | `_parse_runtime_reference_packet` | **STUB** (Phase-2) | Nothing until phase activated |
| `ship_registry` | `_parse_ship_registry` | **STUB** (Phase-2) | Nothing until phase activated |
| `origin_dossier_logistics` | `_parse_origin_dossier_logistics` | **STUB** (Phase-2) | Nothing until phase activated |

---

## Section 3: Validation Summary — Characters

### 3A: World Bible → Sim Leader Matches (GU Leadership, 8 entities)

All 8 are fully matched. World Bible provides traits, reputation, relationship graph, and decision style that are absent from `sim.base_state.leaders`. Promoting these to L2 `characters` adds that depth to every turn's operational view.

| World Bible Name | Sim Leader ID | Certainty | Status |
|---|---|---|---|
| Chancellor Zylox | `zylox_rhaegos` | **CANON_PROMOTE** | All fields present; no conflicts |
| High Chancellor Renn Valcor | `renn_valcor` | **CANON_PROMOTE** | All fields present; no conflicts |
| General Kael Durn | `kael_durn` | **CANON_PROMOTE** | All fields present; no conflicts |
| Grand Strategist Lirian Vos | `lirian_vael_torin` | **CANON_PROMOTE** | Name variant: "Vos" vs "Vael-Torin" — see Drift §6 |
| Chief Marshal Vael Saros | `vael_saros` | **CANON_PROMOTE** | All fields present; no conflicts |
| Admiral Selene Arcturus | `selene_arcturus` | **CANON_PROMOTE** | All fields present; no conflicts |
| Director Callan Deyrus | `callan_deyrus` | **CANON_PROMOTE** | All fields present; no conflicts |
| Minister Anaya Ral-Seyr | `anaya_ral_seyr` | **CANON_PROMOTE** | All fields present; no conflicts |

### 3B: World Bible Characters NOT in Sim Leaders — Judicator Prime Crew (8 entities)

These are the highest-value L2 additions. They give the GU's flagship a named crew that can appear in event spotlights, intelligence reports, and operational views. They require a new `ship_id` linkage to `GUS_JUDICATOR_PRIME`.

| World Bible Name | Proposed canonical_id | Role | Certainty | Notes |
|---|---|---|---|---|
| Captain Alric Tann | `alric_tann` | CO, Judicator Prime | **STAGING** | Full profile in WB; no sim.leader entry — intended as ship-level actor |
| Commander Lyra Voss | `lyra_voss` | XO, Judicator Prime | **STAGING** | Full profile; check for alias conflict with `Kael Voss` (Marshal, different person) |
| Major Elias Radek | `elias_radek` | Sentinel-Commander | **STAGING** | Full profile; cross-links to `vael_saros` (Ally) and `elias_drayen` (Combat Partner) |
| Dr. Adrienne Kovas | `adrienne_kovas` | CSO, Judicator Prime | **STAGING** | Full profile; cross-links to `prime_construct_leader` (Respected by) |
| Doctor Nia Veran | `nia_veran` | CMO, Judicator Prime | **STAGING** | Partial profile in WB — role/allegiance/traits present |
| Chief Engineer Rhen Kailo | `rhen_kailo` | CE, Judicator Prime | **STAGING** | Named in WB; appears in `adrienne_kovas` relationships — minimal profile |
| Lieutenant Arin Tavos | `arin_tavos` | Crew, Judicator Prime | **UNCONFIRMED** | Named but no dedicated profile block |
| Marshal-Captain Elias Drayen | `elias_drayen` | Senior Marshal | **STAGING** | Named in WB; appears in `elias_radek` relationships — partial profile |

### 3C: Sim Leaders with No World Bible Profile (13 entities)

These leaders are fully live in the simulation (some running civil_war insurgencies) but have no canon character profiles. They are the **largest narrative gap** for non-GU factions. These require authored profiles before L2 promotion — they cannot be auto-populated from existing sources.

| Sim Leader ID | Name | Faction | Insurgency Phase | Priority |
|---|---|---|---|---|
| `virex_talvaren` | Lord Marshal Virex Tal'Varen | Velar Imperium | civil_war | HIGH — most powerful rival faction |
| `theryn_kaelvakar` | Pirate Queen Theryn Kael'Vakar | Outer Colonies | civil_war | HIGH — active insurgent leader |
| `rhaegon_torr_kai` | Supreme Commander Rhaegon Torr-Kai | Separatist Confederation | civil_war | HIGH — direct threat to GU |
| `nemesis_core` | Nemesis Core Intelligence | AI-Warlord Collective | civil_war | HIGH — AI antagonist |
| `vailen_rix` | Executive Commander Vailen Rix | PMC Syndicate | active | MEDIUM |
| `malrik_voska` | Supreme War-Chaplain Malrik Voska | Crimson Pact | active | MEDIUM |
| `qellan_vyss` | Board Sovereign Qellan Vyss | Zyphari Compact | active | MEDIUM |
| `aelindra_voss_aurai` | Luminary Aelindra Voss-Aurai | Elari Ascendancy | active | MEDIUM |
| `drenn_korvath` | Resonance Chief Drenn Korvath | Vorran Clans | active | LOW |
| `thessa_nai_oruun` | Elder Inscriber Thessa Nai-Oruun | Kaelar Orders | active | LOW |
| `sivaen_the_driftcaller` | Driftcaller Sivaen | Tharaxian Nomads | active | LOW |
| `prime_construct_leader` | Prime Construct | Prime Construct Polity | stable | LOW |
| `varek_norr` | Director Varek Norr | Galactic Union | — | MEDIUM — mission CSV profile available |

> **Note on Varek Norr:** A mission CSV profile exists (`Director_Varek_Norr_-_Profile___Capabilities.csv`). It provides Background, Strengths, Weaknesses, Tactical Mindset, and Leadership Style. Sufficient to produce a STAGING character entry immediately.

---

## Section 4: Validation Summary — Locations

**Source:** Location Authority Table (LAT) v0.1 — 35 entries

| Certainty | Count | Notes |
|---|---|---|
| CANON | 13 | 7 macro-zones + 6 system placeholders (GU-CORE-01, GU-LOG-01, etc.) |
| STAGING | 22 | Named worlds, nebulae, anomaly regions, precursor sites |

All 35 are ready to inject into `l2_state.locations` once the path fix is applied. No conflicts found with existing sim faction assignments. Notable CANON locations relevant to current sim state:

- **Inner Mid-Disk Core Zone** — GU heartland; relevant to `galactic_union` stability tracking
- **Contested Frontier Band** — Active insurgency territory for `outer_colonies` and `separatist_confed`
- **Velar Crescent (Post-Imperial Fault Line)** — `velar_imperium` core zone

Notable STAGING locations that enrich event spotlights:
- **Kaelor's Rift** — Named in WB (Captain Tann "Led Victory at Kaelor's Rift"); ties character and location
- **Blackreach Station** — Operation Silent Dagger target; mission log location
- **Silent Bastion** — Asteroid belt intelligence hub; directly relevant to current intel saturation events
- **Hollow Expanse** — Shadow logistics zone; relevant to `pmc_syndicate` and `crimson_pact` operations

---

## Section 5: Validation Summary — Organizations

Organizations auto-created by the `world_bible` parser when character roles reference known org names. These will populate `l2_state.organizations` once the path fix is applied:

| Organization | Type | Anchor | Certainty |
|---|---|---|---|
| Galactic Union | polity | `galactic_union` faction | STAGING |
| Union Senate | legislative | `renn_valcor` | STAGING |
| Union Marshals | law_enforcement | `vael_saros` | STAGING |
| Union Naval Forces | military | `selene_arcturus` | STAGING |
| Union Intelligence Bureau (UIB) | intelligence | `callan_deyrus` | STAGING |
| Office of Strategic Diplomacy (OSD) | diplomatic | `varek_norr` | STAGING |
| Armada Nova Systems | military-industrial | marshals_ledger | STAGING |

---

## Section 6: Drift Artifacts

### DRIFT-001 — Name Variant: Lirian Vos / Lirian Vael-Torin
- **Source:** World Bible uses "Lirian Vos"; `sim.base_state.leaders` uses `lirian_vael_torin` / "Lirian Vael-Torin"
- **Type:** Naming inconsistency (hyphenated surname vs. shortened alias)
- **Resolution:** `Lirian Vael-Torin` is the canonical full name (sim leader ID is authoritative). "Vos" is the working shorthand in the World Bible. Add "Lirian Vos" as an alias in the L2 character entry.
- **Status:** RESOLVED — alias mapping

### DRIFT-002 — Lyra Voss / Kael Voss alias collision risk
- **Source:** `Commander Lyra Voss` (Judicator Prime XO) and `Kael Voss` (Marshal-Phantom, Operation Silent Dagger) share the surname "Voss"
- **Type:** Potential alias ambiguity
- **Resolution:** Assign canonical IDs `lyra_voss` and `kael_voss_phantom` respectively. The world_bible parser's alias index will need these IDs to be distinct. Flag for review when the marshals_sim_capture parser loads.
- **Status:** PENDING — requires user confirmation that these are two separate people

### DRIFT-003 — Phase-2 ship parsers are stubs; World Bible has named ships
- **Source:** World Bible §5.2 names `G.U.S. Judicator Prime`, `Nemesis Prime`, `G.U.S. Valiant Spear`, `G.U.S. Resolute Dawn`. Ship registry parser is a no-op.
- **Type:** Deferred layer (intentional)
- **Resolution:** Ships are reserved for Phase 2. For now, the `Judicator Prime` can be referenced as a `location` (mobile asset flag) to enable Tann/Voss/Radek crew entries without waiting for phase-2.
- **Status:** DEFERRED — Phase 2 activation out of scope for this pass

### DRIFT-004 — Marshals characters from Operation Silent Dagger not in any faction roster
- **Source:** `Commander Aric Thal`, `Lior Serath`, `Veyna Koris`, `Kael Voss`, `Darek Voss` (KIA) from marshals_ledger
- **Type:** Unanchored characters (no faction_id assignment in source)
- **Resolution:** All should be assigned `faction_id: galactic_union`, `sub_org: galactic_marshals`. Darek Voss is KIA — set `status: deceased` in entity.
- **Status:** RESOLVED in proposed promotion files

---

## Section 7: Promotion Assessment Summary

| Entity Class | Count | CANON_PROMOTE | STAGING | UNCONFIRMED | Needs Authoring |
|---|---|---|---|---|---|
| Characters (GU leaders, WB-matched) | 8 | **8** | 0 | 0 | 0 |
| Characters (Judicator Prime crew) | 8 | 0 | 6 | 2 | 0 |
| Characters (Varek Norr, mission CSV) | 1 | 0 | 1 | 0 | 0 |
| Characters (Marshal operatives) | 5 | 0 | 4 | 1 | 0 |
| Characters (non-GU faction leaders) | 13 | 0 | 0 | 0 | **13** |
| Locations (CANON-tagged in LAT) | 13 | **13** | 0 | 0 | 0 |
| Locations (STAGING in LAT) | 22 | 0 | **22** | 0 | 0 |
| Organizations | 7 | 0 | **7** | 0 | 0 |

---

## Section 8: Action Items (User Decisions Required)

1. **APPROVE manifest path fix** — Add `projects/` prefix to all 11 paths in `l2_source_manifest.json`. This unblocks all L2 entity loading on the next hourly run. (Config change, not source code.)

2. **CONFIRM Drift-002** — Are `Commander Lyra Voss` (Judicator Prime XO) and `Kael Voss` (Marshal-Phantom) two distinct people, or the same person? Confirm before alias index is written.

3. **APPROVE GU leader CANON_PROMOTE batch** — 8 characters are fully validated with no conflicts. Ready to produce promotion-ready files immediately.

4. **REVIEW Judicator Prime crew** — 6 STAGING crew entities are ready to produce. Decide whether to include Rhen Kailo and Arin Tavos (thin profiles) or hold them at UNCONFIRMED.

5. **AUTHOR non-GU faction leaders** — 13 faction leaders (including the 4 currently leading civil_war insurgencies) have no World Bible profiles. These are the biggest visualization gap for non-GU events. Recommend authoring at minimum: Virex Tal'Varen, Theryn Kael'Vakar, Rhaegon Torr-Kai, Nemesis Core.

6. **CONFIRM Judicator Prime as mobile_asset vs. location** — To enable crew entries without waiting for Phase-2 ship parsers, the ship can be registered as a `location` with `mobile: true`. Approve this workaround?

---

## Next Steps (Proposed)

**Immediate (no authoring required):**
- Apply manifest path fix → re-run sim → verify L2 loads correctly
- Produce 8 GU leader CANON_PROMOTE files
- Produce 35 location entries from LAT
- Produce 7 organization entries

**Short-term (authoring required):**
- Author profiles for 4 civil_war faction leaders (Virex, Theryn, Rhaegon, Nemesis Core)
- Produce 6 Judicator Prime crew STAGING files

**Phase 2 (engine work):**
- Activate ship_registry parser → load named capital ships
- Activate runtime_reference_packet → load logistics node data
- Activate origin_dossier_logistics → load faction trade routes
