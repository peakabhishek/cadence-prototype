import asyncio, json, os, io
from lib import *; from render import R; from cc import components
from PIL import Image
import numpy as np
K="kit"
for d in ("logo/svg","logo/png","icons","social","legibility","src"): os.makedirs(f"{K}/{d}",exist_ok=True)
MV={"light":(LEAF_DEEP,TERRA),"dark":(ON_LEAF,SUN),"mono-leaf":(LEAF_DEEP,None),"mono-white":("#FFFFFF",None),"mono-black":("#000000",None)}
WV={"light":LEAF_DEEP,"dark":ON_LEAF,"mono-leaf":LEAF_DEEP,"mono-white":"#FFFFFF","mono-black":"#000000"}
def w(path,s): open(f"{K}/{path}","w").write(s)
def tile(small=False, rounded=0, k=0.62, bg=LEAF):
    """App-icon tile: leaf square, cream peak, sun. Mark centred and scaled by k."""
    cx,cy=(50,48.25) if small else (50,50.5)
    inner=(mark_small if small else mark_full)(ON_LEAF,SUN,"t")
    return svg(f'<rect width="100" height="100" rx="{rounded}" fill="{bg}"/><g transform="translate(50 50) scale({k}) translate({-cx} {-cy})">{inner}</g>',title="PeakRoutine app icon")
async def main():
    async with R() as r:
        # --- SVG ---
        for v,(pk,sn) in MV.items():
            w(f"logo/svg/mark-{v}.svg",mark_svg(pk,sn)); w(f"logo/svg/mark-small-{v}.svg",mark_svg(pk,sn,small=True))
        for v,c in WV.items():
            s,_=wordmark_svg(c); w(f"logo/svg/wordmark-{v}.svg",s)
            pk,sn=MV[v]; s,_=lockup_svg(pk,c,sn); w(f"logo/svg/lockup-{v}.svg",s)
        # --- PNG: mark at 16/32/180/512/1024 (16 and 32 use the small-size mark, see legibility/) ---
        for v,(pk,sn) in MV.items():
            for s in (16,32,180,512,1024):
                im=await r.svg(mark_svg(pk,sn,small=s<=32),s,s); im.save(f"{K}/logo/png/mark-{v}-{s}.png")
        # wordmark + lockup PNGs by width (16 and 32 px wide would be unreadable: below minimum size)
        for v,c in WV.items():
            s,(ww,hh)=wordmark_svg(c); pk,sn=MV[v]; s2,(lw,lh)=lockup_svg(pk,c,sn)
            for W in (180,512,1024):
                im=await r.svg(s,W,round(W*hh/ww)); im.save(f"{K}/logo/png/wordmark-{v}-{W}w.png")
                im=await r.svg(s2,W,round(W*lh/lw)); im.save(f"{K}/logo/png/lockup-{v}-{W}w.png")
        # --- icons ---
        w("icons/app-icon.svg",tile()); w("icons/favicon.svg",tile(small=True,rounded=22,k=0.7))
        for s in (180,): (await r.svg(tile(),s,s,bg=LEAF)).convert("RGB").save(f"{K}/icons/apple-touch-icon.png")
        for s in (192,512,1024): (await r.svg(tile(),s,s,bg=LEAF)).convert("RGB").save(f"{K}/icons/app-icon-{s}.png")
        (await r.svg(tile(k=0.5),512,512,bg=LEAF)).convert("RGB").save(f"{K}/icons/icon-maskable-512.png")
        ico=[await r.svg(tile(small=True,rounded=22,k=0.7),s,s) for s in (16,32,48)]
        ico[2].save(f"{K}/icons/favicon.ico",format="ICO",sizes=[(16,16),(32,32),(48,48)],append_images=ico[:2])
        for s in (16,32): (ico[0] if s==16 else ico[1]).save(f"{K}/icons/favicon-{s}.png")
        # --- OG / social 1200x630 ---
        lk,(lw,lh)=lockup_svg(ON_LEAF,ON_LEAF,SUN); lk=lk.replace('<svg ','<svg width="760" ',1)
        html=f"""<body style="margin:0;width:1200px;height:630px;background:{LEAF_DEEP};position:relative;font-family:'Geist Mono'">
<div style="position:absolute;left:72px;top:60px;right:72px;display:flex;justify-content:space-between;color:{LEAF_WASH};font-size:18px;letter-spacing:.14em;font-weight:500"><span>PEAKROUTINE</span><span>PEAKROUTINEHEALTH.IN</span></div>
<div style="position:absolute;left:72px;top:0;bottom:0;display:flex;align-items:center">{lk}</div></body>"""
        await r.html(html,1200,630,1,path=f"{K}/social/og-1200x630.png")
        # --- 16px legibility test sheet + metrics ---
        metrics={}
        for name,small in (("full",False),("small",True)):
            res={}
            for s in (16,32):
                im=await r.svg(mark_svg("#000000",None,small),s,s,bg="#fff"); a=1-np.array(im.convert("L"))/255.0
                ar=components(a>0.5); res[f"{s}px"]={"shapes":len(ar),"areas_px":ar}
            metrics[name]=res
        json.dump(metrics,open(f"{K}/legibility/metrics.json","w"),indent=1)
        # picture: real-size renders plus 8x nearest-neighbour zoom, light + dark
        rows=[("FULL MARK",False),("SMALL-SIZE MARK",True)]
        cell=8*32+16; W=40+4*cell+ 3*40; H=60+len(rows)*(cell+64)+ 40
        sheet=Image.new("RGB",(1000,60+2*(256+92)+10),"#F7F0E6")
        import PIL.ImageDraw as D, PIL.ImageFont as F
        d=D.Draw(sheet); mono=F.truetype("/usr/share/fonts/truetype/sand-box/google/Geist Mono/GeistMono-VariableFont_wght.ttf",15)
        d.text((24,18),"16 PX LEGIBILITY TEST: mark at 16 and 32 px (real size, then zoomed 8x) on light and dark",font=mono,fill=MUTED)
        y=60
        for lab,small in rows:
            x=24; d.text((x,y),lab+(" (used at 16 and 32 px)" if small else " (used from 40 px up)"),font=mono,fill=TEXT); y0=y+26
            for bgn,bg,pk,sn in (("light",SURFACE,LEAF_DEEP,TERRA),("dark",LEAF_DEEP,ON_LEAF,SUN)):
                for s in (16,32):
                    im=(await r.svg(mark_svg(pk,sn,small),s,s,bg=bg)).convert("RGB")
                    sheet.paste(im,(x,y0)); sheet.paste(im.resize((s*8,s*8),Image.NEAREST),(x+40,y0))
                    d.text((x,y0+s*8+8),f"{bgn} {s}px",font=mono,fill=MUTED); x+=40+s*8+36
            y+=256+92
        sheet.save(f"{K}/legibility/legibility-16px.png")
        print(json.dumps(metrics))
if __name__=='__main__': asyncio.run(main())
