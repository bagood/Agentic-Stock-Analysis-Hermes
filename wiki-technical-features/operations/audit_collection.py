# /// script
# requires-python = ">=3.12"
# dependencies = ["PyYAML==6.0.3"]
# ///
"""Read-only audit of collection coverage, exact contracts, provenance and links.
Run from repository root. Writes only ingestion-reports/quality-audit.json.
"""
from pathlib import Path
import json,sys,re
import yaml
from collections import Counter
sys.path.insert(0,str(Path('.agents/skills/llm-wiki-markdown/scripts').resolve()))
from common import read_page,digest,validate,collect_mentions,content_pages,destinations,resolve_resource
w=Path('wiki-technical-features').resolve();root=Path('instructions').resolve();bundle=w/'wiki'
m=json.loads((w/'manifest.json').read_text());rr={r['relative_path']:r for r in m['sources'].values()}
found={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.suffix.lower() in {'.md','.json','.txt'}}
assert found==set(rr)
for rel,r in rr.items():
 assert digest((root/rel).read_bytes())==r['sha256']==digest((w/r['raw_file']).read_bytes()),rel
 fm,body=read_page(w/r['page'])
 assert fm['coverage']=={'complete':True,'total_lines':r['total_lines'],'ranges':[[1,r['total_lines']]] if r['total_lines'] else []}
 assert r['page_complete'] and digest((w/r['page']).read_bytes())==r['page_sha256']
raw=json.loads((w/rr['technical_feature_catalog_v1.json']['raw_file']).read_text());features=raw['features']
columns=(w/rr['technical_indicator_features.txt']['raw_file']).read_text().splitlines()
entities={};families=Counter();peer_links=0;formula_links=0
for p in (bundle/'entities').glob('*.md'):
 if p.name=='index.md':continue
 fm,body=read_page(p);name=fm['feature_name'];entities[name]=fm
 assert fm['semantic_contract']==features[name]
 assert fm['source_count']==2 and len({s['id'] for s in fm['sources']})==2
 assert raw['features'][name]['meaning'] in body
 card_sid=next(x['id'] for x in fm['sources'] if x['id']!=rr['technical_feature_catalog_v1.json']['source_id'])
 card=m['sources'][card_sid];source_fm,source_body=read_page(w/card['page'])
 assert 'entities/'+p.name in source_fm['entities']
 raw_card=(w/card['raw_file']).read_text()
 start=raw_card.split('---',2)
 cfm=yaml.safe_load(start[1]);assert cfm['feature_name']==name and cfm['family']==fm['family']
 definition=start[2].split('## Definition\n\n')[1].split('\n\n##')[0]
 assert definition==features[name]['meaning']
 for k,label in [('unit_scale','**Unit and scale:** '),('lookback_sessions','**Historical lookback:** '),('publication_lag_sessions','**Publication lag (trading sessions):** ')]:
  assert re.search(re.escape(label)+r'(.+)',raw_card)[1].strip()==str(features[name][k])
 # Every related card link must be retained in the canonical entity page.
 section=raw_card.split('## Related features')[1].split('Family navigation:')[0]
 for label,target in re.findall(r'\[([^\]]+)\]\(([^)]+\.md)\)',section):
  assert f']({target})' in body,(name,target)
  peer_links+=1
 families[fm['family']]+=1
 formula_links+=body.count('— named in the definition.')
assert set(entities)==set(features) and len(entities)==210
assert len(columns)==205 and len(set(columns))==205
assert set(features)-set(columns)=={'Open','High','Low','Close','Volume'}
counts=collect_mentions(w)
remaining={ref:r for kind in counts.values() for ref,r in kind.items() if not r['qualifies']}
assert set(remaining)=={'concepts/ticker-csv-storage.md'}
for kind in counts.values():
 for ref,r in kind.items():
  assert (bundle/ref).is_file()==r['qualifies'],ref
pages=content_pages(bundle);types=Counter();local_links=0
for p in pages:
 fm,body=read_page(p);types[fm['type']]+=1
 assert body.count('<!-- BEGIN GENERATED -->')==body.count('<!-- END GENERATED -->')==1
 assert '## Human notes' in body
 for target in destinations(body)[0]:
  resolved,_=resolve_resource(p,target,bundle)
  if resolved is not None:
   assert resolved.exists(),(p,target)
   local_links+=1
 for source in fm.get('sources',[]):
  assert source['id'] in m['sources']
 if fm['type'] in {'entity','concept'}:
  refs=counts['entities' if fm['type']=='entity' else 'concepts'][p.relative_to(bundle).as_posix()]
  assert {s['id'] for s in fm['sources']}==set(refs['source_ids'])
  used=set(re.findall(r'(?<!^)\[\^([\w-]+)\](?!:)',body,re.M))
  assert {s['id'] for s in fm['sources']}<=used
assert types==Counter({'source':215,'entity':210,'concept':31,'overview':1})
ov,_=read_page(bundle/'overview.md');assert ov['total_sources']==215 and ov['total_pages']==len(pages)
validation=validate(w);assert validation['valid'],validation
result={'passed':True,'discovered':len(found),'accepted':len(rr),'processed_and_acknowledged':sum(r['page_complete'] for r in m['sources'].values()),'skipped':0,'failed':0,'extensions':dict(Counter(Path(p).suffix for p in found)),'knowledge_pages':dict(types),'all_original_and_snapshot_hashes_match':True,'all_sources_have_complete_exact_coverage':True,'all_catalog_card_semantic_fields_match':True,'exact_feature_pages':len(entities),'families':dict(sorted(families.items())),'csv_listed_columns':len(columns),'catalog_only_raw_fields':sorted(set(features)-set(columns)),'source_listed_peer_links_verified':peer_links,'explicit_named_input_links':formula_links,'local_body_links_verified':local_links,'all_synthesis_provenance_used_and_exact':True,'remaining_candidates':{ref:r['source_ids'] for ref,r in remaining.items()},'validation':validation}
(w/'ingestion-reports/quality-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in {'families','remaining_candidates','validation'}},indent=2))
