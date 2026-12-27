# ORION roster reconciliation (draft)

**Version:** 0.4 · **Date:** 2026-12-27 · **Status:** STAGING (derived report; changes no canonical record)
**Primary Canon:** github.com/AUo959/CanonRec @ 26592e7 (plus canon/L1/station/RELAY_AGENTS.md, added with this version)
**Compared:** Drive sheet "ORION Character Bio Profiles for L1, L2, and L3" (10 rows, sources dated 2026-02-07) · Drive doc "Aurora and GUMAS - Complete Reconstruction" (2026-04)
**Companion file:** ORION__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.4__2026-12-27.json

**Change from v0.3:** four L1 people admitted with the Human Resources record (ORION.ENTITY.0056 to 0059). Nothing else was compared again.

**Change from v0.2:** open L1 references (Fleet Command, the Lacewing liaison counterpart) are routed to Aurora's L1 retrieval under RULING-ACE-SCOPE-L1, not listed as owner questions.

**Change from v0.1:** v0.1 wrongly listed the relay agents' layer as unsettled. It is settled: relay agents live at L1 (canon/AURORA.md; CloudBank LAYER_BOUNDARY_REFERENCE v1.1.0, 2026-07-16; reconfirmed by the Pilot 2026-12-20). They are now tagged L1, and HALO is classed as the L1 continuity system-entity, not a relay agent.

Differences are listed, not resolved. Where CanonRec disagrees with itself, that is listed too.

## 1. Per-character mismatches (sheet rows)

| # | Entity | Sheet | CanonRec | Reconstruction doc | Verdict |
|---|---|---|---|---|---|
| 1 | Alex Thorne (0001) | L1 · Station Commander · Command & Ethics | Same (CANON_PROMOTE) | Station Commander | Match. Sheet bio's "Author of the Thermax Doctrine" comes from profiles v0.2 (reference), not his record. |
| 2 | Amira Sato (0003) | L1 · Chief Ethics Officer · Command & Ethics | Same; staff registry v2.4.1 says "Chief Ethics & Compliance Officer" (legacy alias, superseded) and rank Lieutenant | Not named | Match on role. |
| 3 | **AU (0048)** | **L1/L0 · Station Intelligence Core · Integrated Systems** | **Layer ALL · Simulation Director** (canon/AURORA.md, CANON, 2026-12-11); station core is AU's L1 seat only | L1 operating intelligence; "not a character" | **Mismatch: layer and role.** Sheet row predates the Dec 11 record. Registry v1.0's L2 row is superseded. |
| 4 | **Maya Shepard (0008)** | L1 · **XO / FleetOps Commander** · Command & Ethics | Role **Executive Officer (XO)**; FleetOps Commander listed as a legacy alias "superseded by ledger"; rank Lt. Commander | "**Commander** Maya Shepard, Second-in-command" | **Mismatch: role title** (sheet keeps the legacy half); **rank** differs in the doc. Staff registry v2.4.1 still lists her as both Deputy Commander and FleetOps Commander. |
| 5 | Varya Lin (0040) | L1 · Chief Science Officer · Science & Simulation Oversight | Same | Not named | Match. Her own record's Constellation Addenda says "Command & Ethics division" (internal tension). "PhD in systems science" is from profiles v0.2, not her record. RULING-VARYA-LIN-NO-FOUNDING-HISTORY holds; sheet does not conflict. |
| 6 | Elira Noor (0012) | L1 · Lead Reflexivity Specialist · Command & Ethics | Role "Lead Reflexivity Specialist **(AI Ethics Architect)**" | Not named | Minor: sheet drops the parenthetical. |
| 7 | **ARCHY (0042)** | **L2** · Architectural Coordination Relay · Architecture | **L1** relay agent (canon/L1/station/RELAY_AGENTS.md; AURORA.md). Registry v1.0's L2 row is superseded | "**archival reflection** node" | **Mismatch: the sheet's L2 is wrong.** Role conflict in the doc. "Architecture" division has no canon field. |
| 8 | **STARLING_AU (0047)** | **L2** · Continuity & Reflection Dispatcher · Documentation | **L1** relay agent (RELAY_AGENTS.md) | "dispatch processing" | **Mismatch: the sheet's L2 is wrong.** Role compatible. "Documentation" division has no canon field. |
| 9 | Axiomera (0049) | L3 · Ethics Arbitration Framework · Governance / Ethics | L3, same role | THREADCORE glyph agent; "not a character" | Match. Division has no canon field. |
| 10 | Velatrix (0054) | L3 · Anti-Obfuscation Framework · Governance / Transparency | L3, same role | THREADCORE glyph agent | Match. Division has no canon field. |

**Sheet-wide:** the "Ethics Protocol Status (Inferred)" column (all "Compliant") has no CanonRec field behind it. The sheet has no alignment column.

## 2. Missing from the sheet

