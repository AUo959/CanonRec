# Canon Reconciliation Report — Velar remnant forces

**Date:** 2026-11-29
**Input:**
- Raw archive `archives/unzipped/ZIP_Archives/9c9ce296…/conversations.json` (ORIONCORE workspace, owner's machine). 68 messages matched the Velar search terms. The ones used are the Character & Lore Thread (2025-03-23), "GUMAS - Core Module Buildout", and "V0 GUMAS Specs" (2026-01-27, "Velar Dossier (Staging Packet)").
- CloudBank `simulation/drafts/velar_remnant/` (five DRAFT ship classes and the Loyalist doctrine record, PR #1746).
- CloudBank-adjacent v2 prototype `archives/recovered_prototypes/gumas_v2_tactical/modules/gumas/scenarios.py` (ORIONCORE). Checked for exclusion only.

**Target baseline:** CanonRec `main` at `eecd868`
**Layer:** L2
**Outcome:** 2 new characters, 20 claims against existing records, and 5 ship-class archetypes land at **STAGING** (two claims at UNCONFIRMED) in [`staging/velar_remnant__2026-11-29/`](../staging/velar_remnant__2026-11-29/). **Nothing under `canon/` is modified.** Two exclusions are recorded in `DRIFT_LOG.md` and resolved by deferring to canon.

---

## 0. Headline

- **The separatist is Warlord Jaxx Tyren**, already CANON. The pass links him to `org_outer_colony_warlords` (CLM-010). He rejects imperial rule and is Sira Velkonn's open rival.
- **High Warden Kryss Varnai** and his rival **Mistress Daela Syrix** are recovered Loyalist figures. They pass the selection test that `char_vaxtan_rhel` failed. The owner chose them, full profiles exist, and the Origin Thread Synthesis §16.1 lists them as "on record" beside the canonical Tal'Varen and Kael'Vakar.
- **Varnai commands ground and internal-security forces, not a fleet.** Sira Velkonn is the Loyalist fleet commander that canon supports.
- **The Imperial Loyalists' leadership linkage is closed.** The source names "Lord Marshal Virex Tal'Varen" in full beside "Imperial Loyalists: Centralized under Tal'Varen" (CLM-001).
- **Remnant doctrine now has a source.** Loyalists: fleet concentration and decapitation strikes. Warlords: raiding, ambush, hostage economies, improvisation. Reformists: defensive modernization with the Union (planetary defence).
- **There is still no Velar hull canon.** The five draft classes survive only as role archetypes at STAGING.
- **There is no basis for Velar cloaking.** **There is a basis for Loyalist boarding,** via the Velar-era Sentinel lineage and decapitation doctrine.

## 1. Method

1. Extracted every archive message matching the Velar terms (Varnai, Tyren, Margrave, Velkonn House Fleet, legacy officer corps, dormant fleets, and others) and read the profiles and dossiers in full.
2. Name, alias and office scan of every named figure against `canon/` (all layers), `staging/` and `reports/`. Kryss Varnai and Daela Syrix appear only in the Origin Thread Synthesis. Praetor Halvek, Vel-5A, Deterrence Battalions, Restoration Protocol and Second Consolidation appear nowhere in canon.
3. Structural check of every claim against the committed Velar records: `polity_velar_imperium`, `species_velari`, the three faction orgs, `org_house_velkonn`, `char_sira_velkonn`, `char_jaxx_tyren`, `char_virex_talvaren` and its capsule, `char_theryn_kaelvakar`, `polity_outer_colonies`, `loc_nyros_expanse`, and timeline IA-E1, IA-E2 and FE-E1.
4. `validate_entity.py` (L2 character) on both new records: 10 of 10 required fields, PASS, no findings.
5. `reconciliation_advisor.py` on both characters and the five classes (§4).
6. Secrets and PII scan of every landed file (§7).

## 2. Conflict scan

| Draft claim | Canon | Finding | Resolution |
|---|---|---|---|
| v2 prototype: "Emperor Kalas Vex" leads `velar_imperium`; "Velar Hammer Fleet" based at `velar_throne` | The Imperium has no reigning emperor. It is fractured; Tal'Varen is Supreme Military Commander and Sira Velkonn is Heir-Apparent. No throne world exists. | **Contradiction** | Excluded. Defer to canon. Drift entry. |
| V0 dossier: Velari lifespan "longer than baseline humans by ~20–40%" | `species_velari.biology`: about 200 years | **Contradiction** (the source itself marked it UNCONFIRMED) | Excluded. Defer to canon. Drift entry. |
| Lore thread: Celestial Surge "roughly 300 years ago" | Timeline: Sahn'Darith Accord ~300 years ago; Celestial Surge ~150 years ago | Date slip in the source; canon already reconciled the conquest era to ~300 years ago | Canon dates stand. No claim relies on the source date. |
| Tal'Varen "Supreme Leader … de facto head of state" | Canon: Supreme Military Commander; Sira Velkonn is Heir-Apparent | Compatible: a military regent over an uncrowned heir | Recorded (CLM-016). No relationship between them asserted. |
| Tal'Varen "controls a militarized core territory" | Former core worlds absorbed into the Union; remnant confined to the Crescent | Compatible: the Crescent has its own Core World zone (`loc_vel_core_01`) | No change |
| "Wardens" / "High Warden" | Union Warden-Class Cruiser; Sentinel-Warden suit variant | Shared word, different institutions | Disambiguation recorded on `char_kryss_varnai`, as canon already does for the Velar "Lord Marshal" |
| Jaxx Tyren as Outer Colony Warlords leader | `char_jaxx_tyren` bound to `outer_colonies`; `org_outer_colony_warlords` bound to `velar_imperium` | Not a conflict. `polity_outer_colonies` already says the Warlords hold local power inside the bloc. | Link added as a claim; bindings unchanged |
| Pirate-queen hook: "wielding a legacy Velar warship" | `vessel_oc_001` Khar'Thyrix is a Leviathan-Class Dread-raider, `outer_colonies` | Unverified design hook | UNCONFIRMED (CLM-019) |

## 3. Held back

| Item | Why |
|---|---|
| Praetor Halvek (Economic Bureau) | Named inside Tal'Varen's and Syrix's profiles but never profiled. Offered three times as a "next option" and never developed. An attested name with no attributes is not enough for a record. |
| Ghost officer / phantom fleets | Unselected design hook (CLM-020, UNCONFIRMED). |
| Velari AI-hybrid exile; noble reformist senator | Unselected hooks. Not recorded. |
| Syrix's psychological backstory | Generative characterization, excluded on the rule applied to Sira Velkonn's proposed backstory. |
| V0 dossier species items (adaptation mechanism, dimorphism) | Out of scope for this pass. The lifespan item conflicts (§2). |
| Velar cloaking | No source. |

## 4. Promotion assessment

| Entity | Advisor | Tag landed | Note |
|---|---|---|---|
| `char_kryss_varnai` | CANON_PROMOTE 7.70 = STAGING 7.70, Δ 0.00, confidence 0.05; gap: review_status | **STAGING** | A tie is not a recommendation for the higher bar (DRIFT_LOG 2026-09-08). Under the standing rule, clean discovered detail is promotable on owner approval of the commit. |
| `char_daela_syrix` | Same | **STAGING** | Same |
| CLM-001 to CLM-018 | n/a (claims) | **STAGING** | Conflict-free enrichments of committed records |
| CLM-019, CLM-020 | n/a | **UNCONFIRMED** | Design hooks, not in-world statements |
| 5 × `cls_draft_velar_*` | STAGING 6.38, confidence 0.14; gap: provenance_strength 0.06 | **STAGING** (from DRAFT) | Roles are grounded in canon; the classes are archetypes. They promote only when a source or the owner supplies hull canon. |

## 5. Action items

1. **Owner:** approve promotion of `char_kryss_varnai` and `char_daela_syrix` and claims CLM-001 to CLM-018 into `canon/`, or leave them at STAGING. Neither has an open conflict.
2. **Owner (optional):** author Velar hull canon. That is the only route for the five archetypes above STAGING.
3. **Battle-runtime thread:** consider the suggested doctrine values in `VELAR_REMNANT_FORCES__v0.1__2026-11-29.md` §6, including Loyalist `boarding_preference` and a first Warlord doctrine record. Not applied here, because that code belongs to that thread.
4. **Queue:** `Vel-5A` location referent; Praetor Halvek, if a source ever profiles him.

## 6. Not asserted

- Any kinship or command relationship between Tal'Varen and Sira Velkonn beyond what canon already holds.
- That the *Khar'Thyrix* is a Velar hull.
- Any Velar ship name, hull figure, armament or performance number.
- That the suggested doctrine numbers are canon. They are inferences for a simulation.

## 7. Secrets scan

`detect-secrets scan` over every changed file found 0 results. A regex scan for keys, tokens, emails and private paths found 0 real hits; the only matches were the words "secretly" and "secretive" in character text. Archive paths are repository-relative (`archives/unzipped/…`), the form canon already uses.
