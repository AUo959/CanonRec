---
entity_id: "ORION.STATION.PARENT_INSTITUTION"
entity_type: "institution"
layer: "L1"
name: "Global Cooperative Scientific Initiative"
short_name: "GCSI"
name_status: "recovered"
certainty: "STAGING"
registry_authority: "reference"
recorded_at: "2026-12-24"
record_basis: "The Pilot, 2026-12-24: the station can only have been built by an entire institution, and its details, name included, are to be derived by the simulation and pass canon."
unknown:
  - "individual founders and officers"
  - "headquarters"
  - "exact founding year (the source says late 21st century, and by 2080)"
  - "whether it still uses its founding name"
doc_sources:
  - "ChatGPT export, conversation \"AuroraGitHubBridge_v1\", 2025-06-24 15:08 to 15:46 UTC"
  - "aurora-cloudbank-symbolic PR 1907: config/l1_builder_history.json, simulation/l1_builder_history.py and receipt"
  - "The Pilot, 2026-12-24 (Aurora Project Manager thread)"
  - "aurora-cloudbank-symbolic PR 1906: docs/architecture/ORION_BUILDER_SIMULATION.md"
  - "aurora-cloudbank-symbolic:simulation/receipts/ORION_L1__RECEIPT__BUILDER_INSTITUTION__v1.0__2026-12-24.json"
  - "canon/L1/station/POWERED_WATCH_AND_GROUND_SEGMENT.md, section 2"
---

# The institution behind Orion Station

An Earth-side institution designed, launched and assembled Orion Station, and operates its ground segment. It proposes
and the station disposes. It is not GUMAS (L2), not QGIA (a peer institution), not a supplier and not the Pilot.

## What each statement rests on

| Statement | Basis | Strength |
| --- | --- | --- |
| An institution built the station | The Pilot, 2026-12-24 | Stated |
| It operates the Earth side and does not command the station | Ground Segment doctrine (CANON) | Sourced |
| Several bodies probably sponsored it | Simulation: one sponsor reaches a 90% chance of finishing in one of 12 funding cases | Simulated, on stated assumptions |
| It existed by 2080 | Recovered story, 2025-06-24 | Recovered |
| Its members were the International Symbolic Computation Consortium, the Advanced Recursive Technologies Alliance, the Intergovernmental Research Framework (IRF-29) and the Global Recursive Ethics Board | Same | Recovered |
| It built the station at Earth-Moon L2, with the first platforms in 2081 | Same. Canon rules a Lagrange point without naming which | Recovered |
| The station was activated on 2084-04-12 as a working core, not a finished station | Same, corrected by the build simulation | Recovered, then adjudicated |
| People could first live aboard from 2085 at the earliest, while building went on | Build simulation run from the recovered 2081 start | Simulated |

## Name

The name is recovered, not derived. On 2025-06-24 the Pilot asked for the station's founding story and rejected a first
draft with a "Galactic Union" funder as L2 drift. The Pilot approved an Earth-based multinational origin and told the
drafter to proceed with the story that names the GCSI. ChatGPT wrote the name. The Pilot did not type it.

It is admitted under RULING-DISCOVERY-ADMISSIBILITY. The founding simulation does not produce a name, but this one suits a
body with wider work than one station. Two later chat names, "Galactic Union Research Accord" and "Galactic Union Research
Authority", are set aside as the L2 wording the Pilot rejected.

## Conflict check

- Full text of `canon/` at `715fc0f3`: no record names a parent body, and none uses the GCSI or its members' names.
- **Dates, reconciled:** the fleet records and the technical readout say 2023 to 2025, while building starts in 2081. The Pilot,
  2026-12-24: "think of Orion's station as existing throughout a cross-section of space-time". The records carry the
  reader's year. The v2.6 dossier gives itself both dates, Earth Synclock 2147.312 and 9 November 2025, which are the same
  day 122 years apart to within one day.

## Reading the station's dates

| Kind of date | Rule |
| --- | --- |
| Station events dated from 2023 on in the fleet records, readout and chronicle | Add 122 years for the station's own year |
| Project Reflex (2038) and the building dates (2081 to 2086) | Already in the station's own years |
| Real history mentioned in a record | Unchanged |

The rule is INFERRED_FROM_CANON and rests on one document. No record's date is edited. With it, seven of eight simulated
build teams fit the dated records, and without it none does (aurora-cloudbank-symbolic PR 1909).

## Next step

The owner's commit of this rule closes the date conflict. A second record with both kinds of date would confirm the offset.
