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
- **Dates:** the fleet records and the technical readout say 2023 to 2025, while building starts in 2081. The Pilot,
  2026-12-24: "think of Orion's station as existing throughout a cross-section of space-time". Both sets can be true, as
  set out below. No date is changed.

## How both sets of dates can be true

The best-supported reading is that the station runs now, on today's calendar, as the subject of the L1 simulation, and is
built from 2081. The 2020s dates and the 2081 to 2147 dates are then each literal, and neither is converted.

| Reading | Result |
| --- | --- |
| Runs now as a simulation, built later | Fits the build and the crew records, with sources |
| Add 122 years to the 2020s dates | Fits the build. Fails one crew career (reference tier): she would join at 151 |
| An earlier station before the 2081 one | Possible only if work began by 2014 at the latest. No record mentions one |
| Time dilation | Canon only as an L2 research frontier, and it cannot carry a 2081 station back to 2023 |

The reading is INFERRED_FROM_CANON. Its sources are an archived architecture draft, the proposed-canon Pilot boundary
addendum, the continuity module's wall-clock rule and a session export that gives station time and real time together.
Against it, the layer architecture document calls L1 physical reality. Evidence: aurora-cloudbank-symbolic PR 1909.

## Next step

Settle whether L1 is a running model of the station or its physical reality. That decides this reading and keeps the record
at STAGING until then.
