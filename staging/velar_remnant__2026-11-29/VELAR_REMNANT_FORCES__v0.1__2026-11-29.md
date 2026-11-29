# Velar Remnant Forces — Staging Dossier v0.1

**Status:** STAGING. Nothing in this file is promoted.
**Pass:** Velar Remnant Reconciliation — 2026-11-29
**Layer:** L2 (GUMAS). No L1 bridge.
**Claims:** every statement cites a canon record or a claim in
[`CLAIM_LEDGER__VELAR_REMNANT__2026-11-29.json`](CLAIM_LEDGER__VELAR_REMNANT__2026-11-29.json) (`CLM-…`).
**Conflict scan:** [`reports/RECONCILIATION_REPORT__2026-11-29__VELAR_REMNANT.md`](../../reports/RECONCILIATION_REPORT__2026-11-29__VELAR_REMNANT.md)

---

## 1. Frame

- The **Velari people** are not the **Velar Imperium state** (`species_velari.distribution`).
- Many former Velar core worlds are now **Galactic Union members**. Vel-Surak is the attested case (`polity_velar_imperium.successor_and_remnant_disposition`). The Union keeps formal embassies on Velari worlds (CLM-014).
- What persists in arms is a **remnant**: the post-imperial factions that came out of the Fracture War (~90–100 years ago, canon timeline FE-E1). They hold the Velar Crescent (`loc_zone_velar_crescent`).
- Velari live about 200 years (`species_velari.biology`). Officers who fought in the Fracture War can still be serving. The "legacy officer corps" (CLM-002) is therefore a living cohort as well as a tradition.

## 2. The three remnant forces

| | Imperial Loyalists | Outer Colony Warlords | Republican Reformists |
|---|---|---|---|
| Record | `org_imperial_loyalists` | `org_outer_colony_warlords` | `org_republican_reformists` |
| Leader | Lord Marshal Virex Tal'Varen (CLM-001). Sira Velkonn, Heir-Apparent, leads the house fleets. | Warlord Jaxx Tyren (CLM-010), the canon Velar separatist who rejects imperial rule | Councillor Thalen Rynn (political) |
| Aim | Restore centralized imperial rule | Survival and local dominance | Union integration |
| Base | Older core-world houses, legacy officer corps, security services (CLM-002) | Resource planets, fortress-moons, abandoned shipyards, ex-legion enclaves (CLM-007) | Urban professionals, educators, merchant blocs, younger officer corps (CLM-011) |
| Armed forces | House legacy fleets (Velkonn House Fleet; dormant fleets reactivated in the Nyros Expanse). Margrave Orders on the borders. The Wardens (ground and internal security). Imperial Intelligence. | Privatized navies built from seized legacy hulls (CLM-008, CLM-009) | Planetary defence only, with Union joint operations (CLM-011) |
| Doctrine | Fleet concentration and decapitation strikes (CLM-004). Legacy technology over AI systems (CLM-005). | Raiding, ambush, hostage economies (CLM-008). Tactical improvisation over formal doctrine (CLM-009). | Defensive modernization (CLM-011) |
| Weakness | Infighting between houses; a centre that keeps its subordinates divided on purpose | Fragmented; depends on smuggling and mercenaries | Branded as traitors; vulnerable to assassination |

Remnant-adjacent, not one of the three: **Pirate Queen Theryn Kael'Vakar** and her confederation around the *Khar'Thyrix*. She is hunted by the Loyalists and corresponds with Sira Velkonn (CLM-018). Whether the *Khar'Thyrix* is a legacy Velar hull stays UNCONFIRMED (CLM-019).

## 3. Loyalist command

```
Lord Marshal Virex Tal'Varen ............ Supreme Military Commander (CANON)
 ├─ Sira Velkonn ......................... Heir-Apparent; house fleets (CANON)
 │   └─ Velkonn House Fleet and other house legacy fleets
 ├─ Margrave Orders ...................... border-system governors (CANON institution; some rogue)
 ├─ High Warden Kryss Varnai ............. Wardens: occupation forces, Deterrence Battalions (STAGING)
 └─ Mistress Daela Syrix ................. Imperial Intelligence Cohort (STAGING)
```

