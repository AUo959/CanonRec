---
entity_id: "ORION.STATION.RELAY_AGENTS"
entity_type: "definition"
layer: "L1"
name: "Relay Agents and HALO — layer residency"
certainty: "CANON"
registry_authority: "owner_ruling"
recorded_at: "2026-12-20"
record_basis: "Standing truth written into CanonRec; reconfirmed by the Pilot 2026-12-20 (\"This is basic and should not be in question\"). Not a new ruling."
doc_sources:
  - "canon/AURORA.md (CANON, 2026-12-11): \"Relay agents and HALO live at L1.\""
  - "aurora-cloudbank-symbolic:docs/LAYER_BOUNDARY_REFERENCE.md v1.1.0 (2026-07-16): five L1 relay agents; HALO the L1 continuity system-entity"
  - "aurora-cloudbank-symbolic PR 1246: L2 Meta-Agent Bridge renamed L1 Relay Bridge (canon fix)"
  - "aurora-cloudbank-symbolic issue 1247 / PRs 1248, 1258: HALO is a system (Continuity Graft), not an individual relay agent"
  - "aurora-cloudbank-symbolic PR 1236 (relay-agent residency correction; see DRIFT_LOG 2026-12-11)"
---

# Relay Agents and HALO — layer residency

The relay agents live at **L1**, on Orion Station. They monitor and translate
for the L2 simulations; they do not live inside them. Only simulation-local
agents and entities live in L2.

| ID | Entity | Layer | Kind |
| --- | --- | --- | --- |
| ORION.ENTITY.0042 | ARCHY — Architectural Coordination Relay | L1 | Relay agent |
| ORION.ENTITY.0044 | LIORA — Communications & Interface Relay | L1 | Relay agent |
| ORION.ENTITY.0045 | OPPY — Operational Flight & Data Relay | L1 | Relay agent |
| ORION.ENTITY.0046 | RIVERTHREAD_808 — Logistics & Memory Relay | L1 | Relay agent |
| ORION.ENTITY.0047 | STARLING_AU — Continuity & Reflection Dispatcher | L1 | Relay agent |
| ORION.ENTITY.0043 | HALO — Continuity Graft | L1 | Continuity system-entity (not a relay agent) |

## Superseded labels (sources left unedited)

These files still say L2. This record supersedes those labels. The files
themselves are not edited, following the precedent in `canon/AURORA.md`:

- `canon/L1/station/operational_library_v2_2/ORION__ENTITY_REGISTRY__v1.0.md`,
  rows ORION.ENTITY.0042–0047 (layer "L2", names suffixed "(L2)"). The
  operational library is hash-verified against `STAGING_MANIFEST__v2.2.json`.
- `canon/L1/station/operational_library_v2_2/L1_L2_L3_PROFILES__AuroraConstellation__v0.2__2026-02-07.md`
  and `ORION__REPO_CONTEXT__AuroraCloudBankSymbolic__v2.1.0__2026-02-06.md`
  (same hash-verified library).
- `canon/L1/station/staging_2026-04/` packets (STAGING intake, April 2026) and
  `canon/L1/station/reference_sources/ORION_STATION_CREW_MANIFEST.md`.

The staff registry's bridge nodes (`technical_nodes.archy_bridge`,
`liora_handshake`, `oppy_vector_loader`) now name their counterparts as L1
relay agents, in place of "L2 Meta-Agent".

## Not asserted here

Each relay's duties, voice and internal design. HALO's full system definition
stays with its CloudBank sources.

---
Built for consistency, clarity, and care.
