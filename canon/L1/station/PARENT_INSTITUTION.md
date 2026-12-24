---
entity_id: "ORION.STATION.PARENT_INSTITUTION"
entity_type: "institution"
layer: "L1"
name: "UNKNOWN"
name_status: "unresolved"
certainty: "STAGING"
registry_authority: "reference"
recorded_at: "2026-12-24"
record_basis: "The Pilot, 2026-12-24: the station can only have been built by an entire institution, and its details, name included, are to be derived by the simulation and pass canon."
unknown:
  - "name, and whether it contains \"Orion\""
  - "member bodies, sponsors and founders"
  - "officers"
  - "headquarters"
  - "founding year"
  - "construction site"
doc_sources:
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
| People lived aboard while the station was being built | Dated Archimedes missions tested against build orders | Simulated |

## Name

No name is recorded. The simulation founds the institution 15,000 times, with delegates who name it the way 21 real
bodies were named, and no single name comes out in more than a third of the foundings of any case. "Orion Research
Fleet" does not settle it, because that label can be read as the research fleet of Orion Station.

## Conflict check

Full text of `canon/` at `715fc0f3`: no record names a parent body.

## Next step

A source that names the institution closes this. A source for whether it was founded for Orion alone, or for wider work
that came to include Orion, narrows it, and the simulation is then run again with that fact.
