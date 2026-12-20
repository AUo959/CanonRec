"""Run the P2 hull-type canon queries through tools/aurora_ace.py (read-only)."""
import json, subprocess, sys
from pathlib import Path
OUT = Path(sys.argv[1]); WT = Path(sys.argv[2])
Q = [
 ("reliant_hull_type","What hull type is the Reliant-Class (cls_reliant)?","ship.class_hull_type","class_hull_type","certainty"),
 ("sentinel_hull_type","What hull type is the Sentinel-Class (cls_sentinel)?","ship.class_hull_type","class_hull_type","certainty"),
 ("palisade_hull_type","What hull type is the Palisade-Class (cls_palisade)?","ship.class_hull_type","class_hull_type","certainty"),
 ("judicator_hull_type","What hull type is the Judicator-Class (cls_judicator)?","ship.class_hull_type","class_hull_type","certainty"),
 ("supercarrier_vs_heavy_carrier","Is a Judicator-Class supercarrier larger than a Palisade-Class heavy carrier (stated length, mass or displacement)?","ship.length_m","specifications.length_m","certainty"),
]
rows=[]
for qid,question,field,claim,cert in Q:
    ctx = OUT/"inputs"/(f"ctx_{qid}.json" if (OUT/"inputs"/f"ctx_{qid}.json").exists() else f"ctx_{qid.split('_')[0]}_hull_type.json")
    out = OUT/"step1"/qid
    cmd=[sys.executable,"tools/aurora_ace.py","resolve","--subject-kind","canon","--question",question,"--context",str(ctx),
         "--field-path",field,"--claim-path",claim,"--certainty-path",cert,
         "--requester-kind","agent","--requester-id","claude-code",
         "--trigger-reason","GUMAS P2 size-tier hull-type questions, 2026-12-20 (read-only retrieval)","--out",str(out)]
    p=subprocess.run(cmd,cwd=WT,capture_output=True,text=True)
    try: res=json.loads(p.stdout)
    except Exception: res={"ok":False,"raw":(p.stdout+p.stderr)[-800:]}
    row={"id":qid,"ok":res.get("ok"),"status":res.get("status"),"error":res.get("error"),"code":res.get("code"),"answer":res.get("answer"),"raw":res.get("raw")}
    rp=out/"determination_receipt.json"
    if rp.exists():
        r=json.loads(rp.read_text())
        row.update(determination_id=r["determination_id"],value=[f.get("value") for f in r["answer"].get("fields",[])] if isinstance(r["answer"],dict) else None,
                   blockers=r.get("blockers",[]),conflicts=r.get("conflicts",[]),status_receipt=r.get("status"),materialization=r["materialization"]["status"])
    rows.append(row); print(json.dumps(row)[:900]); print()
(OUT/"canon_query_results.json").write_text(json.dumps(rows,indent=2))
