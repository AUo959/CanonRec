---
entity_id: "ORION.STATION.PARENT_INSTITUTION"
entity_type: "institution"
layer: "L1"
name: "Orion Research Consortium"
name_status: "derived"
certainty: "STAGING"
registry_authority: "reference"
recorded_at: "2026-12-24"
record_basis: "The Pilot, 2026-12-24: the station can only have been built by an entire institution, and its details, name included, are to be derived by the simulation and pass canon."
unknown:
  - "member bodies, sponsors and founders"
  - "officers"
  - "headquarters"
  - "founding year"
  - "construction site"
doc_sources:
  - "The Pilot, 2026-12-24 (Aurora Project Manager thread)"
  - "aurora-cloudbank-symbolic PR 1906: docs/architecture/ORION_BUILDER_SIMULATION.md"
  - "aurora-cloudbank-symbolic:simulation/receipts/ORION_L1__RECEIPT__BUILDER_INSTITUTION__v1.0__2026-12-24.json"
  - "aurora-cloudbank-symbolic:simulation/receipts/ORION_L1__RECEIPT__BUILDER_NAME_SCREEN__v1.0__2026-12-24.json"
  - "aurora-cloudbank-symbolic:simulation/fleet/ (ORS-01 to ORS-05, ORP-2 designations)"
  - "canon/L1/station/POWERED_WATCH_AND_GROUND_SEGMENT.md, section 2"
---

# Orion Research Consortium: the institution behind Orion Station

An Earth-side institution designed, launched and assembled Orion Station, and operates its ground segment. It proposes
and the station disposes. It is not GUMAS (L2), not QGIA (a peer institution), not a supplier and not the Pilot.

## What each statement rests on

| Statement | Basis | Strength |
| --- | --- | --- |
| An institution built the station | The Pilot, 2026-12-24 | Stated |
| It operates the Earth side and does not command the station | Ground Segment doctrine (CANON) | Sourced |
| Its name opens with "Orion Research" | All six vessel designations checked open with it, as in "Orion Research Fleet" | INFERRED_FROM_CANON |
| Several bodies sponsored it | Simulation: one sponsor reaches a 90% chance of finishing in one of 12 funding cases | Simulated, on stated assumptions |
| It is called a Consortium | The only word of 20 judged that fits the records and also means pooled sponsors | Simulated; weakest step |
| "Fleet Command" is the command of the Orion Research Fleet | The Constancy record calls that ship the Fleet Command vessel | INFERRED_FROM_CANON |
| People lived aboard while the station was being built | Dated Archimedes missions tested against build orders | Simulated |

## Conflict check

- NameService: no collision and no warning against 245 reserved names.
- Full text of `canon/` at `715fc0f3`: the name does not appear, and no record names a different parent body.
- "Orion Research Institute" and "Orion Research Organization" also pass. A source using either would replace this name.

## Next step

Promotion from STAGING to CANON is the owner's commit gate. Nothing else is outstanding for the name.
