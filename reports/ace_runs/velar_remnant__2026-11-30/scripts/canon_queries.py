"""Run the Velar remnant canon-fact resolver queries through tools/aurora_ace.py."""
import json, subprocess, sys
from pathlib import Path
OUT = Path.home()/"dev/aurora-ace-reviews/velar-remnant-20261130"
WT = Path.home()/"dev/aurora-ace-worktrees/orioncore-velar-20261130"
PY = str(Path.home()/"dev/aurora-ace-runtime/bin/python")
E = "canon/L2/entities/"
Q = [
 # step, id, question, subject_ref, field_path, claim_path, certainty_path, evidence
 ("step2","clm001_talvaren_org_ids","Which organizations is Virex Tal'Varen recorded as belonging to (staged CLM-VELAR-REM-001: leads the Imperial Loyalists)?","char_virex_talvaren","character.organization_ids","organization_ids","certainty",[E+"characters/char_virex_talvaren.json"]),
 ("step2","clm001_loyalists_leadership","Who leads the Imperial Loyalists (staged CLM-VELAR-REM-001)?","org_imperial_loyalists","organization.leadership_status","stance.leadership.status","certainty",[E+"organizations/org_imperial_loyalists.json"]),
 ("step2","clm010_tyren_org_ids","Which organizations is Jaxx Tyren recorded as belonging to (staged CLM-VELAR-REM-010: leads the Outer Colony Warlords)?","char_jaxx_tyren","character.organization_ids","organization_ids","certainty",[E+"characters/char_jaxx_tyren.json"]),
 ("step3","a1_judicator_class_complement_fieldcert","What is the Judicator-Class typical crew complement (field-level certainty)?","cls_judicator","ship.crew_complement","typical_complement","typical_complement_certainty",[E+"ship_classes/cls_judicator.json",E+"mobile_assets/vessel_gu_001.json"]),
 ("step3","a2_judicator_prime_crew","What is the crew of G.U.S. Judicator Prime?","vessel_gu_001","ship.crew_complement","crew_approx","certainty",[E+"ship_classes/cls_judicator.json",E+"mobile_assets/vessel_gu_001.json"]),
 ("step3","a3_judicator_class_complement_recordcert","CONTROL: Judicator-Class typical_complement read with record-level certainty only","cls_judicator","ship.crew_complement","typical_complement","certainty",[E+"ship_classes/cls_judicator.json"]),
 ("step3","b1_warspite_class","What class is G.U.S. Warspite?","vessel_gu_warspite","ship.class_id","class_id","certainty",[E+"mobile_assets/vessel_gu_warspite.json"]),
 ("step3","b2_indomitable_class","What class is G.U.S. Indomitable?","vessel_gu_indomitable","ship.class_id","class_id","certainty",[E+"mobile_assets/vessel_gu_indomitable.json"]),
 ("step3","b3_reliant_class","What class is G.U.S. Reliant?","vessel_gu_reliant","ship.class_id","class_id","certainty",[E+"mobile_assets/vessel_gu_reliant.json"]),
 ("step3","b4_three_vessels_class_entity","Which class entity do Warspite, Indomitable and Reliant bind to?","vessel_gu_warspite","ship.class_entity_id","class_entity_id","certainty",[E+"mobile_assets/vessel_gu_warspite.json",E+"mobile_assets/vessel_gu_indomitable.json",E+"mobile_assets/vessel_gu_reliant.json"]),
 ("step3","c1_umbra_stalker_complement","What crew complement does G.U.S. Umbra Stalker inherit from its class?","vessel_gu_002","ship.crew_complement","derived_capabilities.class_typical_complement","certainty",[E+"mobile_assets/vessel_gu_002.json"]),
 ("step3","c2_sentinel_class_complement","What is the Sentinel-Class typical complement?","cls_sentinel","ship.crew_complement","typical_complement","certainty",[E+"ship_classes/cls_sentinel.json"]),
 ("step3","c3_sentinel_recovered_profile_crew","What crew complement does the recovered Sentinel-Class hunter profile give?","cls_sentinel","ship.crew_complement","recovered_profile.crew_complement","certainty",[E+"ship_classes/cls_sentinel.json"]),
 ("step3","c4_umbra_stalker_vs_class_role","What role does Umbra Stalker carry, against the Sentinel-Class role?","vessel_gu_002","ship.role","derived_capabilities.class_role","certainty",[E+"mobile_assets/vessel_gu_002.json"]),
]
rows=[]
for step,qid,question,subj,field,claim,cert,ev in Q:
    cp = OUT/"inputs"/f"ctx_{qid}.json"  # reused verbatim from the 2026-11-29 run
    out = OUT/step/qid
    cmd=[PY,"tools/aurora_ace.py","resolve","--subject-kind","canon","--question",question,"--context",str(cp),
         "--field-path",field,"--claim-path",claim,"--certainty-path",cert,
         "--requester-kind","agent","--requester-id","claude-code",
         "--trigger-reason","Velar remnant ACE pass 2026-11-30 confirmation re-run (read-only)","--out",str(out)]
    p=subprocess.run(cmd,cwd=WT,capture_output=True,text=True)
    try: res=json.loads(p.stdout)
    except Exception: res={"ok":False,"raw":p.stdout+p.stderr}
    row={"id":qid,"step":step,"ok":res.get("ok"),"status":res.get("status"),"error":res.get("error"),"code":res.get("code"),"answer":res.get("answer")}
    rp=out/"determination_receipt.json"
    if rp.exists():
        r=json.loads(rp.read_text())
        row["determination_id"]=r["determination_id"]
        row["value"]=[f.get("value") for f in r["answer"].get("fields",[])] if isinstance(r["answer"],dict) else None
        row["blockers"]=r.get("blockers",[])
        row["conflicts"]=r.get("conflicts",[])
        row["status_receipt"]=r.get("status")
        row["materialization"]=r["materialization"]["status"]
        row["receipt"]=str(rp)
    rows.append(row); print(json.dumps(row)[:700]); print()
(OUT/"canon_query_results.json").write_text(json.dumps(rows,indent=2))
