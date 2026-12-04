"""Windowsill brand kit: shared geometry. Free tools only (fontTools, uharfbuzz, Chrome)."""
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FRAUNCES="/usr/share/fonts/truetype/sand-box/google/Fraunces/Fraunces-VariableFont_SOFT,WONK,opsz,wght.ttf"

# ---- palette (all values copied from Cadence web/tokens.css) ----
LEAF="#1B5E3B"; LEAF_DEEP="#0F3D27"; LEAF_WASH="#E6EEE3"; ON_LEAF="#F7F0E6"
SUN="#F6D9A8"; TERRA="#C45C2A"
BG="#F7F0E6"; SURFACE="#FFFBF6"; TEXT="#2A2118"; MUTED="#5C5146"; LINE="#E6D7C4"
WITHER_INK="#74492B"; WITHER_BG="#F3E6D6"

def wordmark_path(text="PeakRoutine", size=100.0, wght=600, soft=0, opsz=9, tracking=-0.03):
    blob=hb.Blob.from_file_path(FRAUNCES); face=hb.Face(blob); font=hb.Font(face)
    font.set_variations({"wght":wght,"SOFT":soft,"opsz":opsz,"WONK":0})
    buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font,buf,{"kern":True,"liga":True})
    upem=face.upem; s=size/upem; x=0.0; d=[]; bp=BoundsPen(None)
    for info,pos in zip(buf.glyph_infos,buf.glyph_positions):
        sp=SVGPathPen(None, ntos=lambda v: f"{v:.2f}".rstrip('0').rstrip('.'))
        tp=TransformPen(sp,(s,0,0,-s,x+pos.x_offset*s,-pos.y_offset*s))
        font.draw_glyph_with_pen(info.codepoint,tp)
        tb=TransformPen(bp,(s,0,0,-s,x+pos.x_offset*s,-pos.y_offset*s)); font.draw_glyph_with_pen(info.codepoint,tb)
        d.append(sp.getCommands()); x+=pos.x_advance*s + tracking*size
    return " ".join(d), bp.bounds, x   # bounds: (xmin,ymin,xmax,ymax) in svg coords (y down, baseline 0)

# ---- marks (viewBox 0 0 100 100) ----
PEAK="M12 80 L44 30 Q50 21 56 30 L88 80 Z"
def mark_full(peak, sun=None, uid="m"):
    """Published Windowsill mark. Sun is knocked out of the peak with a real transparent gap
    (mask), so one-colour and transparent versions work. Gap = 1.5 units, same as the 1 Dec cards."""
    sun_fill=sun or peak
    return (f'<defs><mask id="{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">'
            f'<rect width="100" height="100" fill="#fff"/><path d="{PEAK}" fill="#000" stroke="#000" stroke-width="7" stroke-linejoin="round"/></mask></defs>'
            f'<circle cx="66" cy="36" r="17" fill="{sun_fill}" mask="url(#{uid})"/>'
            f'<path d="{PEAK}" fill="{peak}" stroke="{peak}" stroke-width="4" stroke-linejoin="round"/>')
# small-size mark: bolder, wider gap, bigger sun (only used if the 16px test fails the full mark)
PEAK_S="M9.25 84.5 L42 28 Q48 18 54 28 L90.75 84.5 Z"   # base on a 16px/32px pixel boundary (outer edge y=87.5)
def mark_small(peak, sun=None, uid="s"):
    sun_fill=sun or peak
    return (f'<defs><mask id="{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100">'
            f'<rect width="100" height="100" fill="#fff"/><path d="{PEAK_S}" fill="#000" stroke="#000" stroke-width="16" stroke-linejoin="round"/></mask></defs>'
            f'<circle cx="70" cy="30" r="21" fill="{sun_fill}" mask="url(#{uid})"/>'
            f'<path d="{PEAK_S}" fill="{peak}" stroke="{peak}" stroke-width="6" stroke-linejoin="round"/>')

def svg(inner, vb="0 0 100 100", w=None, h=None, title="PeakRoutine"):
    wh=f' width="{w}" height="{h}"' if w else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{wh} role="img" aria-label="{title}"><title>{title}</title>{inner}</svg>\n'

def mark_svg(peak, sun=None, small=False, bg=None):
    inner=(f'<rect width="100" height="100" fill="{bg}"/>' if bg else '')+(mark_small if small else mark_full)(peak,sun)
    return svg(inner)

def wordmark_svg(color, pad=4):
    d,b,adv=wordmark_path()
    x0,y0,x1,y1=b; w=x1-x0+2*pad; h=y1-y0+2*pad
    return svg(f'<path transform="translate({-x0+pad:.2f} {-y0+pad:.2f})" d="{d}" fill="{color}"/>', vb=f"0 0 {w:.2f} {h:.2f}", title="PeakRoutine"), (w,h)

def lockup_svg(peak, word, sun=None, gap=22):
    """Horizontal lockup: mark height = cap-ish height of wordmark x ~1.55, vertically centred."""
    d,b,adv=wordmark_path(); x0,y0,x1,y1=b
    mh=(y1-y0)*1.55; sc=mh/100
    wx=mh+gap; wy_off=(mh-(y1-y0))/2 - y0   # baseline offset so wordmark box is centred on mark
    W=wx+(x1-x0); H=mh
    inner=(f'<g transform="scale({sc:.4f})">{mark_full(peak,sun,"lk")}</g>'
           f'<path transform="translate({wx-x0:.2f} {wy_off:.2f})" d="{d}" fill="{word}"/>')
    return svg(inner, vb=f"0 0 {W:.2f} {H:.2f}"), (W,H)
