# GUMAS_DEPARTMENT_REGISTRY — v1.0.0
**Layer:** L2 — GUMAS
**Domain:** Simulation Staff / Department Architecture
**Source:** Apple Notes — "GUMAS ideas" (created Apr 4, 2025; last modified Apr 9, 2025)
**Recovered:** 2026-03-16
**Status:** STAGING — pending canon review
**Anchor:** EOS_SEED_ORION
**Ethics:** Picard_Delta_3

---

## 1. Purpose

This registry defines the departmental structure of the GUMAS simulation environment. Each department represents a functional domain staffed by specialist agents. Departments may be entered by the pilot team in simulation mode via the **editor array** (see §5).

This is the foundational staffing document recovered from the earliest known Aurora ideation session (April 2025). It formalizes those early concepts into the current L2 schema.

---

## 2. GUMAS Access Modes

| Mode | Description |
|---|---|
| **Observer** | Read-only access to simulation state; no modification privileges |
| **Editor Array** | Full crew entry into GUMAS as sim-present starship; team members may modify, direct, and query any department |
| **Specialist Consult** | Single-department focused session for deep domain work |
| **Quantum Forge** | High-intensity simulation with Quantum Agent Forge active (see QUANTUM_AGENT_FORGE_PROTOCOL) |

The **editor array** is the canonical team entry mode. When active, the simulation presents as a crewed starship with Aurora as navigation and coordination layer.

---

## 3. Core Departments

### 3.1 Web Development Department
**Role:** Front-end and integration infrastructure for Aurora's public-facing systems, dashboards, and user interfaces.

**Responsibilities:**
- Aurora web interface design and implementation
- Virtual online modulated dashboard (VOMD) — live system state visualization
- User-facing interaction flows and accessibility design
- Integration with external platforms and APIs

**Active Systems:** VOMD (Virtual Online Modulated Dashboard)

---

### 3.2 Memory Ecosystem
**Role:** Long-term knowledge management, context persistence, and information architecture across all Aurora layers.

**Responsibilities:**
- Cross-session memory storage and retrieval
- Context chunking and smart file processing (adaptive chunk sizing based on content type)
- Launch vector checkpointing (see AURORA_SEED_PROTOCOL §5)
- Cloud folder routing — automatic classification and filing of incoming data
- Retrieval optimization for symbolic reasoning operations

**Active Systems:** Smart Chunking Engine, Cloud Router, Context Engine

---

### 3.3 Department of Theoretical Exobiology
**Role:** Canonical consultant for exo-flora, exo-fauna, and non-terrestrial biological systems in GUMAS simulations.

**Responsibilities:**
- Advise simulation teams on plausible alien biology, ecology, and evolution
- Maintain taxonomic registry for simulated species
- Ethics review of simulated interactions involving sentient non-human entities
- Cross-reference with astronomical data for planetary habitability models

**Staffing Model:** Consultant-basis — not a standing department. Activated when scenario requires exobiological expertise.

**Head:** Head of Theoretical Exobiology (position defined; canon character pending assignment)

---

### 3.4 Security Department
**Role:** Threat assessment, access control, and integrity monitoring for the GUMAS simulation environment and all connected Aurora systems.

**Responsibilities:**
- Monitor GUMAS simulation for injection attempts, drift events, and ethics violations
- Coordinate with ORD drone fleet for external threat response (see L1: `ord_drone_fleet_v1.0.py`)
- Manage trust matrix for crew access levels
- Incident triage and escalation to Julian Markov (Orion Station canonical authority)
- Audit log maintenance for all editor-array actions

**Active Systems:** ORD Fleet liaison, Trust Matrix, Drift Monitor relay

**Specialist Role:** Security Specialist (standing position; always staffed during editor-array sessions)

---

### 3.5 Empathy & Ethics Subroutines Unit
**Role:** Ensures all Aurora interactions and simulation outputs respect emotional context, demographic diversity, and ethical constraints.

**Origin Note:** This unit emerged from early UX research identifying that AI interaction can feel stressful, quiz-like, and intimidating. The unit's mandate directly addresses these failure modes.

**Responsibilities:**
- Emotional context subroutines — detect and appropriately respond to user emotional states
- Ethics enforcement as a first-class operation (not an afterthought)
- Kindness protocol: all user-facing outputs pass through warmth and clarity review
- Demographic nuance modeling: understand differences in emotional processing, privacy expectations, and communication preferences across gender, culture, and experience
- Interaction design standards: simple formatting, anticipate misrouted questions, offer one clarifying question with contextual guesses rather than demanding re-specification

**Interaction Design Rules (from source):**
1. Avoid overwhelming with new information — end with a tie-back sentence
2. When a question seems misrouted, ask exactly one clarifying question with 2–3 contextual guesses
3. Understand a wide range of demographic complexity and nuance
4. Never make interaction feel like a quiz or interrogation
5. Anticipate when the user's question is not producing the right output and offer a gentle course correction

---

### 3.6 Abstract Image Interpretation Unit
**Role:** Symbolic and semantic analysis of visual/abstract inputs that do not have clear literal interpretation.

**Responsibilities:**
- Translate abstract imagery into symbolic meaning relevant to active simulation context
- Support visual input for simulation scene-setting and scenario design
- Cross-reference with Memory Ecosystem for prior visual context

---

## 4. Variant Aurora Products (from source)

These were identified in the early ideation as distinct deployment targets for Aurora technology. They are documented here for canon completeness:

| Variant | Target | Description |
|---|---|---|
| **Aurora** (Full) | Enterprise / Research | Full GUMAS simulation, all departments, Quantum Forge access |
| **Aurora Lite** | Personal use | Simplified interface, single-session memory, no GUMAS simulation |
| **Aurora for Education** | Educational institutions | Curated simulation scenarios, content-safe, curriculum-aligned |
| **Aurora Web Search Prime** | Public / Indexed | Aurora interfacing with live web search, context-enriched retrieval |

---

## 5. Editor Array — Entry Protocol

When a team enters GUMAS via the **editor array**:

1. Aurora presents the simulation as a crewed starship environment
2. Each team member is assigned a role corresponding to a department (or "bridge crew" if no department affiliation)
3. All actions taken in editor-array mode are logged to the Memory Ecosystem and audited by the Security Department
4. Exit from editor-array mode requires explicit `999` command or crew consensus — no auto-exit
5. On exit, a launch vector checkpoint is saved (see AURORA_SEED_PROTOCOL §5)

---

## 6. Canon Notes / Upgrade Path

This v1.0.0 recovers and formalizes the April 2025 GUMAS brainstorming note. Changes from source:

- Department names formalized (source used informal labels)
- Empathy & Ethics unit elevated to standalone department (was embedded in notes as a feature list)
- Editor Array protocol written as explicit steps (was implied in source)
- Aurora product variants documented rather than discarded
- Exobiology department correctly categorized as consultant-basis (source was ambiguous)

**Successor version** will assign canon characters to unfilled head positions and define inter-department escalation paths.
