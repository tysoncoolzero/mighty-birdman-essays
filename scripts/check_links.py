"""Read-only public source transport check. 404/410 fail; access blocks warn."""
import json,sys,urllib.request,urllib.error,concurrent.futures
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def classify(code):return 'dead' if code in (404,410) else 'reachable' if isinstance(code,int) and 200<=code<300 else 'warning'
def one(url):
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'MightyBirdmanLinkCheck/1.0'})
  with urllib.request.urlopen(req,timeout=6) as r:code=r.status
 except urllib.error.HTTPError as e:code=e.code
 except Exception:code='transport-unverified'
 return {'url':url,'status':code,'classification':classify(code)}
if __name__=='__main__':
 urls=sorted({json.loads(p.read_text())['url'] for p in (R/'claims').glob('*.json') if json.loads(p.read_text())['url'].startswith('http')})
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:rows=list(pool.map(one,urls))
 report={'links':rows,'dead':sum(x['classification']=='dead' for x in rows),'warnings':sum(x['classification']=='warning' for x in rows),'reachable':sum(x['classification']=='reachable' for x in rows)}
 (R/'link-report.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='links'}));sys.exit(1 if report['dead'] else 0)
