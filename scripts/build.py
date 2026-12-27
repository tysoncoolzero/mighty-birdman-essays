"""Dependency-free static renderer for this publication's deliberately small subset."""
from pathlib import Path
import html,json,re,shutil
from verify_essay import verify,parse
from build_analysis import build as build_analysis
R=Path(__file__).resolve().parents[1];O=R/'_site';verify(R);O.mkdir(exist_ok=True);build_analysis(R)
CSS='''body{margin:0;background:#f4f1e9;color:#203b3d;font:18px/1.65 Georgia,serif}main{max-width:1100px;margin:auto;padding:45px 28px}nav,a{color:#126b70}nav{font:15px system-ui;display:flex;gap:24px;flex-wrap:wrap}h1{font-size:clamp(38px,6vw,68px);line-height:1.08;max-width:900px}h2{font-size:29px}.eyebrow,.tag{font:12px system-ui;letter-spacing:.06em;text-transform:uppercase}.hero{padding:45px 0;border-bottom:2px solid #bd6742}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:18px}.card{background:white;padding:23px;border-top:4px solid #bd6742}.tag{color:#76563f}.lede{max-width:760px;font-size:24px}article{max-width:790px}footer{margin-top:45px;font:14px system-ui;border-top:1px solid #bbb;padding-top:20px}img{max-width:100%}small{font:14px system-ui}.wheel{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}.wheel a{background:#203b3d;color:white;padding:14px;text-decoration:none}'''
def page(title,body):return '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+html.escape(title)+'</title><style>'+CSS+'</style><main><nav><a href="index.html">Mighty Birdman</a><a href="portfolio.html">Portfolio</a><a href="philosophy.html">Philosophy</a><a href="evidence-notebook.html">Analysis</a><a href="sources.html">Sources</a><a href="open-edges.html">Open edges</a><a href="changelog.html">Corrections</a></nav>'+body+'<footer>Living essays, not monuments. <a href="https://github.com/tysoncoolzero/mighty-birdman-essays/commits/main/">Public revision history</a> | <a href="https://github.com/tysoncoolzero/mighty-birdman-essays/discussions">Reader corrections</a></footer></main></html>'
def md(t):
 out=[]
 for chunk in t.strip().split('\n\n'):
  if chunk.startswith('#'):
   first=chunk.splitlines()[0];level=min(len(first)-len(first.lstrip('#')),3);text=first.lstrip('# ');m=re.search(r'\{#([a-z0-9-]+)\}',text);attr=' id="'+m.group(1)+'"' if m else '';text=re.sub(r'\{#[^}]+\}','',text);out.append(f'<h{level}{attr}>'+html.escape(text)+f'</h{level}>')
  else:
   text=html.escape(chunk).replace('\n','<br>')
   text=re.sub(r'!\[([^]]*)\]\(([^)]+)\)',r'<img src="\2" alt="\1" loading="lazy">',text)
   text=re.sub(r'\[([^]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',text)
   out.append('<p>'+text+'</p>')
 return ''.join(out)
(O/'index.html').write_text(page('Mighty Birdman: Living Essays','<section class="hero"><span class="eyebrow">Evidence / interpretation / correction</span><h1>Living essays,<br>not monuments.</h1><p class="lede">An openly AI-assisted news and essay publication. Beautiful work that can change its mind. Follow the sources, inspect the open questions, and see what a correction changes.</p></section><p class="lede"><a href="portfolio.html">Explore the portfolio</a> / <a href="philosophy.html">Why we make this work</a></p><h2>Opening investigation</h2><section class="card"><span class="tag">AI-assisted reporting / illustrated PDF</span><h2><a href="when-the-meter-keeps-running.html">When the Meter Keeps Running</a></h2><p>Token amplification, continuity failures and the cost of recovering work. Read the original illustrated edition, then follow its sources and open questions.</p><a href="assets/when-the-meter-keeps-running.pdf">Open the PDF</a></section><h2>Inside the publication</h2><div class="grid"><section class="card"><span class="tag">Editorial policy</span><h2><a href="editorial-policy.html">A publication that can change its mind</a></h2><p>How evidence and visible correction belong together.</p></section><section class="card"><span class="tag">Source material</span><h2><a href="sources.html">Two wheels, distinct questions</a></h2><p>Explore investigative lenses and architectural connections without mistaking a directory for proof.</p></section><section class="card"><span class="tag">Open gaps</span><h2><a href="open-edges.html">What remains unresolved</a></h2><p>Access limits, semantic review and unpublished work stay visible.</p></section></div>'))
for p in (R/'essays').glob('*.qmd'):
 f,b=parse(p);(O/(p.stem+'.html')).write_text(page(f['title'],'<article>'+md(b)+'</article>'))
for n,out in [('OPEN_EDGES.md','open-edges.html'),('CHANGELOG.md','changelog.html')]: (O/out).write_text(page(n,md((R/n).read_text())))
nodes=[json.loads(p.read_text()) for p in sorted((R/'claims').glob('*.json')) if p.stem!='publication-charter'];groups={}
for n in nodes:groups.setdefault((n['wheel'],n['spoke']),[]).append(n)
body='<h1>The source-material wheel</h1><p class="lede">Primary reading, excerpts and open gaps are different kinds of footing.</p><p>No external node in this initial map is promoted to full-primary evidence. Author identities do not establish independent origins. Select a spoke below.</p><div class="wheel">'
for i,((w,s),ns) in enumerate(groups.items()):body+=f'<a href="#spoke-{i}">'+html.escape(s)+'</a>'
body+='</div>'
for i,((w,s),ns) in enumerate(groups.items()):
 body+=f'<h2 id="spoke-{i}">'+html.escape(w+' / '+s)+'</h2><div class="grid">'
 for n in ns:
  bridge='';
  if n['bridge']:bridge='<p>Bridge: '+html.escape(n['bridge']['spoke']+' / '+n['bridge']['purpose'])+'</p>'
  body+='<section class="card"><span class="tag">'+html.escape(n['access'])+' | tier '+str(n['access_tier'])+'</span><h3><a href="'+html.escape(n['url'],quote=True)+'">'+html.escape(n['origin_author'])+'</a></h3>'+bridge+'<small>'+html.escape(n['notes'])+'</small><p><small>Reliability: unknown. Independence: not established.</small></p></section>'
 body+='</div>'
(O/'sources.html').write_text(page('Source-material wheel',body));(O/'.nojekyll').write_text('');print('Built '+str(len(list(O.glob('*.html'))))+' static HTML pages; no scripts or remote assets.')

shutil.copytree(R/'assets',O/'assets',dirs_exist_ok=True)
