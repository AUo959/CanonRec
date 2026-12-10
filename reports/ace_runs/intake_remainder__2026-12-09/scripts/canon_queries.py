"""Intake remainder 2026-12-09: read-only canon-fact retrievals through tools/aurora_ace.py.

Only items with a committed JSON evidence surface in CanonRec are runnable (the canon
resolver reads JSON only). The rest are recorded as capability gaps in README.md.
"""
import json, subprocess
from pathlib import Path
OUT = Path.home()/"dev/aurora-ace-reviews/intake-remainder-20261209"
WT = Path.home()/"dev/aurora-ace-worktrees/orioncore-intake-20261209"
PY = str(Path.home()/"dev/aurora-ace-runtime/bin/python")
LABEL = "intake remainder 2026-12-09"
L3P = "canon/L3/THREADCORE_UPGRADED_PAYLOAD_v3.5.1_loom_unification.json"
STAFF = "canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json"
Q = [
 # id, question, subject_ref, field_path, claim_path, certainty_path, evidence, layers
 ("markov_role", "What is Julian Markov's position on Orion Station (R&D session logged 'propulsion & power')?",
  "ORION.ENTITY.0020", "character.role",
  "orion_station_staff_manifest.command_structure.department_heads.chief_security_officer.position", "certainty", [STAFF], ["L1"]),
 ("markov_role_name_check", "Who holds the Chief Security Officer post in the L1 staff registry?",
  "ORION.ENTITY.0020", "character.name",
  "orion_station_staff_manifest.command_structure.department_heads.chief_security_officer.name", "certainty", [STAFF], ["L1"]),
 ("threadcore_glyph_agents", "Which glyph agents does the committed THREADCORE L3 payload declare (restore capsule names Glyphon, Axiomera, Sentari, Caelion)?",
  "threadcore_payload_v3_5_1", "threadcore.glyph_agents", "glyph_agents", "certainty", [L3P], ["L3"]),
 ("threadcore_version", "What THREADCORE version is committed at L3 (restore capsule v3.5_macroready; recovered v3.6 macrodrift)?",
  "threadcore_payload_v3_5_1", "threadcore.version", "version", "certainty", [L3P], ["L3"]),
 ("threadcore_anchor_seed", "What anchor seed does the committed THREADCORE L3 payload use (transfer node says EOS_SEED_ORION)?",
  "threadcore_payload_v3_5_1", "threadcore.anchor_seed", "anchor_seed", "certainty", [L3P], ["L3"]),
]
rows = []
for qid, question, subj, field, claim, cert, ev, layers in Q:
    question = f"{question} [{LABEL}]"
    ctx = {"subject_ref": subj, "evidence_refs": ev, "layers": layers}
    cp = OUT/"inputs"/f"ctx_canon_{qid}.json"; cp.write_text(json.dumps(ctx, indent=2))
    out = OUT/"step2"/qid
    cmd = [PY, "tools/aurora_ace.py", "resolve", "--subject-kind", "canon", "--question", question, "--context", str(cp),
           "--field-path", field, "--claim-path", claim, "--certainty-path", cert,
           "--requester-kind", "agent", "--requester-id", "claude-code",
           "--trigger-reason", f"{LABEL}: read-only canon retrieval", "--out", str(out)]
    p = subprocess.run(cmd, cwd=WT, capture_output=True, text=True)
    (OUT/"step2"/f"{qid}.stdout.json").write_text(p.stdout + ("\n--- stderr ---\n" + p.stderr if p.stderr else ""))
    try: res = json.loads(p.stdout)
    except Exception: res = {"ok": False, "raw": (p.stdout + p.stderr)[-2000:]}
    row = {"id": qid, "question": question, "ok": res.get("ok"), "status": res.get("status"), "error": res.get("error"),
           "code": res.get("code"), "raw": res.get("raw")}
    rp = out/"determination_receipt.json"
    if rp.exists():
        r = json.loads(rp.read_text())
        row.update(determination_id=r["determination_id"], status_receipt=r.get("status"),
                   value=[f.get("value") for f in r["answer"].get("fields", [])] if isinstance(r.get("answer"), dict) else None,
                   blockers=r.get("blockers", []), conflicts=r.get("conflicts", []),
                   materialization=r.get("materialization", {}).get("status"))
    rows.append(row); print(json.dumps(row, ensure_ascii=False)[:1200]); print()
(OUT/"canon_query_results.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False))
