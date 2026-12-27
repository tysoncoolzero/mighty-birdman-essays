"""Dependency-free static renderer for this publication's deliberately small subset."""
from pathlib import Path
import html,json,re,shutil
from verify_essay import verify,parse
from build_analysis import build as build_analysis
R=Path(__file__).resolve().parents[1];O=R/'_site';verify(R);O.mkdir(exist_ok=True);build_analysis(R)
CSS=(R/'assets/design.css').read_text()
BASE='https://github.com/tysoncoolzero/mighty-birdman-essays'
def page(title,body):
 return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Independent AI-assisted essays, inspectable analysis and living corrections."><title>'+html.escape(title)+'</title><link rel="stylesheet" href="assets/design.css"></head><body><a class="skip" href="#content">Skip to content</a><main><header class="masthead"><div><a class="brand" href="index.html">Mighty Birdman</a><p>Researched essays &amp; living records</p></div><span class="tag">Human direction. Disclosed AI assistance.</span></header><nav aria-label="Publication"><a href="index.html">Essays</a><a href="portfolio.html">Portfolio</a><a href="philosophy.html">Philosophy</a><a href="evidence-notebook.html">Analysis</a><a href="sources.html">Sources</a><a href="open-edges.html">Open edges</a><a href="changelog.html">Corrections</a></nav><div id="content" tabindex="-1">'+body+'</div><footer>Living essays, not monuments. <a href="'+BASE+'/commits/main/">Revision history</a> | <a href="'+BASE+'/discussions">Reader corrections</a> | <a href="'+BASE+'/blob/main/CONTRIBUTING.md">Contribute evidence</a><p>AI assistance is part of the process. Source access, interpretation and accepted corrections remain distinct.</p></footer></main></body></html>'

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
HOME='<section class="lead"><figure class="lead-art"><img src="assets/continuity-loop.svg" alt="Editorial workflow diagram: question, context, tool, result and a recovery loop." width="800" height="450"><figcaption>When work loses its thread, recovery becomes part of the story.</figcaption></figure><div><span class="eyebrow">Featured investigation / December 2026</span><h1>When the Meter Keeps Running</h1><p class="lede">Repeated context, a moving allowance and the human effort of recovering work. What the recorded window shows, and what it cannot settle.</p><span class="tier-badge">AI-assisted investigation</span><span class="tier-badge">Illustrated PDF</span><div class="actions"><a class="button primary" href="when-the-meter-keeps-running.html">Explore the investigation</a><a class="button" href="assets/when-the-meter-keeps-running.pdf">Read the full PDF</a></div></div></section><p class="section-label">Living records</p><div class="grid"><section class="card"><span class="tag">Selected work</span><h2><a href="portfolio.html">The portfolio</a></h2><p>Writing, research and tools, connected to work you can inspect.</p></section><section class="card"><span class="tag">Evidence</span><h2><a href="sources.html">Source wheels</a></h2><p>Investigative perspectives, access limits and exact source records.</p></section><section class="card"><span class="tag">Methods</span><h2><a href="evidence-notebook.html">Analysis notebook</a></h2><p>Follow the figures from a published source into a reproducible calculation.</p></section><section class="card edge"><span class="tag">Unfinished questions</span><h2><a href="open-edges.html">Open edges</a></h2><p>What remains unresolved and what new evidence could change.</p></section></div><section class="boundary-box"><p><a href="philosophy.html">Our philosophy</a>: knowledge should help people act, learn and create with more understanding and control. <a href="editorial-policy.html">Our editorial policy</a> explains how corrections become part of the work.</p></section>'
(O/'index.html').write_text(page('Mighty Birdman: Living Essays',HOME))
for p in (R/'essays').glob('*.qmd'):
 f,b=parse(p)
 scope='<aside class="boundary-box"><p>This page introduces the published illustrated essay. The complete edition is available as a PDF; the companion analysis keeps its source and calculation visible.</p></aside>' if p.stem=='when-the-meter-keeps-running' else ''
 (O/(p.stem+'.html')).write_text(page(f['title'],scope+'<article>'+md(b)+'</article>'))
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
  body+='<section class="card"><span class="tier-badge">'+html.escape(n['access'])+' | tier '+str(n['access_tier'])+'</span><h3><a href="'+html.escape(n['url'],quote=True)+'">'+html.escape(n['origin_author'])+'</a></h3>'+bridge+'<small>'+html.escape(n['notes'])+'</small><p><small>Reliability: unknown. Independence: not established.</small></p><a href="claims/'+html.escape(n['id'])+'.json">Inspect source record</a></section>'
 body+='</div>'
(O/'sources.html').write_text(page('Source-material wheel',body));(O/'.nojekyll').write_text('');print('Built '+str(len(list(O.glob('*.html'))))+' static HTML pages; no scripts or remote assets.')

shutil.copytree(R/'assets',O/'assets',dirs_exist_ok=True)

shutil.copytree(R/'claims',O/'claims',dirs_exist_ok=True)