**L1 crew (41 of 46 CanonRec records):**
- Amina Velin (Symbolic Systems Research Lead)
- Mira Chen (Cadet / Trainee (Operations Track))
- Carmen Rivas (Simulation Binding Specialist)
- Raj Patel (Chief Engineer (Systems/DevOps))
- Chief Thomson (Commanding Officer, Repair Tender Beta (Mobile Maintenance Tender))
- Dante Kyros (UX Architect)
- Elena Sorensen (Cognitive Ethicist (Narrative Ethics))
- Elena Vasquez (Flight Controller)
- Emily Roberts (LLM-Simulation Bridge Developer)
- Haneul Park (Immersive Experience Theorist)
- Lt. Hassan (Commanding Officer, Logistics Alpha (Cargo Transport))
- Helena Vu (Cultural & HR Director)
- Ira Menon (Compiler Engineer)
- Jessica Martinez (Backend Architect)
- Jiro Tanaka (Chief Engineering Officer)
- Julian Markov (Chief Security Officer)
- Juno Suresh (Symbolic Systems Artist)
- Kai Drev (Interface Ecologist)
- Keira Halden (Lead Visual Concept Designer)
- Kieran Zhao (Computational Optimization Lead)
- Leena Porter (Bridge Operations Officer)
- Marcus Chen (Performance Optimization Engineer)
- Maren Koss (Cognitive Drift Mapper)
- Lt. Nakamura (Commanding Officer, Guardian Sentinel (Security Corvette))
- Naomi Vell (Narrative Framework Engineer)
- Olivia Nguyen (QA & Continuity Auditor)
- Rei Vatra (Atmospheric Painter & Color Theorist)
- Ren Feldman (Chief Medical Officer)
- Ren Okada (Systems Portability Specialist)
- Ren Takahashi (Psycho-Acoustic Systems Engineer, ORS-05 *Lacewing* (Sensor & Human-Factors Acoustics))
- Ryan Patel (Systems Integration Engineer)
- Samantha Gray (Senior Pilot, ORS-05 *Lacewing* (Training / Cultural Liaison Flight))
- Samantha Lee (Logging & Observability Engineer)
- Tariq El-Sayegh (Speculative Systems Theorist (Stress Testing))
- Tobias Qin (Code/Narrative Systems Engineer)
- Vincent Kale (Layer Isolation Theorist)
- Amelia Rivers (AI Systems Specialist)
- Tomas Erien (Organizational Architect)
- Marla Osei (Onboarding & Cultural Immersion Specialist)
- Lior Venn (Interpersonal Systems Mediator)
- Elian Marr (Enforcement Systems Archivist)
**System entities with CanonRec registry IDs (8):** HALO (0043), LIORA (0044), OPPY (0045), RIVERTHREAD_808 (0046), Caelion (0050), Glyphon (0051), Harmion (0052), Sentari (0053).

**Named in the doc but with no CanonRec entity ID:** Featherwatcher, ZIPWIZ, PATCHWEAVER, CONSTELLATION_CORE (mentioned in canon files, never registered).

## 3. Doc vs canon (not character-specific)

- Siting: doc says "an orbital station around Earth"; canon owner ruling (2026-06-13) places Orion at a Lagrange point (STATION_PURPOSE_DEFINITION.md).
- AU: doc frames AU as L1-centered; canon (2026-12-11) frames AU as Simulation Director across all layers.
- Doc lists only Thorne, Shepard and AU as primary staff.

## 4. Alignment tagging: how it was done

The Galactic Union is an L2 polity. Every ORION roster entry sits at L1 or L3, or spans layers, so none is Union or non-Union in the faction sense. Each entry gets `union_alignment` with one of: EXTERNAL_OBSERVER, DUAL, AMBIGUOUS (UNION and NON_UNION are defined for later L2 use).

| Group | Tag | Flagged | Basis | Certainty |
|---|---|---|---|---|
| 46 L1 crew | EXTERNAL_OBSERVER | No | Record layer L1 + STATION_PURPOSE_DEFINITION.md | CITED_LAYER (layer cited, allegiance inferred) |
| AU | DUAL (by layer) | Yes | canon/AURORA.md layer table | CITED |
| 5 relay agents + HALO | EXTERNAL_OBSERVER | No | canon/L1/station/RELAY_AGENTS.md (L1) + AURORA.md | CITED |
| 6 THREADCORE frameworks | EXTERNAL_OBSERVER | No | Registry v1.0 L3 + AURORA.md | CITED |

D&D-style alignments found in 16 crew records' Constellation Addenda are carried as `moral_alignment_reference` (reference/staging), separate from the Union tag.

**Unresolved L1 references (routed to Aurora's L1 retrieval, RULING-ACE-SCOPE-L1):** "Fleet Command" (Thorne's reports_to; named in the staff registry, crew manifest and CloudBank hierarchy.yaml, never defined as an entity) and the *Lacewing* liaison counterpart (Gray, Takahashi).

---
Built for consistency, clarity, and care.
