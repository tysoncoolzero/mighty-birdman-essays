"""Focused static checks, not a full accessibility audit."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json
R=Path(__file__).resolve().parents[1]
def luminance(h):
 vals=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 linear=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]
 return sum(v*w for v,w in zip(linear,[.2126,.7152,.0722]))
def contrast(a,b):
 x,y=sorted([luminance(a),luminance(b)]);return (y+.05)/(x+.05)
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set();self.images=[]
 def handle_starttag(self,t,a):
  d=dict(a)
  if d.get('id'):self.ids.add(d['id'])
  if t=='img':self.images.append(d);assert d.get('alt'),'Image missing alt text'
  for k in ['href','src']:
   if d.get(k):self.links.append(d[k])
def check():
 ratios={}
 for fg in ['#1e242b','#525b65','#2a6f7b','#9e3722']:
  for bg in ['#faf8f5','#f3efe8']:
   v=contrast(fg,bg);assert v>=4.5,(fg,bg,v);ratios[fg+' on '+bg]=round(v,2)
 assert contrast('#ffffff','#2a6f7b')>=4.5
 pages={}
 for f in (R/'_site').glob('*.html'):
  p=Page();p.feed(f.read_text());pages[f.resolve()]=p;assert 'content' in p.ids,'Skip target missing'
 count=0
 for f,p in pages.items():
  for link in p.links:
   u=urlsplit(link)
   if u.scheme or u.netloc:continue
   dst=(f.parent/unquote(u.path)).resolve() if u.path else f
   assert dst.is_relative_to((R/'_site').resolve()),'Link escapes site'
   assert dst.exists(),(f.name,link)
   if u.fragment and dst in pages:assert u.fragment in pages[dst].ids,(f.name,link)
   count+=1
 print(json.dumps({'pages':len(pages),'local_links':count,'text_contrast':ratios,'scope':'Static structure and palette only; browser reflow, keyboard and print require separate review.'}))
if __name__=='__main__':check()
