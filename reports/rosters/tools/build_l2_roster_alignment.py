#!/usr/bin/env python3
"""Rebuild a roster alignment report from committed CanonRec records.

Usage: python3 THIS_SCRIPT REPO_ROOT OUTPUT_JSON COMMIT
Reads canon files only; writes one JSON report. See reports/rosters/README.md.
"""
import sys, json, glob, os
repo, out, commit = sys.argv[1], sys.argv[2], sys.argv[3]
E = os.path.join(repo, 'canon/L2/entities')
FJ = "canon/L2/factions/GUMAS_Factions.json"
P = lambda n: f"canon/L2/entities/polities/{n}.json"
orgs = {}
for p in glob.glob(os.path.join(E, 'organizations/*.json')) + glob.glob(os.path.join(E, 'polities/*.json')):
    try: d = json.load(open(p))
    except Exception: continue
    if 'entity_id' in d: orgs[d['entity_id']] = (d.get('faction_bindings') or [], os.path.relpath(p, repo))

# faction-level rules: tag, flag, basis, certainty, note
FAC = {
 'galactic_union': ('UNION', False, None, 'CITED', None),
 'separatist_confed': ('NON_UNION', True, P('polity_separatist_confederation') + ' ("Anti-Union"); ' + FJ + ' (Separatist Movements: "Anti-Union")', 'CITED', None),
 'ai_warlord': ('NON_UNION', True, P('polity_ai_warlord_collective') + '; ' + FJ + ' (AI Warlords: "Independent or Adversarial")', 'CITED', None),
 'velar_imperium': ('NON_UNION', True, P('polity_velar_imperium') + ' (remnant Imperium, outside the Union; former core worlds absorbed into it); ' + FJ + ' (Velar Imperium: "Mixed")', 'CITED',
                    'The Velari people also hold Union membership; this tag is about the Imperium faction, not the species.'),
 'pmc_syndicate': ('AMBIGUOUS', True, P('polity_pmc_syndicate') + ' (covert contract with Union black ops; "the Union is the client, not the adversary"); ' + FJ + ' (Corporate PMCs: "Mixed")', 'CITED', None),
 'outer_colonies': ('AMBIGUOUS', True, P('polity_outer_colonies') + ' (posture toward the Union is conditional)', 'CITED', None),
 'zyphari_compact': ('AMBIGUOUS', True, P('polity_zyphari_compact') + ' ("Officially neutral, while manipulating Union politics"; formal Union standing unsettled)', 'CITED', None),
 'prime_construct': ('DUAL', True, P('polity_prime_construct') + ' (sovereign AI system near Union space); ' + P('polity_ai_warlord_collective') + ' ("Prime Construct (now Union-aligned)")', 'CITED',
                     'Sovereign polity that is also Union-aligned. Canon itself flags a conflict: AI cannot hold political power in the Union vs the Construct has its own political rights.'),
 'ai_vanguard': ('DUAL', True, 'canon/L2/entities/organizations/org_ai_vanguard.json ("Union-aligned and politically embedded"; bound to galactic_union; drifting from the Chancellor\'s control)', 'CITED',
                 'Leads a distinct AI bloc that works through Union institutions toward AI governance.'),
 'crimson_pact': ('NON_UNION', True, P('polity_crimson_pact') + ' (antagonism runs sideways into the separatist camp); ' + FJ + ' (Crimson Pact: "Unknown")', 'CITED', 'Outside the Union; its stance toward the Union is recorded as Unknown.'),
 'fleet_shadow_fleet': ('NON_UNION', True, 'canon/L2/entities/organizations/fleet_shadow_fleet.json (hostile fleet; "Shadow Fleet" is a Union designation)', 'CITED', None),
}
for f, pol in [('elari_ascendancy','polity_elari_ascendancy'),('vorran_clans','polity_vorran_clans'),('tharaxian_nomads','polity_tharaxian_nomads'),('kaelar_orders','polity_kaelar_orders')]:
    FAC[f] = ('NON_UNION', True, P(pol) + ' (separate polity bound to its own faction)', 'UNSURE', 'Canon records no Union relationship for this polity, member or otherwise.')