- **Divide and rule is a design property.** Tal'Varen keeps Varnai and Syrix in deliberate conflict (canon capsule traits; CLM-006). In battle terms, cross-arm coordination is weak by intent, and the centre is strong.
- **Varnai is not a fleet commander.** His command is ground, occupation and internal security. A naval battle should not field him as an admiral. An occupation or planetary-assault scenario can.
- **Sira Velkonn is the Loyalist fleet commander that canon supports.** She is a "Battle-Tested Commander" who "commands loyal noble houses and dormant fleets" (CLM-017). Her standing directive is to avoid full confrontation with the Union "for now".

## 4. Hulls

There is still **no in-world Velar ship class** anywhere in canon or in the archives searched. The five CloudBank draft classes land here at STAGING as **role archetypes** (`fleet/`):

| Class (draft name) | Role grounded in canon | Fielded by |
|---|---|---|
| Velar Legacy House Flagship | House fleet command ship | Loyalists |
| Velar Legacy Line Cruiser | Line combatant of a reactivated legacy fleet | Loyalists; Warlords (seized) |
| Velar House Tender | Repair and resupply for laid-up hulls | Loyalists |
| Velar Margrave Escort | Border defence of a Margrave command | Margrave Orders; rogue Margraves |
| Velar Outrider | Screening and raiding | Loyalists; Warlords |

The industrial basis is canon-consistent. The Velar shipbuilding tradition is retrofits and modular hull work (CLM-013). That fits century-old hulls brought back into service.

**No cloaking.** Canon gives no basis for Velar cloaking or stealth. The only "cloaking" hit in the archive is the Union Sentinel-Class Hunter Vessel, which is a Union asset.

## 5. Boarding and the Sentinel lineage

- The Celestial Surge (~150 years ago) produced **early Sentinel prototypes** (canon timeline IA-E2).
- In the Fracture War, some breakaway systems were **backed by rogue Sentinels** (CLM-014).
- Tal'Varen **favours Sentinel-style command structures** modelled on the Union's (CLM-015).
- Loyalist doctrine is **decapitation** (CLM-004). Both canon fleet battles (Kaelor's Rift, Dark Star) were decided by boarding a command node.

Reading (owner ruling 2026-11-29: Velar-era prototypes are depth, not conflict): boarding against command nodes has a canon basis on the Loyalist side. The Warlords' basis is capture rather than decapitation. "Hostage economies" and "seizing fragmented fleets" both call for taking hulls intact. No Velar suit hardware or performance is asserted.

## 6. Battle-sim implications (for the GUMAS battle-runtime thread; not applied here)

These are **suggested** side-doctrine values for the CloudBank draft doctrine records. They are tagged by basis and should be set by the thread that owns that code.

| Axis | Loyalists (current draft) | Suggested | Basis |
|---|---|---|---|
| `boarding_preference` | 500 (GAP) | 650, INFERRED_FROM_CANON | Decapitation doctrine + Velar Sentinel lineage (§5) |
| `centralization` | 750 | keep | — |
| `coordination` | 380 | keep | Divide-and-rule (§3) |
| `aggression` | 500 | keep | Sira's "avoid full confrontation, for now" vs Tal'Varen's hard line |

| Axis | Warlords (no record yet) | Basis |
|---|---|---|
| `boarding_preference` | high, for capture | Hostage economies; seizing fleets (CLM-008, CLM-009) |
| `coordination` | low | Fragmented; loyalty is transactional (Outer Creed) |
| `centralization` | low | Reputation through action, not titles (CLM-009) |
| `risk_tolerance` | high | "Might makes right", "victory justifies leadership" |
| `defensive_bias` | low; raids and ambushes | CLM-008 |

Reformists field no expeditionary fleet. They belong in planetary-defence scenarios, alongside Union forces.

## 7. Open, by design

- No Velar hull canon (names, figures, armament). Owner-authored or source-found only.
- `Vel-5A` (the world of the suppressed Republican uprising) has no location record. It is queued, not placed.
- Praetor Halvek (Economic Bureau) is attested only as a name inside other profiles. Held, not recorded (report §3).
