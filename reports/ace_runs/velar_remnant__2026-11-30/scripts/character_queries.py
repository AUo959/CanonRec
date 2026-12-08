"""Velar remnant character retrieval + completion (candidate/preview only; never materialized)."""
import json, subprocess
from pathlib import Path
OUT = Path.home()/"dev/aurora-ace-reviews/velar-remnant-20261130"
WT = Path.home()/"dev/aurora-ace-worktrees/orioncore-velar-20261130"
PY = str(Path.home()/"dev/aurora-ace-runtime/bin/python")
rows = []
for who in ["kryss", "daela"]:
    for phase, verb, reason in [("retrieval", "Resolve the existing", "Velar remnant ACE pass 2026-11-30 confirmation re-run (read-only)"),
                                ("completion", "Complete the", "Velar remnant ACE pass 2026-11-30: retrieval found no canon record (candidate only, not materialized)")]:
        out = OUT/"step1"/f"{who}_{phase}"
        cmd = [PY, "tools/aurora_ace.py", "resolve", "--subject-kind", "character",
               "--question", f"{verb} Velar character {who} for the Velar remnant pass",
               "--context", str(OUT/"inputs"/f"ctx_{who}_{phase}.json"), "--seed", "808",
               "--requester-kind", "agent", "--requester-id", "claude-code",
               "--trigger-reason", reason, "--out", str(out)]
        p = subprocess.run(cmd, cwd=WT, capture_output=True, text=True)
        (OUT/"step1"/f"{who}_{phase}.stdout.json").write_text(p.stdout + ("\n--- stderr ---\n" + p.stderr if p.stderr else ""))
        try: res = json.loads(p.stdout)
        except Exception: res = {"raw": p.stdout + p.stderr}
        row = {"id": f"{who}_{phase}", "rc": p.returncode, "ok": res.get("ok"), "status": res.get("status"), "error": res.get("error"), "code": res.get("code")}
        cand = list((out/"candidate").glob("*.json")) if (out/"candidate").exists() else []
        if cand:
            c = json.loads(cand[0].read_text())
            row.update(canonical_id=c["canonical_id"], canonical_name=c["canonical_name"], aliases=c.get("aliases"),
                       name_provenance=c.get("name_provenance"),
                       selection_mode=c.get("naming_receipt", {}).get("selection_mode"))
        rp = out/"determination_receipt.json"
        if rp.exists():
            r = json.loads(rp.read_text())
            row["status_receipt"] = r.get("status"); row["blockers"] = r.get("blockers", [])
            row["materialization"] = r.get("materialization", {}).get("status")
        rows.append(row); print(json.dumps(row)[:1500]); print()
(OUT/"character_results.json").write_text(json.dumps(rows, indent=2))
