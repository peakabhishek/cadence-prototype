import asyncio
from lib import *; from render import R; from tokens import cr, C
K="kit"
GF="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..900&family=Source+Sans+3:wght@400;600&family=Geist+Mono:wght@500&display=swap"
def lk(pk,wd,sn,width):
    s,(w,h)=lockup_svg(pk,wd,sn); return s.replace('<svg ',f'<svg width="{width}" height="{width*h/w:.1f}" ',1), width*h/w
def mk(pk,sn,px,small=False): return mark_svg(pk,sn,small).replace('<svg ',f'<svg width="{px}" height="{px}" ',1)
def wm(c,width):
    s,(w,h)=wordmark_svg(c); return s.replace('<svg ',f'<svg width="{width}" height="{width*h/w:.1f}" ',1)
def pairs():
    P=[("leaf-deep","plaster",LEAF_DEEP,BG),("on-leaf","leaf-deep",ON_LEAF,LEAF_DEEP),("on-leaf","leaf",ON_LEAF,LEAF),("leaf-deep","sun",LEAF_DEEP,SUN),("text","plaster",TEXT,BG),("leaf","surface",LEAF,SURFACE)]
    return P
def page():
    # clear space
    cw=300; lksvg,lkh=lk(LEAF_DEEP,LEAF_DEEP,TERRA,cw); x=0.34*lkh   # x = sun diameter = 34% of mark height
    h2=x/2
    dots=''.join(f'<div style="position:absolute;{pos};width:{x:.1f}px;height:{x:.1f}px;border-radius:50%;background:{SUN};opacity:.9"></div>' for pos in (f'left:0;top:50%;margin-top:-{h2:.1f}px',f'right:0;top:50%;margin-top:-{h2:.1f}px',f'top:0;left:50%;margin-left:-{h2:.1f}px',f'bottom:0;left:50%;margin-left:-{h2:.1f}px'))
    clear=f'''<div style="position:relative;display:inline-block;padding:{x:.1f}px;border:1.5px dashed {TERRA};border-radius:4px;background:{SURFACE}">
      <div style="line-height:0;outline:1px solid {LINE}">{lksvg}</div>
      {dots}
    </div>'''
    # don'ts
    def tile(inner,cap,bg=SURFACE):
        return f'<div class="dont"><div class="dt" style="background:{bg}">{inner}<span class="x">✕</span></div><div class="dc">{cap}</div></div>'
    L=lambda pk,wd,sn,wid=190: lk(pk,wd,sn,wid)[0]
    s_,(sw,sh)=lockup_svg(LEAF_DEEP,LEAF_DEEP,TERRA)
    stretched=s_.replace('<svg ','<svg width="190" height="%.1f" preserveAspectRatio="none" '%(190/sw*sh*1.7),1)
    donts="".join([
      tile(L("#2F6FDE","#2F6FDE","#D6336C"),"Don't recolour the logo"),
      tile(stretched,"Don't stretch or squash it"),
      tile(f'<div style="transform:rotate(-14deg);line-height:0">{L(LEAF_DEEP,LEAF_DEEP,TERRA)}</div>',"Don't rotate it"),
      tile(f'<div style="filter:drop-shadow(5px 6px 3px rgba(0,0,0,.45));line-height:0">{L(LEAF_DEEP,LEAF_DEEP,TERRA)}</div>',"Don't add shadows or effects"),
      tile(L(LEAF_DEEP,LEAF_DEEP,TERRA),"Don't put dark logo on a dark colour",bg=LEAF),
      tile(f'<div style="display:flex;align-items:center;gap:6px;line-height:0">{mk(LEAF_DEEP,TERRA,30)}<span style="font:700 21px/1 \'Space Grotesk\';color:{LEAF_DEEP};letter-spacing:-.04em">PeakRoutine</span></div>',"Don't retype the name in another font"),
    ])
    pp=""
    for a,b,fa,fb in pairs():
        pp+=f'<div class="pair" style="background:{fb};color:{fa};box-shadow:inset 0 0 0 1px rgba(0,0,0,.07)"><div class="aa">Aa PeakRoutine</div><div class="pm">{a.upper()} on {b.upper()}<br>{cr(fa,fb):.2f}:1 · AA pass</div></div>'
    bar=lambda w,h=8,c=LINE:f'<div style="height:{h}px;width:{w}%;background:{c};border-radius:4px;margin-bottom:9px"></div>'
    sigl,_=lk(LEAF_DEEP,LEAF_DEEP,TERRA,170)
    sig=f'''<div style="background:#fff;border:1px solid {LINE};border-radius:12px;padding:20px 22px;font-family:'Source Sans 3';font-size:14px;color:{TEXT}">
      <div style="color:{MUTED};margin-bottom:12px">Best regards,</div>
      <div style="font-weight:600;font-size:16px">Name Surname</div><div style="color:{MUTED};margin-bottom:12px">Role, PeakRoutine</div>
      <div style="border-top:2px solid {LEAF};width:170px;margin-bottom:12px"></div>
      <div style="line-height:0;margin-bottom:10px">{sigl}</div>
      <div style="color:{MUTED}">name@peakroutinehealth.in<br><span style="color:{LEAF}">peakroutinehealth.in</span></div></div>'''
    lhl,_=lk(LEAF_DEEP,LEAF_DEEP,TERRA,150)
    lh=f'''<div style="background:{SURFACE};border:1px solid {LINE};border-radius:6px;width:300px;height:400px;padding:26px 26px 20px;position:relative;box-shadow:0 8px 24px -12px rgba(92,61,46,.25)">
      <div style="line-height:0;margin-bottom:12px">{lhl}</div><div style="border-top:1.5px solid {LEAF};margin-bottom:26px"></div>
      <div style="font:500 9px 'Geist Mono';letter-spacing:.12em;color:{MUTED};margin-bottom:18px">4 DECEMBER 2026</div>
      {bar(46,9,'#D9CDBA')}{bar(30,7)}<div style="height:12px"></div>{bar(100)}{bar(96)}{bar(100)}{bar(88)}{bar(60)}<div style="height:10px"></div>{bar(100)}{bar(92)}{bar(98)}{bar(40)}
      <div style="position:absolute;left:26px;right:26px;bottom:18px;border-top:1px solid {LINE};padding-top:8px;display:flex;justify-content:space-between;font:500 8px 'Geist Mono';letter-spacing:.12em;color:{MUTED}"><span>[ADDRESS LINE]</span><span>PEAKROUTINEHEALTH.IN</span></div></div>'''
    hero,_=lk(ON_LEAF,ON_LEAF,SUN,430)
    ms=mk(LEAF_DEEP,TERRA,16,True); m40=mk(LEAF_DEEP,TERRA,40); wmk=wm(LEAF_DEEP,96); lk120,_=lk(LEAF_DEEP,LEAF_DEEP,TERRA,120)
    return f'''<!doctype html><html><head><meta charset="utf-8"><title>PeakRoutine brand usage sheet</title>
<!-- Fonts: installed locally for the render. On the web load: {GF} -->
<style>
*{{box-sizing:border-box;margin:0}} body{{width:1240px;height:1754px;background:{BG};font-family:'Source Sans 3';color:{TEXT};padding:48px 52px;display:flex;flex-direction:column;gap:22px}}
.mono{{font-family:'Geist Mono';font-weight:500;font-size:12px;letter-spacing:.14em;text-transform:uppercase}}
.hero{{background:{LEAF_DEEP};border-radius:18px;padding:22px 30px 26px;color:{LEAF_WASH};height:196px;display:flex;flex-direction:column}}
.hero .row{{display:flex;justify-content:space-between}} .hero .main{{flex:1;display:flex;align-items:center}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.card{{background:{SURFACE};border:1px solid {LINE};border-radius:16px;padding:20px 22px}}
h2{{font:600 22px/1.1 'Fraunces';color:{LEAF_DEEP};margin:8px 0 12px}} .n{{color:{MUTED}}}
p,li{{font-size:14.5px;line-height:1.45}} .m{{color:{MUTED}}}
.dgrid{{display:grid;grid-template-columns:repeat(6,1fr);gap:14px}}
.dt{{position:relative;height:104px;border-radius:12px;display:flex;align-items:center;justify-content:center;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}}
.x{{position:absolute;top:7px;right:7px;width:22px;height:22px;border-radius:50%;background:#74492B;color:#fff;font-size:12px;display:grid;place-items:center}}
.dc{{font-size:13px;margin-top:8px;line-height:1.3}} .dont{{min-width:0}} .dont svg{{max-width:150px}}
.pairs{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}} .pair{{border-radius:12px;padding:12px 14px;height:104px;display:flex;flex-direction:column;justify-content:space-between}}
.aa{{font:600 17px/1.1 'Fraunces';white-space:nowrap}} .pm{{font:500 9.5px/1.5 'Geist Mono';letter-spacing:.04em}}
code{{font:500 11px/1.4 'Geist Mono';background:{LEAF_WASH};color:{LEAF_DEEP};padding:2px 5px;border-radius:5px;word-break:break-all}}
</style></head><body>
<div class="hero"><div class="row mono"><span>BRAND USAGE SHEET</span><span>WINDOWSILL · V1 · 4 DEC 2026</span></div><div class="main">{hero}</div></div>
<div class="grid">
 <div class="card"><div class="mono n">01</div><h2>Clear space</h2><div style="display:flex;justify-content:center;margin:14px 0">{clear}</div><p class="m">Keep a margin of one sun-width (x = 34% of the mark's height) on all four sides. Nothing else enters it: no text, edges or other logos.</p></div>
 <div class="card"><div class="mono n">02</div><h2>Minimum size</h2>
  <div style="display:flex;gap:26px;align-items:flex-end;margin:12px 0 10px;background:{BG};border-radius:10px;padding:18px 20px;border:1px solid {LINE}">
   <div style="text-align:center"><div style="height:44px;display:flex;align-items:flex-end;justify-content:center">{ms}</div><div class="mono m" style="font-size:10px;margin-top:8px">MARK 16 PX<br>SMALL CUT</div></div>
   <div style="text-align:center"><div style="height:44px;display:flex;align-items:flex-end;justify-content:center">{m40}</div><div class="mono m" style="font-size:10px;margin-top:8px">MARK 40 PX<br>FULL CUT</div></div>
   <div style="text-align:center"><div style="height:44px;display:flex;align-items:flex-end;justify-content:center">{wmk}</div><div class="mono m" style="font-size:10px;margin-top:8px">NAME 96 PX</div></div>
   <div style="text-align:center"><div style="height:44px;display:flex;align-items:flex-end;justify-content:center">{lk120}</div><div class="mono m" style="font-size:10px;margin-top:8px">LOGO 120 PX</div></div></div>
  <p class="m">Shown at real size. Mark: 16 px minimum; below 40 px use the small-size cut (<code>mark-small-*.svg</code>), which has a wider sun gap. Name alone: 96 px wide. Mark + name: 120 px wide. In print: 25 mm for the name, 30 mm for the logo.</p></div>
</div>
<div class="card"><div class="mono n">03</div><h2>What not to do</h2><div class="dgrid">{donts}</div></div>
<div class="grid">
 <div class="card"><div class="mono n">04</div><h2>Colour pairings</h2><div class="pairs">{pp}</div>
  <p class="m" style="margin-top:12px">Light logo (leaf-deep + terracotta sun) on plaster, surface or sun. Reversed logo (on-leaf + sun) on leaf-deep or leaf. One-colour logos in leaf-deep, white or black. <b>Sun #F6D9A8 and terracotta #C45C2A are decoration only, never text</b> (1.2:1 and 3.78:1 on plaster).</p></div>
 <div class="card"><div class="mono n">05</div><h2>Type pairing</h2>
  <div style="font:600 34px/1.05 'Fraunces';color:{LEAF_DEEP}">Fraunces 600</div><div class="m" style="margin:2px 0 10px;font-size:13.5px">Headlines and the name. The logo is outlined, so never set it live.</div>
  <div style="font:600 20px/1.2 'Source Sans 3'">Source Sans 3 <span style="font-weight:400">400 / 600</span></div><div class="m" style="margin:2px 0 10px;font-size:13.5px">Body, UI, forms (the same UI font as Cadence).</div>
  <div style="font:500 14px/1.2 'Geist Mono';letter-spacing:.14em">GEIST MONO 500</div><div class="m" style="margin:2px 0 10px;font-size:13.5px">Small uppercase labels, as on the brand cards.</div>
  <p style="font-size:13px"><b>Google Fonts:</b> <code>{GF}</code></p>
  <p style="font-size:13px;margin-top:6px"><b>Licence:</b> all three are SIL Open Font License 1.1: free for commercial use, embedding and self-hosting. The fonts can't be sold on their own.</p></div>
</div>
<div class="grid" style="grid-template-columns:1fr auto;align-items:start">
 <div class="card"><div class="mono n">06</div><h2>Email signature</h2>{sig}<p class="m" style="margin-top:10px">Name and role are placeholders. Logo PNG is 2x (<code>lockup-light-512w.png</code> shown at 170 px wide).</p></div>
 <div class="card"><div class="mono n">07</div><h2>Letterhead</h2>{lh}</div>
</div>
<div class="mono m" style="font-size:11px;margin-top:auto">Company brand only. Cadence and Peak Nutrition keep their own app identity. Approved 4 Dec 2026, Abhishek, via Friday.</div>
</body></html>'''
async def main():
    h=page(); open(f"{K}/src/usage-sheet.html","w").write(h)
    async with R() as r: await r.html(h,1240,1754,2,path=f"{K}/usage/usage-sheet.png")
import os; os.makedirs(f"{K}/usage",exist_ok=True)
asyncio.run(main())
