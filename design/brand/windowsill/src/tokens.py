"""Single source for tokens.css, tokens.json, contrast.md/json and the Cadence-match table."""
import json
from lib import *
# (group, key, css-name, value, cadence token it equals or None, usage note)
COLOR=[
 ("primary","leaf","--pr-leaf",LEAF,"--leaf","Primary actions, links, brand green"),
 ("primary","leaf-deep","--pr-leaf-deep",LEAF_DEEP,"--leaf-deep","Hero colour, wordmark on light, headlines"),
 ("primary","leaf-wash","--pr-leaf-wash",LEAF_WASH,"--leaf-wash","Selected rows, soft green panels"),
 ("primary","on-leaf","--pr-on-leaf",ON_LEAF,"--on-leaf","Text and mark on leaf or leaf-deep"),
 ("accent","sun","--pr-sun",SUN,"--sun","DECORATIVE ONLY: sun in the mark, glows. Never text"),
 ("accent","terracotta","--pr-terracotta",TERRA,"--terracotta","DECORATIVE ONLY: sun in the light mark, pots. Never text"),
 ("neutral","bg","--pr-bg",BG,"--bg","Page background (plaster)"),
 ("neutral","surface","--pr-surface",SURFACE,"--surface","Cards, panels, letterhead paper"),
 ("neutral","text","--pr-text",TEXT,"--text","Body text"),
 ("neutral","text-muted","--pr-text-muted",MUTED,"--text-muted","Captions, labels, secondary text"),
 ("neutral","line","--pr-line",LINE,"--line","Hairlines (decorative, not text)"),
 ("neutral","track","--pr-track","#EFE4D5","--track","Tracks, chips, empty wells"),
 ("semantic","success","--pr-success",LEAF,"--success","Success (same as leaf)"),
 ("semantic","warning-ink","--pr-warning-ink",WITHER_INK,"--wither-ink","Warning text (Cadence calls it wither-ink)"),
 ("semantic","warning-bg","--pr-warning-bg",WITHER_BG,"--wither-bg","Warning background"),
]
FONTS=[("display","--pr-font-display",'"Fraunces", Georgia, serif',"--font-display",'Cadence: "Fraunces", Georgia, serif (identical)'),
       ("ui","--pr-font-ui",'"Source Sans 3", system-ui, sans-serif',"--font-ui","identical"),
       ("mono","--pr-font-mono",'"Geist Mono", ui-monospace, monospace',None,"Brand-only: small uppercase labels, as on the cards")]
# type scale: (key, css, px, line-height, weight, family, cadence token or None)
SCALE=[("display","--pr-fs-display",56,1.05,600,"display",None),
       ("h1","--pr-fs-h1",44,1.1,600,"display","--fs-title-laptop"),
       ("h2","--pr-fs-h2",32,1.15,600,"display","--fs-title"),
       ("h3","--pr-fs-h3",24,1.25,600,"display",None),
       ("body-lg","--pr-fs-body-lg",20,1.45,400,"ui",None),
       ("body","--pr-fs-body",17,1.45,400,"ui","--fs-body"),
       ("caption","--pr-fs-caption",13,1.4,400,"ui","--fs-caption"),
       ("label","--pr-fs-label",12,1.3,500,"mono",None)]
SPACE=[("1","--pr-s-1",4,"--s-1"),("2","--pr-s-2",8,"--s-2"),("3","--pr-s-3",12,"--s-3"),("4","--pr-s-4",16,"--s-4"),("5","--pr-s-5",24,"--s-5"),
       ("6","--pr-s-6",32,"--s-6"),("7","--pr-s-7",40,"--s-7"),("8","--pr-s-8",48,"--s-8"),("page","--pr-s-page",64,"--s-page")]
RADIUS=[("input","--pr-r-input",12,"--r-input"),("card","--pr-r-card",16,"--r-card"),("panel","--pr-r-panel",18,None),("sheet","--pr-r-sheet",24,"--r-sheet"),("pill","--pr-r-pill",999,"--r-pill")]
SHADOW=[("card","--pr-shadow-card","0 1px 0 rgba(92, 61, 46, 0.06), 0 8px 24px -12px rgba(92, 61, 46, 0.18)","--shadow-card")]
LOGO=[("mark-min-px","--pr-mark-min","16px"),("mark-small-below-px","--pr-mark-small-below","40px"),("wordmark-min-width","--pr-wordmark-min","96px"),("lockup-min-width","--pr-lockup-min","120px")]

