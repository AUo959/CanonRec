#!/usr/bin/env python3
"""Rebuild a roster alignment report from committed CanonRec records.

Usage: python3 THIS_SCRIPT REPO_ROOT OUTPUT_JSON COMMIT
Reads canon files only; writes one JSON report. See reports/rosters/README.md.
"""
import sys, re, json, os, glob
repo = sys.argv[1]; out = sys.argv[2]
COMMIT = sys.argv[3]
def fm(path):
    t = open(path, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---', t, re.S)
    d = {}
    for line in (m.group(1) if m else '').splitlines():
        r = re.match(r'^([a-z_0-9]+):\s*"?(.*?)"?\s*$', line)
        if r and r.group(2): d[r.group(1)] = r.group(2)
    a = re.search(r"Alignment: ([^.'\"]*)", t)
    d['_moral'] = a.group(1).strip() if a else None
    al = re.search(r'^aliases:\s*\[(.*?)\]', t, re.M)
    return d, t

PURPOSE = "canon/L1/station/STATION_PURPOSE_DEFINITION.md"
AURORA = "canon/AURORA.md"
REG = "canon/L1/station/operational_library_v2_2/ORION__ENTITY_REGISTRY__v1.0.md"
STAFF = "canon/L1/station/ORION_STATION_CANONICAL_STAFF_REGISTRY.json"

sheet = {
 "ORION.ENTITY.0001": {"layer":"L1","role":"Station Commander","division":"Command & Ethics"},
 "ORION.ENTITY.0003": {"layer":"L1","role":"Chief Ethics Officer","division":"Command & Ethics"},
 "ORION.ENTITY.0048": {"layer":"L1/L0","role":"Station Intelligence Core","division":"Integrated Systems"},
 "ORION.ENTITY.0008": {"layer":"L1","role":"Executive Officer (XO) / FleetOps Commander","division":"Command & Ethics"},
 "ORION.ENTITY.0040": {"layer":"L1","role":"Chief Science Officer","division":"Science & Simulation Oversight"},
 "ORION.ENTITY.0012": {"layer":"L1","role":"Lead Reflexivity Specialist","division":"Command & Ethics"},
 "ORION.ENTITY.0042": {"layer":"L2","role":"Architectural Coordination Relay","division":"Architecture"},
 "ORION.ENTITY.0047": {"layer":"L2","role":"Continuity & Reflection Dispatcher","division":"Documentation"},
 "ORION.ENTITY.0049": {"layer":"L3","role":"Ethics Arbitration Framework","division":"Governance / Ethics"},
 "ORION.ENTITY.0054": {"layer":"L3","role":"Anti-Obfuscation Framework","division":"Governance / Transparency"},
}

crew = []
for p in sorted(glob.glob(os.path.join(repo, 'canon/L1/characters/*.md'))):
    d, t = fm(p)
    rel = os.path.relpath(p, repo)
    eid = d['entity_id']
    open_q = []
    if eid == "ORION.ENTITY.0001":
        open_q.append("reports_to 'Fleet Command': named in the staff registry, crew manifest and CloudBank hierarchy.yaml but not defined as an entity. L1 retrieval is Aurora's prerogative (RULING-ACE-SCOPE-L1); routed there, not an owner question.")
    if eid in ("ORION.ENTITY.0036","ORION.ENTITY.0034"):
        open_q.append("Lacewing 'Cultural Liaison Flight': counterpart not named in canon; routed to Aurora's L1 retrieval (RULING-ACE-SCOPE-L1).")
    crew.append({
      "entity_id": eid, "name": d.get('name'), "display_name": d.get('display_name'),
      "entity_class": "HUMAN_L1", "layer": d.get('layer'), "role": d.get('role'),
      "division": d.get('division'), "clearance": d.get('clearance'),
      "canon_certainty": d.get('certainty'), "canon_record": rel,
      "on_sheet": eid in sheet,
      "alignment": {
        "union_alignment": "EXTERNAL_OBSERVER",
        "flag": False,
        "basis": f"{rel} (layer: L1); {PURPOSE} (L1 is the chassis that hosts the L2 simulation)",
        "certainty": "CITED_LAYER",
        "note": "Canon places this person at L1, outside the L2 Galactic Union frame. Canon states layer, not allegiance."
      },
      "moral_alignment_reference": ({"value": d['_moral'], "source": f"{rel} > Constellation Addenda", "certainty": "reference/staging"} if d['_moral'] else None),
      "open_questions": open_q,
    })

system = [
 {"entity_id":"ORION.ENTITY.0048","name":"Aurora","display_name":"Aurora (AU)","entity_class":"SYSTEM_INTELLIGENCE",
  "layer":"ALL","l1_seat":"technical_nodes.aurora_core","role":"Simulation Director","division":None,
  "canon_certainty":"CANON","canon_record":AURORA,"on_sheet":True,
  "alignment":{"union_alignment":"DUAL","flag":True,
    "basis":f"{AURORA}: L1 station awareness and operating system; L2 manager of the simulations; L3 enforcer of ethics and continuity",
    "certainty":"CITED","note":"Dual by layer, not by faction. AU acts inside L2 but is not a Union member; canon asserts no faction for AU."},
  "moral_alignment_reference":None,"open_questions":[]},
]
RELAYREC = "canon/L1/station/RELAY_AGENTS.md"
relays = [("0042","ARCHY","Architectural Coordination Relay","RELAY_AGENT"),
          ("0043","HALO","Continuity Graft (continuity system-entity, not a relay agent)","CONTINUITY_SYSTEM_ENTITY"),
          ("0044","LIORA","Communications & Interface Relay","RELAY_AGENT"),
          ("0045","OPPY","Operational Flight & Data Relay","RELAY_AGENT"),
          ("0046","RIVERTHREAD_808","Logistics & Memory Relay","RELAY_AGENT"),
          ("0047","STARLING_AU","Continuity & Reflection Dispatcher","RELAY_AGENT")]
for n, nm, role, cls in relays:
    eid = "ORION.ENTITY."+n
    system.append({"entity_id":eid,"name":nm,"display_name":nm,"entity_class":cls,
      "layer":"L1","role":role,"division":None,
      "canon_certainty":"CANON","canon_record":RELAYREC,"on_sheet":eid in sheet,
      "alignment":{"union_alignment":"EXTERNAL_OBSERVER","flag":False,
        "basis":f"{RELAYREC} (L1); {AURORA} ('Relay agents and HALO live at L1')","certainty":"CITED",
        "note":"L1 station layer, outside the L2 Union frame. The L2 rows in ORION__ENTITY_REGISTRY__v1.0.md are superseded."},
      "moral_alignment_reference":None,"open_questions":[]})
frames = [("0049","Axiomera","Ethics Arbitration Framework"),("0050","Caelion","Anchor Propagation Framework"),
          ("0051","Glyphon","Drift Alignment Framework"),("0052","Harmion","Symbolic Compression Framework"),
          ("0053","Sentari","Resonance Stabilization Framework"),("0054","Velatrix","Anti-Obfuscation Framework")]
for n, nm, role in frames:
    eid = "ORION.ENTITY."+n
    system.append({"entity_id":eid,"name":nm,"display_name":nm,"entity_class":"THREADCORE_FRAMEWORK",
      "layer":"L3","role":role,"division":None,"canon_certainty":"primary (registry v1.0 row)","canon_record":REG,
      "on_sheet":eid in sheet,
      "alignment":{"union_alignment":"EXTERNAL_OBSERVER","flag":False,
        "basis":f"{REG} (layer L3); {AURORA} ('THREADCORE frameworks live at L3')","certainty":"CITED",
        "note":"L3 law layer, outside the L2 Union frame."},
      "moral_alignment_reference":None,"open_questions":[]})

doc = {
  "meta": {
    "title": "ORION character roster with alignment tags (draft)",
    "file": os.path.basename(out), "version": "0.3", "date": "2026-12-20",
    "status": "STAGING", "authority": "derived report; does not change any canonical record",
    "primary_canon": f"github.com/AUo959/CanonRec @ {COMMIT}",
    "other_sources": [
      "Drive sheet 'ORION Character Bio Profiles for L1, L2, and L3' (sources dated 2026-02-07)",
      "Drive doc 'Aurora and GUMAS - Complete Reconstruction' (2026-04)"],
    "alignment_scheme": {
      "union_alignment": {
        "UNION": "Member or agent of the Galactic Union (L2)",
        "NON_UNION": "In-simulation, outside or against the Union (L2)",
        "AMBIGUOUS": "Allegiance or layer residency is unsettled in canon",
        "DUAL": "Holds standing in more than one frame (here: more than one layer)",
        "EXTERNAL_OBSERVER": "Outside the L2 Galactic Union frame entirely (L1 station or L3 law)"},
      "flag": "true for NON_UNION, AMBIGUOUS or DUAL (the highlight list)",
      "certainty": {"CITED": "tag rests on a cited canon line", "CITED_LAYER": "canon cites the layer; the tag follows from it",
                    "UNSURE": "canon disagrees with itself or is silent"},
      "moral_alignment_reference": "D&D-style alignment found in each record's Constellation Addenda; reference/staging, not canon"},
    "counts": {}
  },
  "crew_l1": crew,
  "system_entities": system,
  "flagged": [e["entity_id"]+" "+e["display_name"] for e in crew+system if e["alignment"]["flag"]],
  "footer": "Built for consistency, clarity, and care."
}
doc["meta"]["counts"] = {"crew_l1": len(crew), "system_entities": len(system), "flagged": len(doc["flagged"]),
  "on_sheet": sum(1 for e in crew+system if e["on_sheet"])}
open(out, 'w', encoding='utf-8', newline='\n').write(json.dumps(doc, indent=2, ensure_ascii=False) + '\n')
print(json.dumps(doc["meta"]["counts"]), doc["flagged"])
