---
entity_id: "ORION.STATION.HUMAN_RESOURCES"
entity_type: "department"
layer: "L1"
name: "Human Resources — Orion Station"
short_name: "HR"
director: "ORION.ENTITY.0016"
division: "Command & Ethics"
certainty: "CANON_PROMOTE"
registry_authority: "primary"
recorded_at: "2026-12-27"
record_basis: "The Pilot, 2026-12-27: recover, develop and implement the HR department on Orion Station; it must be reconciled and added to canon."
unknown:
  - "deck and compartment"
  - "station clearance of the director and staff"
  - "authorized headcount beyond the four posts"
  - "whether the Station Administration team in the crew manifest belongs to HR"
doc_sources:
  - "ORIONCORE:archives/recovered_records/hr_staff_registry/HR_Department_Home_Node.json (2025-04-02)"
  - "ORIONCORE:archives/recovered_records/hr_staff_registry/HR_Team_Modular_Profiles.json (2025-04-02)"
  - "ORIONCORE:archives/recovered_records/hr_staff_registry/GUMAS_Team_Culture_Charter.html (2025-04)"
  - "ChatGPT export, conversations 67e4e318 (X0327), 67efe53b, 67f4ae25, 67f74ad9, 68647687, 687c1639 and 697ec712"
  - "aurora-cloudbank-symbolic:modules/hr/aurora_hr_module_advanced_v3.py (HR module v3 \"Helios\", 2025-11)"
  - "canon/L1/characters/ORION.ENTITY.0016__helena-vu.md"
---

# Human Resources

HR works out whom Orion needs, brings them aboard, and keeps the crew able to work together. The Pilot asked for it on
2025-04-01, and it was staffed the same day.

## Mission (as recorded)

> To cultivate a psychologically safe, structurally resilient, and ethically grounded simulation environment through
> proactive onboarding, interpersonal systems design, and culture maintenance.

"Simulation environment" is the department's own wording. Orion exists to run simulations
(`STATION_PURPOSE_DEFINITION.md`), so it reads as the station and its work. It does not place HR in L2.

## People

| Post | Holder | Record | Leads on |
| --- | --- | --- | --- |
| Director | Helena Vu | ORION.ENTITY.0016 | Staff forecasting, hiring, culture; answers to Alex Thorne |
| Organizational Architect | Tomas Erien | ORION.ENTITY.0056 | How teams are structured and linked |
| Onboarding & Cultural Immersion Specialist | Marla Osei | ORION.ENTITY.0057 | Bringing new crew aboard; the Culture Charter |
| Interpersonal Systems Mediator | Lior Venn | ORION.ENTITY.0058 | Conflict between people, and between crew and AI systems |

Erien, Osei and Venn report to Vu. Lt. Commander Elian Marr (ORION.ENTITY.0059) is the latest hire on record and works outside
HR.

## What HR does

| Function | Lead | Source |
| --- | --- | --- |
| Track workload and forecast when the station needs people or new departments | Vu, with Aurora | The Pilot, X0327 `bcef87e2…`: "you'll work with HR to figure out when we need new staff or departments in the future"; `3a698c72…` |
| Run a live strategy session with the Pilot about whom to hire and which departments to grow, ending in a Role-Need Matrix | Vu and Thorne | The Pilot, 67f74ad9 `6c1338ab…` (2025-04-10); the matrix is from `1159c5ca…` (2025-05-05) |
| Recruit, or reassign people already aboard | Vu | The Pilot, 687c1639 `32cbbc3d…` (2025-07-20): "Ask HR to make new hires or to reassign crew/staff/agents as necessary" |
| Map the organization | Erien | HR Team Modular Profiles |
| Onboard new crew: pre-arrival, orientation, integration, autonomy, mastery | Osei | HR Team Modular Profiles; HR module v3 |
| Mediate conflict | Venn | HR Team Modular Profiles |
| Look after crew welfare and culture, with Medical | Vu | ORION.ENTITY.0016; ORION.ENTITY.0032 |

The strategy session and its matrix were asked for in 2025 and never delivered. They are the core of the implementation in
aurora-cloudbank-symbolic.

## Authority and limits

- **HR recommends and Thorne decides.** The Pilot gave Thorne clearance to finalize the first HR hires, and Thorne is the
  department's superior on every source.
- **Station command, security and ethics outrank HR.** Nothing gives HR authority over orders, access or safety decisions.
- **HR does not invent people.** An unfilled post is a vacancy. A person enters canon only through a sourced record.
- **Crew welfare is reported as patterns, never as a score on a person,** unless that person agreed to it. This is
  INFERRED_FROM_CANON: Vu's record stresses transparency and ethics in HR policy, and the tiered-consent design in
  aurora-cloudbank-symbolic (`modules/hr/consent`) already works this way.
- **What has not been measured is reported as unmeasured.**

## Culture Charter

Values: approachability, respectful hierarchy, collaboration over competition, transparency, synergy. Anyone may message
anyone, including the Pilot. Feedback is a gift. Quiet, asynchronous work is respected. Titles are functional, not barriers.
Its opening line is the Pilot's: "Let us strive to be like water — adaptable, resilient, and always in motion."

## Place on the station

HR is on Orion but not on the command bridge. The Pilot, 68647687 `4ff3126c…` (2025-07-13): "the staff inhabits and works in the
entire station (like the habitat ring) R and D and Human Resources aren't on the command bridge for example". The staged
environment packet gives habitation and culture to Deck D, which makes it a candidate and no more.

HR's address is `aurora.hr.query`. Alex Thorne is the fallback contact.

## Reconciliation

| Point | Finding |
| --- | --- |
| Station crew or development team? | Station crew. Vu is L1 canon, and the Pilot's 2025-07-13 statement places HR on the station. |
| "GUMAS Executive Council" as parent | Not adopted. No canon record defines it, and GUMAS is L2. The line of authority that every source shares is HR to Thorne. |
| Is the post of Chief HR Officer vacant? | No. A CloudBank note of 2025-11-11 said so and drafted five candidates. Vu has held the post since 2025-04-01. The five were never hired and are not crew. |
| HR-Prime, HR-Core, HR-Onboard, HR-Mediator | Labels inside HR. They are not station clearances. |
| Daya Miro, Julien Avers, Safa Ilian | Names in a sample scenario that the Pilot turned down on 2025-04-10. Not crew. |
| Station Administration (crew manifest, 6 to 8 people, "personnel management") | A separate team on record. Its relation to HR is UNKNOWN, and its headcount is not HR's. |
| Scores in HR module v3 (safety, collaboration, alignment) | Defaults written into the code, not readings of the crew. Not admitted. |
