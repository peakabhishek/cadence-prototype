import json, math, asyncio
from playwright.async_api import async_playwright

def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)

def mark_a(fg, acc, bg):
    # peak with a rising sun behind its right shoulder, knocked out by the surface colour
    return f'''<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
<circle cx="66" cy="36" r="17" fill="{acc}"/>
<path d="M12 80 L44 30 Q50 21 56 30 L88 80 Z" fill="{fg}" stroke="{bg}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"/>
<path d="M12 80 L44 30 Q50 21 56 30 L88 80 Z" fill="{fg}" stroke="{fg}" stroke-width="4" stroke-linejoin="round"/>
</svg>'''
def mark_b(fg, acc, bg):
    hs=[30,52,80,52,30]; out=[]
    for i,h in enumerate(hs):
        x=11+i*16.5; y=86-h
        out.append(f'<rect x="{x:.1f}" y="{y}" width="12" height="{h}" rx="6" fill="{acc if i==2 else fg}"/>')
    return '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">'+''.join(out)+'</svg>'
def mark_c(fg, acc, bg):
    # a two-peak range drawn as one stroke (a day's rhythm), with a dawn dot
    return f'''<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
<path d="M10 78 L33 44 L47 62 L66 30 L90 78" fill="none" stroke="{fg}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="30" cy="20" r="9" fill="{acc}"/>
</svg>'''
D = [
 dict(key="a", name="Windowsill", font="Fraunces", fvs="'SOFT' 100, 'opsz' 144" , weight=600, ls="-0.03em", size=92,
      mark=mark_a, page="#F3EFE8",
      hero="#0F3D27", hero_word="#F7F0E6", hero_label="#E6EEE3", hero_fg="#F7F0E6", hero_acc="#F6D9A8",
      panel="#FFFBF6", panel_label="#5C5146", panel_line="#E6D7C4",
      tiles=[("LEAF","#1B5E3B","#F7F0E6","#F6D9A8","#F7F0E6"),
             ("PLASTER","#F7F0E6","#0F3D27","#C45C2A","#5C5146"),
             ("SUN","#F6D9A8","#0F3D27","#C45C2A","#5A3A12")],
      palette=[("Primary · leaf","#1B5E3B"),("Hero · leaf-deep","#0F3D27"),("Accent · sun (decorative)","#F6D9A8"),("Accent · terracotta (decorative)","#C45C2A"),("Neutral · plaster","#F7F0E6"),("Neutral · surface","#FFFBF6"),("Neutral · text","#2A2118"),("Semantic · success","#1B5E3B"),("Semantic · warning","#74492B")]),
 dict(key="b", name="Haldi", font="Bricolage Grotesque", fvs="'opsz' 96, 'wdth' 85" , weight=800, ls="-0.045em", size=96,
      mark=mark_b, page="#F3EFE8",
      hero="#F2A900", hero_word="#2A1C10", hero_label="#2A1C10", hero_fg="#2A1C10", hero_acc="#1F6B45",
      panel="#FFF8EE", panel_label="#6B5640", panel_line="#EBDAC0",
      tiles=[("CREAM","#FFFFFF","#2A1C10","#1F6B45","#6B5640"),
             ("CURRY LEAF","#1F6B45","#FFF8EE","#F2A900","#FFF8EE"),
             ("MASALA","#2A1C10","#FFF8EE","#F2A900","#F2A900")],
      palette=[("Hero · turmeric","#F2A900"),("Primary · curry leaf","#1F6B45"),("Accent · saffron (decorative)","#E8890C"),("Neutral · cream","#FFF8EE"),("Neutral · masala ink","#2A1C10"),("Neutral · clay","#6B5640"),("Semantic · success","#1F6B45"),("Semantic · danger","#C2410C")]),
 dict(key="c", name="Dawn Signal", font="Space Grotesk", fvs='normal', weight=700, ls="-0.055em", size=96,
      mark=mark_c, page="#F3EFE8",
      hero="#14161C", hero_word="#F4F1EA", hero_label="#A9ADB8", hero_fg="#F4F1EA", hero_acc="#FF8A5B",
      panel="#1E212A", panel_label="#A9ADB8", panel_line="#2C303B",
      tiles=[("CARBON","#14161C","#F4F1EA","#FF8A5B","#A9ADB8"),
             ("DAWN","#FF8A5B","#14161C","#14161C","#14161C"),
             ("PAPER","#F4F1EA","#14161C","#C2410C","#4A4F5C")],
      palette=[("Hero · carbon","#14161C"),("Accent · dawn","#FF8A5B"),("Primary on light · ember","#C2410C"),("Neutral · paper","#F4F1EA"),("Neutral · slate","#A9ADB8"),("Neutral · panel","#1E212A"),("Semantic · success","#2FA36B"),("Semantic · danger","#E5484D")]),
]
DOMAIN="PEAKROUTINEHEALTH.IN"
MONO="Geist Mono"

