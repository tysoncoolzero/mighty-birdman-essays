"""Blueprint-derived structural gate; strict JSON frontmatter is a YAML subset."""
import argparse,json,re,hashlib
from pathlib import Path

def parse(p):
 raw=p.read_text();assert raw.startswith('---\n'),'Missing frontmatter';head,body=raw[4:].split('\n---\n',1);return json.loads(head),body

def verify(root):
 nodes={};essays=list((root/'essays').glob('*.qmd'));assert essays,'No essays'
 for p in (root/'claims').glob('*.json'):
  n=json.loads(p.read_text());assert n['id'] not in nodes,'Duplicate node';nodes[n['id']]=n
  assert all(n.get(k) for k in ['origin_author','origin_id','url','access','reliability','spoke','wheel']),'Missing source metadata'
  assert type(n['access_tier']) is int and 0<=n['access_tier']<=4,'Bad tier'
  assert n['access'] in ['excerpt','paid preview','hub','profile','primary'],'Bad access'
  assert set(n['reliability'])=={'source','information'},'Reliability axes required'
 for p in list((root/'claims').glob('*.json'))+essays:
  assert not any(c in p.read_text() for c in ['\u2014','\u2013']),'Forbidden dash'
 for p in essays:
  f,b=parse(p);assert f.get('public_ready') is True,'Private/unapproved draft';ids=f['source_nodes'];cs=f['synthesis_claims'];a=f['application_receipt']
  assert ids and len(ids)==len(set(ids)) and all(x in nodes for x in ids),'Invalid sources'
  assert cs and len({c['id'] for c in cs})==len(cs),'Invalid claims'
  assert a['summary'] and a['body_sha256']==hashlib.sha256(b.encode()).hexdigest(),'Stale application receipt'
  binds=a['bindings'];assert {x['claim_id'] for x in binds}=={c['id'] for c in cs},'Missing application binding'
  for c in cs:
   assert c.get('text') and c['status'] in ['reported','proposed','synthesized','ungrounded'],'Invalid claim status'
   assert c['cites'] and all(x in ids for x in c['cites']),'Unresolved citation'
   if c['status']=='synthesized':assert all(nodes[x]['access_tier']>=3 and nodes[x]['status']=='available' for x in c['cites']),'UNGROUNDED or withdrawn'
  for x in binds:
   assert x['verdict'] in ['applied','unapplied'],'Invalid verdict'
   assert '{#'+x['location']+'}' in b,'Missing target location'
   assert x['verdict']=='applied','UNAPPLIED'
 return {'essays':len(essays),'nodes':len(nodes),'semanticTruthVerified':False}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--root',default='.');args=ap.parse_args()
 try:print(json.dumps(verify(Path(args.root))))
 except Exception as e:print('FAIL:',str(e));raise SystemExit(1)