def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
C={k:v for _,k,_,v,_,_ in COLOR}
# (label, fg token, bg token, kind) kind: text 4.5 / large 3.0 / graphic 3.0 / deco = must NOT be used for text
PAIRS=[("Body text on page","text","bg","text"),("Body text on surface","text","surface","text"),("Body text on leaf-wash","text","leaf-wash","text"),
 ("Body text on track","text","track","text"),
 ("Muted text on page","text-muted","bg","text"),("Muted text on surface","text-muted","surface","text"),("Muted text on leaf-wash","text-muted","leaf-wash","text"),("Muted text on track","text-muted","track","text"),
 ("Leaf (links, primary text) on page","leaf","bg","text"),("Leaf on surface","leaf","surface","text"),("Leaf on leaf-wash","leaf","leaf-wash","text"),
 ("Leaf-deep (wordmark, headlines) on page","leaf-deep","bg","text"),("Leaf-deep on surface","leaf-deep","surface","text"),("Leaf-deep on leaf-wash","leaf-deep","leaf-wash","text"),("Leaf-deep on sun (wordmark on sun)","leaf-deep","sun","text"),
 ("On-leaf on leaf (button text)","on-leaf","leaf","text"),("On-leaf on leaf-deep (reversed wordmark)","on-leaf","leaf-deep","text"),
 ("Warning ink on warning bg","warning-ink","warning-bg","text"),("Warning ink on page","warning-ink","bg","text"),("Warning ink on surface","warning-ink","surface","text"),
 ("Sun on leaf-deep (mark sun)","sun","leaf-deep","graphic"),("Sun on leaf (mark sun)","sun","leaf","graphic"),
 ("Terracotta on page (mark sun)","terracotta","bg","graphic"),("Terracotta on surface (mark sun)","terracotta","surface","graphic"),("Terracotta on sun (mark sun)","terracotta","sun","graphic"),
 ("On-leaf on leaf (mark)","on-leaf","leaf","graphic"),("Leaf-deep on page (mark)","leaf-deep","bg","graphic"),("Leaf-deep on sun (mark)","leaf-deep","sun","graphic"),
 ("Terracotta as TEXT on page","terracotta","bg","text"),("Sun as TEXT on page","sun","bg","text")]
def contrast_rows():
    rows=[]
    for lab,f,b,k in PAIRS:
        r=cr(C[f],C[b]); need=4.5 if k=="text" else 3.0
        rows.append(dict(label=lab,fg=f,bg=b,fg_hex=C[f],bg_hex=C[b],kind=k,ratio=round(r,2),needs=need,aa=r>=need,
                         forbidden=("TEXT" in lab)))
    return rows

def css():
    L=["/* PeakRoutine company brand tokens — Windowsill (approved 4 Dec 2026, Abhishek, via Friday).",
       "   Company brand only. Cadence and Peak Nutrition keep their own app tokens.",
       "   Every colour is copied from Cadence web/tokens.css (names in the comments). Prefix --pr- avoids clashes if a page loads both files.",
       "   Contrast for every text pair: contrast.md. Sun and terracotta are decorative only, never text.",
       "   Logo outlines use Fraunces 600 at its default optical size (opsz 9, SOFT 0), exactly as in the approved card. Use the SVG files for the logo, never live text. */",
       ":root {"]
    cur=None
    for g,k,n,v,c,note in COLOR:
        if g!=cur: L.append(f"\n  /* Colour — {g} */"); cur=g
        L.append(f"  {n}: {v};".ljust(34)+f"/* {note}; = Cadence {c} */")
    L.append("\n  /* Type — families (Google Fonts, SIL OFL 1.1) */")
    for k,n,v,c,note in FONTS: L.append(f"  {n}: {v};".ljust(34)+f"/* {note} */")
    L.append("\n  /* Type — scale (px / line-height / weight) */")
    for k,n,px,lh,w,fam,c in SCALE:
        L.append(f"  {n}: {px}px;".ljust(34)+f"/* {k}: line-height {lh}, weight {w}, {fam}"+(f"; = Cadence {c}" if c else "; brand-only")+" */")
    L.append("  --pr-lh-body: 1.45;".ljust(34)+"/* = Cadence --lh-body */")
    L.append("  --pr-label-tracking: 0.14em;".ljust(34)+"/* mono labels are uppercase with this tracking */")
    L.append("\n  /* Spacing (base 8, same as Cadence) */")
    for k,n,px,c in SPACE: L.append(f"  {n}: {px}px;".ljust(34)+f"/* = Cadence {c} */")
    L.append("\n  /* Radius */")
    for k,n,px,c in RADIUS: L.append(f"  {n}: {px}px;".ljust(34)+(f"/* = Cadence {c} */" if c else "/* brand-only: hero and surfaces panels on the brand cards */"))
    L.append("\n  /* Shadow */")
    for k,n,v,c in SHADOW: L.append(f"  {n}: {v}; /* = Cadence {c} */")
    L.append("\n  /* Logo rules */")
    for k,n,v in LOGO: L.append(f"  {n}: {v};")
    L.append("}\n")
    return "\n".join(L)

