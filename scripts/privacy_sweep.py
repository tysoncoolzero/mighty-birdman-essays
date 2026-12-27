"""Heuristic pre-commit scan. Complements, never replaces, human release review."""
from pathlib import Path
import re,sys,json,hashlib
PATTERNS=[r'/(?:Users|home)/[^\s"<>]+',r'(?i)(?:sk-[a-z0-9_-]{16,}|gh[pousr]_[a-z0-9]{20,}|AKIA[A-Z0-9]{16})',r'-----BEGIN [A-Z ]*PRIVATE KEY-----',r'(?i)(?:api_key|access_token|password)\s*[:=]\s*["\x27][^"\x27]{6,}',r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}',r'(?i)https?://(?:localhost|127\.0\.0\.1|192\.168\.)',r'(?i)(?:docs\.google\.com/document/d/|drive\.google\.com/file/d/)']
def scan(root):
 errors=[]
 for p in root.rglob('*'):
  if '.git' in p.parts or '__pycache__' in p.parts or not p.is_file():continue
  if p.is_symlink():errors.append(str(p.relative_to(root))+': symlink');continue
  try:t=p.read_text()
  except UnicodeError:
   manifest=root/'assets/approved-files.json'
   approved=json.loads(manifest.read_text()).get('files',[]) if manifest.exists() else []
   ok=any(p in (root/'assets'/a['file'],root/'_site/assets'/a['file']) and hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256'] for a in approved)
   if not ok:errors.append(str(p.relative_to(root))+': binary requires separate privacy clearance')
   continue
  if any(re.search(x,t) for x in PATTERNS):errors.append(str(p.relative_to(root))+': privacy pattern')
 return errors
if __name__=='__main__':
 root=Path(__file__).resolve().parents[1];errs=scan(root);print(json.dumps({'filesFlagged':errs,'scope':'Heuristic text and binary admission sweep; not a universal guarantee'}));sys.exit(bool(errs))
