"""Intake remainder 2026-12-09: character RETRIEVAL only (no completion, no materialization, no ledger)."""
import json, subprocess
from pathlib import Path
OUT = Path.home()/"dev/aurora-ace-reviews/intake-remainder-20261209"
WT = Path.home()/"dev/aurora-ace-worktrees/orioncore-intake-20261209"
PY = str(Path.home()/"dev/aurora-ace-runtime/bin/python")
S = "aurora-ace-reviews/intake-remainder-20261209/sources/"
LABEL = "intake remainder 2026-12-09"
BASE = {"existence_status": "possible_existing", "origin_is_simulation": False, "location_type": "undetermined"}
CTX = {
 "keira_loomis": dict(name="Keira Loomis", canonical_name="Keira Loomis", aliases=[], role="Visual Concepts Lead",
     origin="GUMAS_Staff_Core_Module_Rebuild.json (2025-06 restore capsule deliverable)",
     contextual_refs=[S+"GUMAS_Staff_Core_Module_Rebuild.json", S+"THREADCORE_GUMAS_Master_Restore_v1_RC.yaml"]),
 "dante_valen": dict(name="Dante Valen", canonical_name="Dante Valen", aliases=[], role="Group Comms Facilitator (Live Chat Host)",
     origin="GUMAS_Staff_Core_Module_Rebuild.json (2025-06 restore capsule deliverable)",
     contextual_refs=[S+"GUMAS_Staff_Core_Module_Rebuild.json", S+"THREADCORE_GUMAS_Master_Restore_v1_RC.yaml"]),
 "amelia_rivers": dict(name="Dr. Amelia Rivers", canonical_name="Dr. Amelia Rivers", aliases=["Amelia Rivers"], role="AI Systems Specialist (Original Panel)",
     origin="GUMAS_Staff_Core_Module_Rebuild.json (2025-06 restore capsule deliverable)",
     contextual_refs=[S+"GUMAS_Staff_Core_Module_Rebuild.json", "CanonRec:DRIFT_LOG.md"]),
 "elira_agent": dict(name="Elira", canonical_name="Elira", aliases=["quantum.elira.v1"], role="Dormant agent template (quantum.elira.v1)",
     origin="agent_template_quantum_elira.vsig (2025-05)",
     contextual_refs=[S+"agent_template_quantum_elira.vsig"]),
 "julian_markov_role": dict(name="Julian Markov", canonical_name="Julian Markov", aliases=["Lt. Julian Markov", "Markov"], role="Propulsion & Power Systems",
     origin="Senior_Staff_R&D_session.md (2026-04-09; session itself flags this role as an in-session fabrication)",
     contextual_refs=[S+"Senior_Staff_R&D_session.md"]),
}
rows = []
for key, ctx in CTX.items():
    ctx = {**BASE, **ctx}
    cp = OUT/"inputs"/f"ctx_char_{key}.json"; cp.write_text(json.dumps(ctx, indent=2, ensure_ascii=False))
    out = OUT/"step1"/f"{key}_retrieval"
    q = f"Resolve the existing character {ctx['name']} ({ctx['role']}) for the {LABEL} pass"
    cmd = [PY, "tools/aurora_ace.py", "resolve", "--subject-kind", "character", "--question", q,
           "--context", str(cp), "--seed", "1209", "--requester-kind", "agent", "--requester-id", "claude-code",
           "--trigger-reason", f"{LABEL}: read-only retrieval; Travis rules on any match", "--out", str(out)]
    p = subprocess.run(cmd, cwd=WT, capture_output=True, text=True)
    (OUT/"step1"/f"{key}_retrieval.stdout.json").write_text(p.stdout + ("\n--- stderr ---\n" + p.stderr if p.stderr else ""))
    try: res = json.loads(p.stdout)
    except Exception: res = {"raw": (p.stdout + p.stderr)[-2000:]}
    row = {"id": key, "question": q, "rc": p.returncode, "ok": res.get("ok"), "status": res.get("status"),
           "error": res.get("error"), "code": res.get("code"), "raw": res.get("raw")}
    if (out/"candidate").exists(): row["UNEXPECTED_candidate"] = [c.name for c in (out/"candidate").glob("*")]
    rp = out/"determination_receipt.json"
    if rp.exists():
        r = json.loads(rp.read_text())
        row.update(determination_id=r.get("determination_id"), status_receipt=r.get("status"),
                   blockers=r.get("blockers", []), answer=r.get("answer"),
                   materialization=r.get("materialization", {}).get("status"))
    rows.append(row); print(json.dumps(row, ensure_ascii=False)[:1500]); print()
(OUT/"character_results.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False))
