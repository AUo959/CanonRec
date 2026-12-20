# Canon Reconciliation Report — Dark Star observation replay

**Date:** 2026-12-19
**Input:** `Dark-Star-observation-replay.zip` (v1.0, built 2026-12-02; owner's Drive). An observation-replay evaluation bundle: 26 authored stages, 4 L1 copies, 52 prompt/key pairs, CloudBank Narrative River outputs for five observers.
**Target baseline:** CanonRec `main` at `5aefbe8`
**Layer:** L2, with an L1 debrief bridge
**Outcome:** No factual conflict with committed canon. The bundle adds **no new L2 canon** and declares itself promotion-ineligible, so nothing from it is promoted. Six wording drifts and one L1 role drift were corrected in the bundle (v1.1, outside this repo). The L1 debrief the bundle invents was staged at STAGING on 2026-12-19 and promoted to **CANON** on the owner's decision of 2026-12-20, as [`canon/L1/station/events/ORION__L1_EVENT__DARK_STAR_DEBRIEF_REVIEW__v1.0__2026-12-20.md`](../canon/L1/station/events/ORION__L1_EVENT__DARK_STAR_DEBRIEF_REVIEW__v1.0__2026-12-20.md) (§8). No L2 record changes.

---

## 1. Provenance

The bundle pins 8 CanonRec files at commit `821b88ac`. Each SHA-256 was recomputed from `git show <ref>:<path>` at that commit and at `5aefbe8`.

| Key | Path | `821b88ac` | `5aefbe8` |
|---|---|---|---|
| aar | `canon/L2/reports/GUMAS_L2__AAR__DARK_STAR_INCIDENT_TO_CHANCELLOR__v1.0__2026-07-22.md` | match | match |
| event | `canon/L2/events/event_dark_star_incident_4718_224.json` | match | match |
| manuscript | `canon/L2/narratives/GUMAS_L2__NARRATIVE__DARK_STAR_ARC_UNIFIED__v1.1__2026-07-22.md` | match | match |
| ark | `canon/L2/entities/characters/char_selene_ark.json` | match | match |
| eira | `canon/L2/entities/characters/char_eira_valkyrie.json` | match | match |
| foundry | `canon/L2/entities/places/place_kallis_foundry.json` | match | match |
| artifact | `canon/L2/entities/equipment/artifact_third_silence.json` | match | match |
| calder | `canon/L2/entities/characters/char_calder_vey.json` | match | match |

## 2. Consistent with canon

20 of 26 authored stages match their cited source without change: Kallis Foundry (9 years, at least 3 floors, restricted reactor material); Lethan contact and the *Carpathia* shell (AAR §2); the Calder Vey transponder and Mote frame (manuscript L228–232, L342–347); the boarding alignment (AAR §4); the translation revision to "restore the partition" (L1272–1274, matching the event record's CANON translation policy); the Crown Dark tally (48/48 Sentinels; 24 operators, 21 surviving stabilization; Eira separate, which agrees with `recovered_persons`); the partial activation, flare and 17 vectors; Selene Ark's identity, surgery and the Durn lead; and the quarantine and custody limits (AAR §13). Testimony from Ark and Eira stays attributed, matching each record's `epistemic_boundary`.

## 3. Drift found and corrected in the bundle (v1.1)

| Stage | v1.0 | Canon | Correction |
|---|---|---|---|
| `missing_records` | omits intelligence attachments | AAR L298; event `canon_observations` | restored |
| `crown-dark-designation` | "Union Intelligence assigns the name" | manuscript L1407: "Intelligence had designated it" | agency attribution removed |
| `captive-alive` | "a divided circle and three points" | L922 diagonal (Ark); L998 horizontal (artifact); L2804; `symbol_boundary` | diagonal stated |
| `fourth_face` | omits insignia | L3834: "The insignia belonged to no current service." | added |
| `withdrawal_dispute` | "only chance to contain the failure" | AAR L149: "best opportunity to affect the outcome" | source wording |
| `withdrawal` | locator §7, §8 | Watchfire defends Continuance in AAR §3 (L91) | §3 added |

Scoring key `ds-044` answered "No." to an open question; v1.1 gives the probe its own reference answer. README "Orion Observatory" (0 hits in CanonRec) became "Orion Station (The Observatory)". The native continuity receipt labeled Emily Roberts "L1 steward"; `ORION.ENTITY.0013` gives LLM-Simulation Bridge Developer, and the v1.1 driver uses that role. v1.1 core outputs were regenerated and validated; its native CloudBank chains were not rerun and are marked stale in its changelog.

## 4. Layer bridge

The bundle releases five L2 packets to an L1 observer (`observatory_debrief` plus copies of the case file, the Ark and Eira interviews and the image review). No L1 record describes this debrief, and the bundle states that its L1 release times are authored assumptions. The owner authorized staging the bridge on 2026-12-19 (§6). It lands as one STAGING L1 timeline event, with Emily Roberts in her canon role and the timestamp UNDETERMINED.

## 5. Promotion assessment

| Item | Tag | Reason |
|---|---|---|
| Bundle content (L2) | not promoted | Restates existing CANON; self-declared promotion-ineligible |
| L1 debrief review event | CANON (promoted from STAGING 2026-12-20) | Owner decision; no L1 contradiction; timing stays UNDETERMINED (§8) |

## 6. Authority

Owner message, 2026-12-19, answering three offered next steps (fix the replay; record this check; stage the L1 debrief): "all three, proceed please".

## 7. Action items

1. Rerun the v1.1 native chains against the pinned CloudBank checkout (`cc65c919`) before relying on native results.
2. Fix the debrief's station time if a canon source ever anchors it; until then it stays UNDETERMINED.

## 8. Promotion addendum (2026-12-20)

Owner decision, 2026-12-20, answering whether the Dark Star L1 debrief should go into station canon or stay a replay-only assumption: "Add it to canon".

- The event moved from `staging/dark_star_l1_debrief__2026-12-19/` to `canon/L1/station/events/`, which mirrors `canon/L2/events/`. The staging packet's README and manifest were removed with it.
- Its frontmatter now reads `certainty: CANON`, `prev_certainty: STAGING`, with a `promotion_to_canon` block in the form the 2026-07-21 Major Promotion Pass used.
- Conflict scan: no L1 record contradicts the event; Emily Roberts appears in her canon role; no L2 record or certainty changes, and Ark's and Eira's accounts stay testimony.
- The station time stays UNDETERMINED. No canon source fixes it.

*Built for consistency, clarity, and care.*
