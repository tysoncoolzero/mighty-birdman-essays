import tempfile,shutil,json,hashlib
from pathlib import Path
from verify_essay import verify,parse
from check_links import classify
from privacy_sweep import scan
R=Path(__file__).resolve().parents[1]
assert classify(404)=='dead' and classify(410)=='dead'
assert all(classify(x)=='warning' for x in [403,429,'timeout',500])
assert classify(200)=='reachable'
count=0
for case in ['valid','missing-status','low-tier','stale-body','unknown-cite','missing-location','withdrawn','unapplied']:
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp)
  for d in ['claims','essays']:shutil.copytree(R/d,p/d)
  essay=p/'essays/editorial-policy.qmd';f,b=parse(essay)
  if case=='missing-status':del f['synthesis_claims'][0]['status']
  if case=='low-tier':
   q=p/'claims/publication-charter.json';n=json.loads(q.read_text());n['access_tier']=1;q.write_text(json.dumps(n))
  if case=='stale-body':b+='\nChanged.'
  if case=='unknown-cite':f['synthesis_claims'][0]['cites']=['missing']
  if case=='missing-location':f['application_receipt']['bindings'][0]['location']='missing'
  if case=='withdrawn':
   q=p/'claims/publication-charter.json';n=json.loads(q.read_text());n['status']='withdrawn';q.write_text(json.dumps(n))
  if case=='unapplied':f['application_receipt']['bindings'][0]['verdict']='unapplied'
  essay.write_text('---\n'+json.dumps(f)+'\n---\n'+b)
  failed=False
  try:verify(p)
  except Exception:failed=True
  assert failed==(case!='valid'),case
  count+=1
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp);(p/'sample.txt').write_text('/'+'Users'+'/example/private');assert scan(p)
print('PASS:',count,'contract cases; status-classification and privacy refusal checks')