OVR = {
 'char_thalen_rynn': ('AMBIGUOUS', True, 'char_thalen_rynn.json binds galactic_union, but his org canon/L2/entities/organizations/org_republican_reformists.json binds velar_imperium', 'UNSURE',
                      'Conflict inside canon: character and organization point to different factions.'),
 'char_iskar_veyr': ('AMBIGUOUS', True, 'char_iskar_veyr.json binds galactic_union, but Daeryth Enclave is recorded as the Reformist capital of the Velar Republican Movement (DRIFT_LOG 2026-07-21 place salvage)', 'UNSURE',
                     'Record is UNCONFIRMED and introduced in a design passage.'),
 'char_varnak': ('UNION', False, 'char_varnak.json description: a candidate in the Galactic Union chancellorship race', 'CITED',
                 'faction_bindings is empty in the record; the Union reading comes from the description.'),
 'char_calder_vey': ('AMBIGUOUS', True, 'char_calder_vey.json: faction_bindings empty; primary suspect in the covert Kallis Foundry reactivation, at large', 'UNSURE', 'Canon assigns no faction.'),
 'char_theryn_kaelvakar': ('AMBIGUOUS', True, P('polity_outer_colonies') + ' (conditional posture toward the Union); char record binds outer_colonies', 'CITED',
                           'Title "Confederation Leader" and alias "Pirate Queen" invite confusion with the Separatist Confederation; canon binds Outer Colonies only.'),
}
NOTES = {
 'char_haden_korr': 'Record is UNCONFIRMED. Archive allegiance: "Union Loyalist, but skeptical of Zylox\'s leadership" (internal dissent, not a split allegiance).',
 'char_selia_trask': 'Former Union senator, now Separatist political leader (archive allegiance).',
 'char_syrr_velkonn': 'Noted as a potential reformist (org_house_velkonn).',
 'char_lirian_vael_torin': 'Covert advisor to Chancellor Zylox; covert role, Union allegiance.',
 'char_elias_radek': 'Record carries an unresolved conflict flag (Radek vs Idris Vale as Sentinel lead). Allegiance unaffected.',
 'char_eriana_vos': 'Archive allegiance: "PMC Intelligence Division (Corporate Spy Network)".',
 'char_overseer_theta_9': 'Archive allegiance: "AI-Warlord Splinter Group (Moderate AI Faction)"; seeks negotiation and sees the Prime Construct as a potential ally.',
}
chars, mism = [], []
for p in sorted(glob.glob(os.path.join(E, 'characters/*.json'))):
    d = json.load(open(p)); rel = os.path.relpath(p, repo); eid = d['entity_id']
    fb = d.get('faction_bindings') or []
    al = d.get('allegiance') or (d.get('archive_profile') or {}).get('allegiance')
    for o in d.get('organization_ids') or []:
        if o in orgs and orgs[o][0] and fb and not set(orgs[o][0]) & set(fb):
            mism.append(f"{d['name']}: binds {fb}, org {o} binds {orgs[o][0]}")
    if eid in OVR: tag, flag, basis, cert, note = OVR[eid]
    elif len(fb) == 1 and fb[0] in FAC:
        tag, flag, basis, cert, note = FAC[fb[0]]
        basis = f"{rel} (faction_bindings: {fb[0]})" + (f"; {basis}" if basis else "")
    else:
        tag, flag, basis, cert, note = ('AMBIGUOUS', True, f"{rel} (faction_bindings: {fb})", 'UNSURE', 'No rule for this binding.')
    if d['certainty'] != 'CANON' and cert == 'CITED': cert = 'UNSURE'
    notes = [n for n in (note, NOTES.get(eid)) if n]
    chars.append({"entity_id": eid, "name": d['name'], "aliases": d.get('aliases') or [], "layer": "L2",
      "role": d.get('role'), "faction_bindings": fb, "organization_ids": d.get('organization_ids') or [],
      "canon_certainty": d['certainty'], "status": d.get('status'), "canon_record": rel,
      "alignment": {"union_alignment": tag, "flag": flag, "basis": basis, "certainty": cert, "notes": notes},
      "archive_allegiance_reference": ({"value": al, "certainty": "reference (archive_profile)"} if al else None)})
from collections import Counter
cnt = Counter(c['alignment']['union_alignment'] for c in chars)
doc = {"meta": {"title": "GUMAS L2 character roster with alignment tags (draft)", "file": os.path.basename(out),
   "version": "0.1", "date": "2026-12-20", "status": "STAGING", "authority": "derived report; does not change any canonical record",
   "primary_canon": f"github.com/AUo959/CanonRec @ {commit}", "source_set": "canon/L2/entities/characters/*.json (all 74 records)",
   "companion": "ORION__DATA__CHARACTER_ROSTER_ALIGNMENT__v0.1__2026-12-19.json (L1/L3 and AU)",
   "alignment_scheme": "Same as the ORION L1 draft: UNION, NON_UNION, AMBIGUOUS, DUAL; flag = true for NON_UNION, AMBIGUOUS, DUAL. certainty CITED = tag rests on a cited canon line; UNSURE = canon is silent, unconfirmed or disagrees with itself.",
   "counts": dict(cnt, total=len(chars), flagged=sum(c['alignment']['flag'] for c in chars),
                  unsure=sum(c['alignment']['certainty']=='UNSURE' for c in chars))},
  "characters": chars,
  "flagged": {t: [c['name'] for c in chars if c['alignment']['union_alignment']==t] for t in ('DUAL','AMBIGUOUS','NON_UNION')},
  "canon_inconsistencies_found": mism,
  "footer": "Built for consistency, clarity, and care."}
open(out, 'w', encoding='utf-8', newline='\n').write(json.dumps(doc, indent=2, ensure_ascii=False) + '\n')
print(json.dumps(doc['meta']['counts'])); print(json.dumps(doc['flagged'], indent=1)); print(mism)
