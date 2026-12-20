# GUMAS L2 character alignment (draft)

**Version:** 0.1 · **Date:** 2026-12-20 · **Status:** STAGING (derived report; changes no canonical record)
**Primary Canon:** github.com/AUo959/CanonRec @ b7c190f · **Source set:** all 74 records in `canon/L2/entities/characters/`
**Companion files:** GUMAS_L2__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.1__2026-12-20.json · ORION__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.1__2026-12-19.json (L1/L3 and AU)

## Counts

| Tag | Count | Flagged |
|---|---|---|
| UNION | 46 | No |
| NON_UNION | 17 | Yes |
| AMBIGUOUS | 9 | Yes |
| DUAL | 2 | Yes |
| **Total** | **74** | **28** |

Every tag cites the character record plus the polity, organization or faction file it rests on. 9 tags are marked UNSURE (canon is silent, unconfirmed, or disagrees with itself).

## Dual-aligned (2)

- **Mek'thor** (AI Vanguard): leads a distinct AI bloc that canon calls "Union-aligned and politically embedded" (org_ai_vanguard.json).
- **Prime Construct leader:** a sovereign AI polity that canon also lists as "now Union-aligned" (polity_ai_warlord_collective.json). Canon flags its own tension here: AI can't hold Union political power vs the Construct has its own political rights.

## Ambiguous (9)

- **PMC Syndicate (Eriana Vos, Vailen Rix):** covert contract with Union black ops; faction file says "Mixed".
- **Outer Colonies (Jaxx Tyren, Vaxtan Rhel, Theryn Kael'Vakar):** posture toward the Union "conditional". Vaxtan Rhel is UNCONFIRMED.
- **Zyphari Compact (Qellan Vyss):** "Officially neutral, while manipulating Union politics"; formal Union standing unsettled.
- **Thalen Rynn:** canon conflict. Record binds `galactic_union`; his org (Republican Reformists) binds `velar_imperium`. UNSURE.
- **Iskar Veyr:** record binds `galactic_union`, but he defends Daeryth Enclave, the Velar Republican Movement's capital. Record is UNCONFIRMED. UNSURE.
- **Calder Vey:** no faction in canon; at-large suspect in the Kallis Foundry reactivation. UNSURE.

## Non-Union (17)

Separatist Confederation (Karn Vos, Rhaegon Torr-Kai, Selia Trask, a former Union senator) · Velar Imperium (Virex Tal'Varen, Talyx, Sira and Syrr Velkonn, Jasrek Tyr) · AI Warlords (Nemesis Core, WRATH-09, Overseer Theta-9, a moderate splinter seeking talks) · Crimson Pact (Malrik Voska; stance toward the Union "Unknown") · Shadow Fleet (Eira) · Elari, Vorran, Tharaxian and Kaelar polities (Aelindra Voss-Aurai, Drenn Korvath, Sivaen, Thessa Nai-Oruun). The last four are marked UNSURE: canon records no Union relationship for those polities either way.

## Canon gaps found along the way

1. **Thalen Rynn:** character faction vs organization faction disagree (above).
2. **Mek'thor:** binds `ai_vanguard`, while the AI Vanguard org binds `galactic_union`. Consistent with DUAL, but the two records use different keys.
3. **Varnak:** `faction_bindings` is empty, though his description puts him in the Union chancellorship race. Tagged UNION from the description.
4. **Calder Vey:** `faction_bindings` is empty.
5. **Haden Korr, Iskar Veyr and Vaxtan Rhel:** still UNCONFIRMED.

## Not done

Added to CanonRec on the Pilot's instruction (2026-12-19) as a STAGING report. No canonical record was changed and the Drive sheet was not edited.

---
Built for consistency, clarity, and care.
