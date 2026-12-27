"""Render one public, source-attributed arithmetic example. No model calls."""
from pathlib import Path
import json,hashlib
from decimal import Decimal

def build(root):
 a=root/'assets';d=json.loads((a/'meter-example.json').read_text());t=d['input_tokens'];u=d['weekly_allowance_used_percent']
 assert hashlib.sha256((a/d['source']).read_bytes()).hexdigest()==d['source_sha256'],'Source edition changed'
 assert t['cached']+t['fresh']==t['total'],'Input components do not reconcile'
 cached=Decimal(t['cached'])/Decimal(t['total'])*100;fresh=100-cached;delta=u['after']-u['before']
 width=Decimal(720);cw=width*cached/100
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 530" role="img" aria-labelledby="title desc">
<title id="title">Different measures, one reported window</title><desc id="desc">Input tokens: {cached:.2f}% cached and {fresh:.2f}% fresh. Weekly allowance used: {u['before']}% before and {u['after']}% after, a {delta} percentage-point change. Transcribed from the published essay, not a new audit.</desc>
<rect width="880" height="530" fill="#fffdf7" rx="12"/><g font-family="sans-serif" fill="#203b3d">
<text x="40" y="48" font-size="26" font-weight="bold">Different measures. One reported window.</text>
<text x="40" y="82" font-size="16">December 27, 2026 | Figures reported in the published essay</text>
<text x="40" y="128" font-size="20">Input tokens: composition of the reported total</text>
<rect x="40" y="150" width="720" height="38" fill="#bd6742"/><rect x="40" y="150" width="{cw:.3f}" height="38" fill="#126b70"/>
<text x="40" y="216" font-size="18">Cached: {cached:.2f}%</text><text x="550" y="216" font-size="18">Fresh: {fresh:.2f}%</text>
<text x="40" y="273" font-size="20">Weekly allowance used: separate account measurement</text>
<text x="40" y="310" font-size="17">Before</text><rect x="120" y="291" width="{u['before']*6}" height="28" fill="#126b70"/><text x="{130+u['before']*6}" y="311" font-size="18">{u['before']}%</text>
<text x="40" y="354" font-size="17">After</text><rect x="120" y="335" width="{u['after']*6}" height="28" fill="#bd6742"/><text x="{130+u['after']*6}" y="355" font-size="18">{u['after']}%</text>
<text x="40" y="405" font-size="22" font-weight="bold">Change: +{delta} percentage points</text>
<text x="40" y="451" font-size="16">These scales do not convert tokens into charges or establish cause.</text>
<text x="40" y="478" font-size="16">Source: When the Meter Keeps Running, opening pages.</text>
<text x="40" y="505" font-size="16">Arithmetic reproduced here; original telemetry not re-audited.</text>
</g></svg>'''
 (a/'meter-example.svg').write_text(svg)
 return {'cached_percent':str(cached.quantize(Decimal('.01'))),'fresh_percent':str(fresh.quantize(Decimal('.01'))),'allowance_percentage_points':delta,'source_hash_checked':True}
if __name__=='__main__':print(json.dumps(build(Path(__file__).resolve().parents[1])))