def card(d):
    tiles="".join(f'''<div class="tile" style="background:{bg}"><div class="tm">{d["mark"](fg,acc,bg)}</div><div class="cap" style="color:{cap}">{n}</div></div>''' for n,bg,fg,acc,cap in d["tiles"])
    return f'''<div class="card" style="background:{d["page"]}">
<div class="hero" style="background:{d["hero"]}">
 <div class="row" style="color:{d["hero_label"]}"><span>BRAND SYSTEM</span><span>{DOMAIN}</span></div>
 <div class="main"><div class="word" style="color:{d["hero_word"]};font-family:'{d["font"]}';font-variation-settings:{d["fvs"]};font-weight:{d["weight"]};letter-spacing:{d["ls"]};font-size:{d["size"]}px">PeakRoutine</div>
 <div class="hm">{d["mark"](d["hero_fg"],d["hero_acc"],d["hero"])}</div></div>
</div>
<div class="surf" style="background:{d["panel"]};border:1px solid {d["panel_line"]}">
 <div class="row" style="color:{d["panel_label"]}"><span>BRANDMARK SURFACES</span><span>3 MODES</span></div>
 <div class="tiles">{tiles}</div>
</div></div>'''

CSS=f'''*{{box-sizing:border-box;margin:0}}body{{background:#F3EFE8}}
.card{{width:1024px;height:640px;padding:22px;display:flex;flex-direction:column;gap:12px}}
.hero{{border-radius:18px;height:340px;padding:24px 30px;display:flex;flex-direction:column}}
.row{{display:flex;justify-content:space-between;font-family:'{MONO}';font-size:12px;font-weight:500;letter-spacing:.14em}}
.main{{flex:1;display:flex;align-items:center;justify-content:space-between;padding:0 6px}}
.word{{line-height:1}}
.hm{{width:170px;height:170px}} .hm svg,.tm svg{{width:100%;height:100%;display:block}}
.surf{{border-radius:18px;flex:1;padding:18px 20px 20px;display:flex;flex-direction:column;gap:14px}}
.tiles{{flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}}
.tile{{border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}}
.tm{{width:96px;height:96px}} .cap{{font-family:'{MONO}';font-size:11px;font-weight:600;letter-spacing:.16em}}
'''
def page(body,w): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="width:{w}px">{body}</body></html>'

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1024,"height":640},device_scale_factor=2)
        for d in D:
            open(f'card-{d["key"]}.html','w').write(page(card(d),1024))
            await pg.set_viewport_size({"width":1024,"height":640})
            await pg.set_content(page(card(d),1024)); await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'peakroutine-brand-{d["key"]}-{d["name"].lower().replace(" ","-")}.png')
            # check fonts actually resolved
            print(d["key"], await pg.evaluate(f"document.fonts.check(\"{d['weight']} 40px '{d['font']}'\")"))
        # contact sheet
        labels=["A · WINDOWSILL — RECOMMENDED","B · HALDI","C · DAWN SIGNAL"]
        body='<div style="display:flex;gap:0;padding:28px 18px 18px;flex-direction:column"><div style="font-family:Geist Mono;font-size:13px;letter-spacing:.14em;color:#5C5146;padding:0 22px 6px">PEAKROUTINE BRAND SYSTEM · 3 DIRECTIONS · 4 DEC 2026</div><div style="display:flex">'+"".join(f'<div><div style="font-family:Geist Mono;font-size:12px;letter-spacing:.14em;color:#2A2118;padding:10px 22px 0">{l}</div>{card(d)}</div>' for l,d in zip(labels,D))+'</div></div>'
        await pg.set_viewport_size({"width":3108,"height":740})
        await pg.set_content(page(body,3108)); await pg.wait_for_timeout(400)
        await pg.screenshot(path='peakroutine-brand-contact-sheet.png',full_page=True)
        await b.close()
asyncio.run(main())

# contrast
rep={}
for d in D:
    r=[("Wordmark on hero",d["hero_word"],d["hero"]),("Mono labels on hero",d["hero_label"],d["hero"]),("Mono labels on surfaces panel",d["panel_label"],d["panel"]),("Mark on hero (graphic)",d["hero_fg"],d["hero"]),("Mark accent on hero (graphic)",d["hero_acc"],d["hero"])]
    for n,bg,fg,acc,cap in d["tiles"]:
        r.append((f"{n} caption",cap,bg)); r.append((f"{n} mark (graphic)",fg,bg)); r.append((f"{n} mark accent (graphic)",acc,bg))
    rep[d["key"]]=[(n,f,b,round(cr(f,b),2)) for n,f,b in r]
    for x in rep[d["key"]]: print(d["key"],x)
json.dump(rep,open('contrast.json','w'),indent=1)
