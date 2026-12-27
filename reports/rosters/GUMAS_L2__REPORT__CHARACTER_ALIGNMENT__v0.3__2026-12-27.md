# GUMAS L2 character alignment

**Version:** 0.3 · **Date:** 2026-12-27 · **Status:** STAGING (derived report; changes no canonical record)
**Primary Canon:** github.com/AUo959/CanonRec @ 366d9a4 · **Source set:** all 74 records in `canon/L2/entities/characters/`
**Companion files:** GUMAS_L2__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.3__2026-12-27.json · ORION__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.4__2026-12-27.json (L1/L3 and AU)

**Change from v0.2:** Thalen Rynn and Iskar Veyr move from NON_UNION to DUAL. v0.2 applied the Velar Imperium rule to both, but canon calls the Republican Reformists "Union-aligned constitutional reformers" (polity_velar_imperium.json) whose stance is "Union integration" (org_republican_reformists.json). Their faction bindings are unchanged.

**Change from v0.1:** v0.1 listed four records as owner calls. They were not. Each was settled from evidence through the reconciliation workflow (DRIFT_LOG 2026-12-20, Faction-Binding Evidence Reconciliation):

- **Thalen Rynn:** binding corrected galactic_union → velar_imperium (his org, the Velar polity record, Sira Velkonn's record, the Debate at T'karas and the GUMAS runtime reference packet all place him in the Velar reformist camp).
- **Iskar Veyr:** binding corrected galactic_union → velar_imperium (Defense Commander of Daeryth Enclave, a velar_imperium location). Still UNCONFIRMED.
- **Varnak:** binding filled with galactic_union from his own record's source (Union chancellorship race).
- **Calder Vey:** faction left empty on purpose. Canon says "Calder Vey and his sponsors remain unresolved"; the Kharis campaign and simulation resolve it.

## Counts

| Tag | Count | Flagged |
|---|---|---|
| UNION | 46 | No |
| NON_UNION | 17 | Yes |
| AMBIGUOUS | 7 | Yes |
| DUAL | 4 | Yes |
| **Total** | **74** | **28** |

Every tag cites the character record plus the polity, organization or faction file it rests on. 7 tags carry certainty UNSURE: three UNCONFIRMED records (Haden Korr, Iskar Veyr, Vaxtan Rhel) and four characters whose polities canon gives no Union relationship either way.

## Dual-aligned (4)

- **Mek'thor** (AI Vanguard): leads a distinct AI bloc canon calls "Union-aligned and politically embedded" (org_ai_vanguard.json).
- **Prime Construct leader:** sovereign AI polity that canon also lists as "now Union-aligned" (polity_ai_warlord_collective.json).
- **Thalen Rynn:** bound to the Velar Imperium, and voice of its Union-aligned Republican Reformists.
- **Iskar Veyr:** Defense Commander of Daeryth Enclave, the Reformist capital. No record names Veyr a Reformist directly, and the record is UNCONFIRMED, so the tag is UNSURE.

## Ambiguous (7)

- **PMC Syndicate (Eriana Vos, Vailen Rix):** covert contract with Union black ops; faction file says "Mixed".
- **Outer Colonies (Jaxx Tyren, Vaxtan Rhel, Theryn Kael'Vakar):** posture toward the Union "conditional".
- **Zyphari Compact (Qellan Vyss):** "Officially neutral, while manipulating Union politics".
- **Calder Vey:** sponsors unresolved in canon by design.

## Non-Union (17)

Separatist Confederation (Karn Vos, Rhaegon Torr-Kai, Selia Trask) · Velar Imperium (Virex Tal'Varen, Talyx, Sira and Syrr Velkonn, Jasrek Tyr) · AI Warlords (Nemesis Core, WRATH-09, Overseer Theta-9) · Crimson Pact (Malrik Voska) · Shadow Fleet (Eira) · Elari, Vorran, Tharaxian and Kaelar polities (Aelindra Voss-Aurai, Drenn Korvath, Sivaen, Thessa Nai-Oruun).

## Record note

Mek'thor binds `ai_vanguard` while the AI Vanguard org binds `galactic_union`. That matches DUAL and needs no change.

---
Built for consistency, clarity, and care.