def js():
    d={"$description":"PeakRoutine company brand tokens, Windowsill, approved 4 Dec 2026. cadence = the Cadence web/tokens.css token with the same value (null = brand-only).","color":{},"font":{},"fontSize":{},"spacing":{},"radius":{},"shadow":{},"logo":{}}
    for g,k,n,v,c,note in COLOR: d["color"].setdefault(g,{})[k]={"value":v,"css":n,"cadence":c,"note":note}
    for k,n,v,c,note in FONTS: d["font"][k]={"value":v,"css":n,"cadence":c,"note":note}
    for k,n,px,lh,w,fam,c in SCALE: d["fontSize"][k]={"value":f"{px}px","lineHeight":lh,"weight":w,"family":fam,"css":n,"cadence":c}
    for k,n,px,c in SPACE: d["spacing"][k]={"value":f"{px}px","css":n,"cadence":c}
    for k,n,px,c in RADIUS: d["radius"][k]={"value":f"{px}px","css":n,"cadence":c}
    for k,n,v,c in SHADOW: d["shadow"][k]={"value":v,"css":n,"cadence":c}
    for k,n,v in LOGO: d["logo"][k]={"value":v,"css":n}
    return json.dumps(d,indent=2)+"\n"

def contrast_md():
    rows=contrast_rows(); L=["# Windowsill contrast check (WCAG 2.1 AA)\n","Text needs 4.5:1. Graphics (the mark, icons) need 3:1. Computed from the hex values with the WCAG relative-luminance formula (`src/tokens.py`).\n","| Pair | Foreground | Background | Ratio | Needs | Result |","|---|---|---|---|---|---|"]
    for r in rows:
        if r["forbidden"]: res="**Fails as text, so never used for text**" if not r["aa"] else "pass"
        else: res="Pass" if r["aa"] else "**FAIL**"
        L.append(f"| {r['label']} | `{r['fg_hex']}` ({r['fg']}) | `{r['bg_hex']}` ({r['bg']}) | {r['ratio']}:1 | {r['needs']}:1 | {res} |")
    ok=[r for r in rows if not r["forbidden"]]; L.append(f"\n**{sum(r['aa'] for r in ok)} of {len(ok)} approved pairs pass AA.** The 2 rows marked as text-use fail on purpose: they document why sun and terracotta are decorative only.\n")
    L.append("## Tokens that match Cadence\n\nAll 15 colour tokens, both font families, spacing, radius and the card shadow are copies of Cadence `web/tokens.css` values:\n")
    L.append("| Brand token | Value | Cadence token |\n|---|---|---|")
    for g,k,n,v,c,note in COLOR: L.append(f"| `{n}` | `{v}` | `{c}` |")
    L.append("\nBrand-only tokens (not in Cadence): `--pr-font-mono`, `--pr-fs-display`, `--pr-fs-h3`, `--pr-fs-body-lg`, `--pr-fs-label`, `--pr-label-tracking`, `--pr-r-panel` (18px), and the logo rules. Type sizes that equal Cadence: h1 44 (`--fs-title-laptop`), h2 32 (`--fs-title`), body 17 (`--fs-body`), caption 13 (`--fs-caption`).\n")
    return "\n".join(L)
if __name__=="__main__":
    for r in contrast_rows(): print(r["ratio"],r["needs"],r["aa"],r["label"])
