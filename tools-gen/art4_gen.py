#!/usr/bin/env python3
# مولّد رسومات الصف الرابع (الفنية) — أسلوب «مشهد مرسوم»: إضاءة، ظلال، ملمس.
import math, os, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img", "art4")
FONT = "Tahoma, 'Segoe UI', 'DejaVu Sans', Arial, sans-serif"
INK = "#2B2420"

# ---------------------------------------------------------------- core
class Doc:
    def __init__(s): s.defs = []; s.n = 0
    def id(s, p="g"): s.n += 1; return f"{p}{s.n}"
D = Doc()

BASE_DEFS = '''
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F6E7C8"/><stop offset=".55" stop-color="#EAD3AE"/><stop offset="1" stop-color="#C9AE8A"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9814F"/><stop offset="1" stop-color="#8A5A34"/></linearGradient>
<radialGradient id="sun" cx=".12" cy=".25" r=".9"><stop offset="0" stop-color="#FFF4D6" stop-opacity=".85"/><stop offset=".5" stop-color="#FFE7B0" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#2B1A0E" stop-opacity=".42"/></radialGradient>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFDF7"/><stop offset="1" stop-color="#F1E8D8"/></linearGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.35" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .2  0 0 0 0 .1  0 0 0 .35 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="ptex" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="8"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .4  0 0 0 0 .3  0 0 0 .09 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="soft2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="pen"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="1" seed="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4"/></filter>
<filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="3" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" result="d"/><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="1" seed="9" result="m"/><feColorMatrix in="m" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.1 1.75" result="mask"/><feComposite in="d" in2="mask" operator="in"/></filter>
<filter id="clay" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .3  0 0 0 0 .15  0 0 0 0 .05  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="sponge" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".18" numOctaves="2" seed="11"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -9 4.2"/><feComposite in2="SourceGraphic" operator="in"/></filter>
'''

def svg(body):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" width="1200" height="800"><defs>{BASE_DEFS}{"".join(D.defs)}</defs>{body}</svg>'
    D.defs.clear(); D.n = 0
    return s

def save(name, body):
    open(os.path.join(OUT, name + ".svg"), "w", encoding="utf8").write(svg(body))

def radial(c1, c2, c3, cx=.35, cy=.32, r=.75):
    i = D.id("r")
    D.defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{c1}"/><stop offset=".6" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></radialGradient>')
    return f"url(#{i})"

def linear(stops, x1=0, y1=0, x2=1, y2=0):
    i = D.id("l")
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    D.defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient>')
    return f"url(#{i})"

def clip(path):
    i = D.id("c"); D.defs.append(f'<clipPath id="{i}"><path d="{path}"/></clipPath>'); return f"url(#{i})"

def g(body, x=0, y=0, s=1, r=0, extra=""):
    t = f"translate({x:.1f} {y:.1f})" + (f" rotate({r})" if r else "") + (f" scale({s})" if s != 1 else "")
    return f'<g transform="{t}" {extra}>{body}</g>'

# ---------------------------------------------------------------- scene
def room(horizon=215, tilt=40):
    return (f'<rect width="1200" height="800" fill="url(#wall)"/>'
            f'<g opacity=".33"><path d="M0 0 L260 0 L520 {horizon+100} L0 {horizon+100} Z" fill="#FFF8E6"/><path d="M90 0 L120 0 L380 {horizon+100} L350 {horizon+100} Z" fill="#E2C79C"/></g>'
            f'<path d="M0 {horizon+tilt} L1200 {horizon} L1200 800 L0 800 Z" fill="url(#wood)"/>'
            f'<path d="M0 {horizon+tilt} L1200 {horizon} L1200 800 L0 800 Z" fill="#000" filter="url(#grain)"/>'
            f'<path d="M0 {horizon+tilt} L1200 {horizon} L1200 {horizon+14} L0 {horizon+tilt+16} Z" fill="#D9A273" opacity=".7"/>'
            f'<rect width="1200" height="800" fill="url(#sun)"/>'
            f'<path d="M0 {horizon+120} L420 {horizon+90} L520 {horizon+350} L0 {horizon+430} Z" fill="#FFF3CF" opacity=".2"/>')

def finish():
    return '<rect width="1200" height="800" fill="url(#sun)" opacity=".45"/><rect width="1200" height="800" fill="url(#vig)"/>'

def board():
    """خلفية صور الشرح: طاولة يُرى طرفها وعليها لوح ورق كبير."""
    return (room(110, 20) +
            '<rect x="66" y="72" width="1080" height="690" rx="10" fill="#3A220F" opacity=".38" filter="url(#soft)"/>'
            '<rect x="50" y="56" width="1100" height="690" rx="10" fill="url(#paper)"/>'
            '<rect x="50" y="56" width="1100" height="690" rx="10" fill="#000" filter="url(#ptex)"/>')

def panel(x, y, w, h, col="#FFFFFF", op=.55):
    return (f'<rect x="{x+4}" y="{y+6}" width="{w}" height="{h}" rx="22" fill="#6B5A48" opacity=".16" filter="url(#soft2)"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{col}" opacity="{op}" stroke="#D8CBB6" stroke-width="2"/>')

def text(x, y, s, size=32, fill=INK, weight="bold", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'

def tag(x, y, s, col="#2E7F92", size=28):
    w = len(s) * size * .6 + 40
    return (f'<rect x="{x-w/2+3}" y="{y-size*.95+4}" width="{w}" height="{size*1.45}" rx="{size*.72}" fill="#000" opacity=".15" filter="url(#soft2)"/>'
            f'<rect x="{x-w/2}" y="{y-size*.95}" width="{w}" height="{size*1.45}" rx="{size*.72}" fill="{col}"/>'
            + text(x, y + size*.05, s, size, "#FFFFFF"))

def num(x, y, n, col="#C2552B", r=24):
    return (f'<circle cx="{x+2}" cy="{y+4}" r="{r}" fill="#000" opacity=".18" filter="url(#soft2)"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
            f'<circle cx="{x-r*.3}" cy="{y-r*.35}" r="{r*.35}" fill="#fff" opacity=".25"/>' + text(x, y + r*.4, n, r*1.15, "#fff"))

def arrow(x1, y1, x2, y2, col="#C2552B", w=7, dash=""):
    a = math.atan2(y2-y1, x2-x1); L = 22+w
    p1 = (x2 - L*math.cos(a-0.45), y2 - L*math.sin(a-0.45)); p2 = (x2 - L*math.cos(a+0.45), y2 - L*math.sin(a+0.45))
    da = f'stroke-dasharray="{dash}"' if dash else ""
    ex, ey = x2 - (L*.6)*math.cos(a), y2 - (L*.6)*math.sin(a)
    return (f'<path d="M{x1} {y1} L{ex:.1f} {ey:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" {da}/>'
            f'<path d="M{x2} {y2} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z" fill="{col}"/>')

def shadow(cx, cy, rx, ry, op=.32, f="soft2"):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#3A220F" opacity="{op}" filter="url(#{f})"/>'

# ---------------------------------------------------------------- objects
def sphere(cx, cy, r, c1, c2, c3, lx=-1, ly=-1, cast=True, hl=True):
    out = ""
    if cast:
        out += shadow(cx - lx*r*.55, cy + r*.92, r*1.15, r*.22, .38)
    out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{radial(c1, c2, c3, .5+lx*.17, .5+ly*.18, .78)}"/>'
    out += f'<path d="M{cx-r*.9} {cy+r*.25} A{r} {r} 0 0 0 {cx+r*.5} {cy+r*.86}" stroke="#fff" stroke-opacity=".18" stroke-width="{r*.08}" fill="none"/>'
    if hl:
        out += f'<ellipse cx="{cx+lx*r*.38}" cy="{cy+ly*r*.4}" rx="{r*.2}" ry="{r*.13}" fill="#fff" opacity=".75" transform="rotate(-35 {cx+lx*r*.38} {cy+ly*r*.4})"/>'
    return out

def orange(cx, cy, r, **k):
    return (sphere(cx, cy, r, "#FFC56E", "#F08A24", "#A8480C", **k) +
            f'<circle cx="{cx+r*.05}" cy="{cy-r*.92}" r="{r*.07}" fill="#5B6B2C"/>'
            f'<ellipse cx="{cx+r*.3}" cy="{cy-r*1.02}" rx="{r*.28}" ry="{r*.12}" fill="#6E9A3E" transform="rotate(-20 {cx+r*.3} {cy-r*1.02})"/>')

def apple(cx, cy, r, **k):
    return (sphere(cx, cy, r, "#FF8A7A", "#D2352B", "#7E1810", **k) +
            f'<path d="M{cx-r*.25} {cy-r*.88} Q{cx} {cy-r*.7} {cx+r*.25} {cy-r*.88}" stroke="#7E1810" stroke-width="{r*.06}" fill="none" opacity=".6"/>'
            f'<path d="M{cx} {cy-r*.8} q{r*.05} {-r*.35} {r*.18} {-r*.45}" stroke="#4B3621" stroke-width="{r*.08}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{cx+r*.35}" cy="{cy-r*1.15}" rx="{r*.3}" ry="{r*.12}" fill="#6E9A3E" transform="rotate(-25 {cx+r*.35} {cy-r*1.15})"/>')

def pear(cx, cy, s):
    d = f"M{cx} {cy-s*1.05} C{cx+s*.35} {cy-s*1.05} {cx+s*.32} {cy-s*.45} {cx+s*.55} {cy-s*.05} C{cx+s*.85} {cy+s*.45} {cx+s*.6} {cy+s*.85} {cx} {cy+s*.85} C{cx-s*.6} {cy+s*.85} {cx-s*.85} {cy+s*.45} {cx-s*.55} {cy-s*.05} C{cx-s*.32} {cy-s*.45} {cx-s*.35} {cy-s*1.05} {cx} {cy-s*1.05} Z"
    return (shadow(cx+s*.35, cy+s*.85, s*.75, s*.14, .38) +
            f'<path d="{d}" fill="{radial("#F2F08A", "#B9C43A", "#6B7A1C", .35, .55, .8)}"/>'
            f'<ellipse cx="{cx-s*.28}" cy="{cy+s*.2}" rx="{s*.12}" ry="{s*.22}" fill="#fff" opacity=".45"/>'
            f'<path d="M{cx} {cy-s*1.02} q{-s*.04} {-s*.25} {s*.08} {-s*.36}" stroke="#4B3621" stroke-width="{s*.07}" fill="none" stroke-linecap="round"/>')

def banana(cx, cy, s, rot=0):
    d = f"M{-s} {-s*.1} C{-s*.6} {s*.55} {s*.6} {s*.55} {s} {-s*.2} C{s*.75} {s*.2} {-s*.55} {s*.25} {-s} {-s*.1} Z"
    return g(shadow(0, s*.42, s*.95, s*.1, .35) +
             f'<path d="{d}" fill="{linear([(0,"#FFF09A"),(.5,"#F5CF2E"),(1,"#B98A0E")],0,0,0,1)}"/>'
             f'<path d="M{-s*.8} {s*.05} C{-s*.3} {s*.38} {s*.35} {s*.36} {s*.8} {-s*.05}" stroke="#A97A0A" stroke-width="{s*.03}" fill="none" opacity=".5"/>'
             f'<rect x="{s*.95}" y="{-s*.27}" width="{s*.12}" height="{s*.1}" fill="#5B4422" transform="rotate(-30 {s} {-s*.2})"/>'
             f'<circle cx="{-s}" cy="{-s*.1}" r="{s*.04}" fill="#4B3621"/>', cx, cy, r=rot)

def pencil(x, y, L, col, rot=0, w=16):
    return g(f'<rect x="3" y="5" width="{L}" height="{w}" rx="3" fill="#000" opacity=".2" filter="url(#soft2)"/>'
             f'<rect x="0" y="0" width="{L}" height="{w}" rx="3" fill="{col}"/><rect x="0" y="0" width="{L}" height="{w*.32}" fill="#fff" opacity=".28"/>'
             f'<rect x="0" y="0" width="{w*.9}" height="{w}" rx="2" fill="#C9B79C"/>'
             f'<path d="M{L} 0 L{L+w*1.9} {w/2} L{L} {w} Z" fill="#EDCFA6"/><path d="M{L+w*1.35} {w*.36} L{L+w*1.9} {w/2} L{L+w*1.35} {w*.64} Z" fill="{col}"/>', x, y, r=rot)

def graphite(x, y, L, rot=0):
    return pencil(x, y, L, "#2F3A45", rot)

def brush(x, y, L, rot=0, col="#C0392B", tip="#3B2A1E", paint=None):
    return g(f'<rect x="0" y="-5" width="{L}" height="10" rx="5" fill="{col}"/><rect x="0" y="-5" width="{L}" height="3" fill="#fff" opacity=".3"/>'
             f'<rect x="{L}" y="-6" width="{L*.18}" height="12" fill="#B7B7B7"/><rect x="{L}" y="-6" width="{L*.18}" height="4" fill="#fff" opacity=".4"/>'
             f'<path d="M{L*1.18} -6 C{L*1.3} -6 {L*1.36} -1 {L*1.42} 0 C{L*1.36} 1 {L*1.3} 6 {L*1.18} 6 Z" fill="{paint or tip}"/>', x, y, r=rot)

def ruler(x, y, L, rot=0, w=54):
    ticks = "".join(f'<path d="M{i*L/30:.1f} 0 v{(16 if i%5==0 else 9)}" stroke="#5B4A2E" stroke-width="2"/>' for i in range(1, 30))
    return g(f'<rect x="4" y="7" width="{L}" height="{w}" rx="4" fill="#000" opacity=".22" filter="url(#soft2)"/>'
             f'<rect x="0" y="0" width="{L}" height="{w}" rx="4" fill="{linear([(0,"#F6E1A8"),(1,"#DDB66A")],0,0,0,1)}"/>{ticks}'
             f'<rect x="0" y="0" width="{L}" height="{w*.25}" fill="#fff" opacity=".3"/>', x, y, r=rot)

def compass(x, y, s=1, open_=28):
    a = math.radians(open_)
    lx, ly = -math.sin(a)*230, math.cos(a)*230
    rx, ry = math.sin(a)*230, math.cos(a)*230
    return g(shadow(0, 240, 140, 16, .25) +
             f'<path d="M0 0 L{lx:.1f} {ly:.1f}" stroke="#6E7781" stroke-width="13" stroke-linecap="round"/><path d="M0 0 L{lx:.1f} {ly:.1f}" stroke="#E5EAEE" stroke-width="4"/>'
             f'<path d="M0 0 L{rx:.1f} {ry-30:.1f}" stroke="#6E7781" stroke-width="13" stroke-linecap="round"/><path d="M0 0 L{rx:.1f} {ry-30:.1f}" stroke="#E5EAEE" stroke-width="4"/>'
             f'<path d="M{lx:.1f} {ly:.1f} l-2 14" stroke="#333" stroke-width="4"/>'
             f'<rect x="{rx-7:.1f}" y="{ry-36:.1f}" width="14" height="40" rx="3" fill="#D9A441"/><path d="M{rx-5:.1f} {ry+4:.1f} L{rx:.1f} {ry+18:.1f} L{rx+5:.1f} {ry+4:.1f} Z" fill="#333"/>'
             f'<circle cx="0" cy="0" r="18" fill="{radial("#F2F4F6","#A9B1B8","#5E666D")}"/><rect x="-6" y="-56" width="12" height="40" rx="6" fill="#2F3A45"/>', x, y, s)

def glass_brush(x, y, s=1):
    return g(shadow(0, 150, 62, 14) +
             f'<path d="M-45 0 L45 0 L35 148 C33 162 -33 162 -35 148 Z" fill="{linear([(0,"#FFFFFF"),(.3,"#CFE9EE"),(1,"#9CCAD3")])}" fill-opacity=".55" stroke="#E6F3F5" stroke-width="2"/>'
             f'<path d="M-42 50 L42 50 L35 148 C33 162 -33 162 -35 148 Z" fill="#7FB6C7" opacity=".45"/><ellipse cx="0" cy="50" rx="42" ry="7" fill="#B6DCE5" opacity=".8"/>'
             f'<ellipse cx="0" cy="0" rx="45" ry="8" fill="none" stroke="#fff" stroke-width="2.5"/>'
             f'<path d="M15 140 L65 -130" stroke="#C0392B" stroke-width="9" stroke-linecap="round"/><path d="M63 -120 L71 -164" stroke="#B9B9B9" stroke-width="10"/>'
             f'<path d="M71 -164 C73 -180 77 -188 75 -200 C67 -190 65 -178 69 -164 Z" fill="#3B2A1E"/><path d="M-33 15 L-27 140" stroke="#fff" stroke-width="6" opacity=".5" stroke-linecap="round"/>', x, y, s)

def paint_pot(x, y, col, s=1):
    return g(shadow(0, 34, 46, 10) +
             f'<path d="M-40 -20 L40 -20 L36 30 C30 40 -30 40 -36 30 Z" fill="{linear([(0,"#FFFFFF"),(1,"#C9C9C9")])}"/>'
             f'<ellipse cx="0" cy="-20" rx="40" ry="11" fill="#E8E8E8"/><ellipse cx="0" cy="-18" rx="34" ry="8" fill="{col}"/>'
             f'<ellipse cx="-10" cy="-20" rx="10" ry="3" fill="#fff" opacity=".4"/>', x, y, s)

def palette(x, y, s=1, rot=-6):
    cs = ["#D2352B", "#F2B632", "#2F8F5B", "#2462A8", "#6B3E8E"]
    wells = "".join(f'<ellipse cx="{35+i*45}" cy="25" rx="18" ry="13" fill="{c}"/><ellipse cx="{30+i*45}" cy="21" rx="6" ry="3" fill="#fff" opacity=".45"/>' for i, c in enumerate(cs))
    return g(shadow(115, 90, 125, 26, .35, "soft") + f'<rect x="0" y="0" width="230" height="80" rx="16" fill="#FAF8F2"/>{wells}'
             f'<path d="M25 57 C60 45 90 70 140 55" stroke="#E7864A" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/>', x, y, s, rot)

# ---- leaves
def leaf_path(L, W, kind):
    if kind == "heart":
        return (f"M0 0 C{-L*.05} {-W*.5} {L*.18} {-W*1.05} {L*.45} {-W*.95} C{L*.75} {-W*.85} {L*.92} {-W*.3} {L} 0 "
                f"C{L*.92} {W*.3} {L*.75} {W*.85} {L*.45} {W*.95} C{L*.18} {W*1.05} {-L*.05} {W*.5} 0 0 Z")
    if kind == "serrated":
        pts = []
        n = 14
        for side in (-1, 1):
            rng = range(n+1) if side == -1 else range(n, -1, -1)
            for i in rng:
                t = i/n; base = math.sin(math.pi*t)**.8 * W
                tooth = (1.16 if i % 2 else 1.0)
                pts.append((L*t, side*base*tooth))
        return "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + " Z"
    if kind == "needle":
        return f"M0 0 C{L*.3} {-W*.12} {L*.7} {-W*.1} {L} 0 C{L*.7} {W*.1} {L*.3} {W*.12} 0 0 Z"
    return f"M0 0 C{L*.2} {-W*1.05} {L*.75} {-W*.95} {L} 0 C{L*.75} {W*.95} {L*.2} {W*1.05} 0 0 Z"

def leaf(x, y, L, W, ang, c1="#9CCB5B", c2="#3F7A2A", kind="oval", veins=True, stem=True, cast=True):
    d = leaf_path(L, W, kind)
    v = ""
    if veins and kind != "needle":
        v = f'<path d="M0 0 Q{L*.5} {-W*.06} {L*.97} 0" stroke="#E9F4C8" stroke-width="{max(2,W*.06):.1f}" fill="none" opacity=".85"/>'
        for i in range(1, 6):
            t = i/6.5; px = L*t
            ww = math.sin(math.pi*t)*W*.8
            v += f'<path d="M{px:.1f} {-W*.03*0:.1f} Q{px+ww*.35:.1f} {-ww*.45:.1f} {px+ww*.55:.1f} {-ww*.85:.1f}" stroke="#E9F4C8" stroke-width="{max(1.2,W*.03):.1f}" fill="none" opacity=".6"/>'
            v += f'<path d="M{px:.1f} 0 Q{px+ww*.35:.1f} {ww*.45:.1f} {px+ww*.55:.1f} {ww*.85:.1f}" stroke="#E9F4C8" stroke-width="{max(1.2,W*.03):.1f}" fill="none" opacity=".6"/>'
    st = f'<path d="M0 0 L{-L*.18} {W*.04}" stroke="{c2}" stroke-width="{max(3,W*.09):.1f}" stroke-linecap="round"/>' if stem else ""
    sh = f'<path d="{d}" fill="#3A220F" opacity=".3" filter="url(#soft2)" transform="translate(8 10)"/>' if cast else ""
    fill = linear([(0, c1), (.55, c2), (1, c2)], 0, 0, 0, 1)
    return g(sh + st + f'<path d="{d}" fill="{fill}"/><path d="{d}" fill="{linear([(0,"#fff"),(1,"#fff")])}" opacity=".0"/>' + v +
             f'<path d="M{L*.15} {-W*.35} Q{L*.45} {-W*.75} {L*.75} {-W*.45}" stroke="#fff" stroke-width="{W*.08:.1f}" opacity=".18" fill="none" stroke-linecap="round"/>', x, y, r=ang)

def palmate(x, y, s, ang=-90, c1="#9CCB5B", c2="#3F7A2A"):
    out = ""
    for a, l in ((-70, .7), (-35, .9), (0, 1.0), (35, .9), (70, .7)):
        out += leaf(0, 0, s*l, s*.24*l, a, c1, c2, stem=False, cast=False)
    return g(f'<g opacity=".3" filter="url(#soft2)" transform="translate(8 10)">' + out.replace('url(#l', 'url(#l') + '</g>' + out +
             f'<path d="M0 0 L{-s*.35} 0" stroke="{c2}" stroke-width="{s*.05}" stroke-linecap="round"/>', x, y, r=ang)

def pinnate(x, y, s, ang=-90, c1="#9CCB5B", c2="#3F7A2A"):
    out = f'<path d="M0 0 Q{s*.5} {-s*.05} {s} 0" stroke="#6B5A2E" stroke-width="{s*.025}" fill="none"/>'
    for i in range(1, 12):
        t = i/12; px = s*t; ll = s*.32*(1-t*.6)
        out += leaf(px, 0, ll, ll*.13, -55, c1, c2, veins=False, stem=False, cast=False)
        out += leaf(px, 0, ll, ll*.13, 55, c1, c2, veins=False, stem=False, cast=False)
    return g(out, x, y, r=ang)

def needles(x, y, s, ang=-90):
    out = f'<path d="M0 0 L{s} 0" stroke="#6B4A2E" stroke-width="7" stroke-linecap="round"/>'
    for i in range(14):
        t = .1+i*.064; px = s*t
        for sgn in (-1, 1):
            out += f'<path d="M{px:.1f} 0 L{px+s*.18:.1f} {sgn*s*.17:.1f}" stroke="#2F6B3A" stroke-width="3.2" stroke-linecap="round"/>'
            out += f'<path d="M{px:.1f} 0 L{px+s*.18:.1f} {sgn*s*.17:.1f}" stroke="#7DB36A" stroke-width="1.2" stroke-linecap="round"/>'
    return g(out, x, y, r=ang)

# ---- geometry
def star_pts(cx, cy, r1, r2, n=8, rot=-90):
    pts = []
    for i in range(2*n):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(rot + i*180/n)
        pts.append(f"{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}")
    return " ".join(pts)

def star8(cx, cy, r, fill, stroke="#2B2420", sw=3, inner=.76):
    return f'<polygon points="{star_pts(cx, cy, r, r*inner*math.cos(math.radians(22.5))/math.cos(math.radians(0)) if False else r*inner, 8, -90)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'

def oct_star(cx, cy, r, fill, stroke="#2B2420", sw=3):
    # النجمة الثمانية = مربعان متداخلان
    s = r/math.sqrt(2)
    sq1 = f"{cx-s},{cy-s} {cx+s},{cy-s} {cx+s},{cy+s} {cx-s},{cy+s}"
    pts = []
    for i in range(16):
        a = math.radians(-90 + i*22.5)
        rr = r if i % 2 == 0 else r*math.cos(math.radians(45))/math.cos(math.radians(22.5))
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'

def reg_poly(cx, cy, r, n, rot=-90):
    return " ".join(f"{cx+r*math.cos(math.radians(rot+i*360/n)):.1f},{cy+r*math.sin(math.radians(rot+i*360/n)):.1f}" for i in range(n))

def tile_field(x0, y0, cols, rows, s, c1, c2, c3, bg="#F4E9D2", line="#5B3B1E"):
    out = f'<rect x="{x0}" y="{y0}" width="{cols*s}" height="{rows*s}" fill="{bg}"/>'
    for i in range(cols+1):
        for j in range(rows+1):
            cx, cy = x0+i*s, y0+j*s
            out += oct_star(cx, cy, s*.5, c1 if (i+j) % 2 == 0 else c2, line, 3)
            if i < cols and j < rows:
                out += f'<polygon points="{reg_poly(cx+s/2, cy+s/2, s*.2, 4, -90)}" fill="{c3}" stroke="{line}" stroke-width="3"/>'
    return out

# ---- clay
CLAY = ("#E3A27A", "#C26B3E", "#8A4424")
def coil_stroke(d, w=26, c=CLAY):
    return (f'<path d="{d}" stroke="#3A220F" stroke-opacity=".28" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="translate(5 8)" filter="url(#soft2)"/>'
            f'<path d="{d}" stroke="{c[2]}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{c[1]}" stroke-width="{w*.78}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" stroke="{c[0]}" stroke-width="{w*.28}" fill="none" stroke-linecap="round" stroke-linejoin="round" transform="translate({-w*.12} {-w*.16})" opacity=".9"/>')

def spiral_d(cx, cy, turns, gap, r0=6, n=None):
    n = n or int(turns*40)
    pts = []
    for i in range(n+1):
        t = i/n*turns*2*math.pi
        r = r0 + gap*t/(2*math.pi)
        pts.append(f"{cx+r*math.cos(t):.1f} {cy+r*math.sin(t):.1f}")
    return "M" + " L".join(pts)

def coil_pot(cx, base, rows, rw, prof, c=CLAY, glaze=None):
    """prof(t) → نصف العرض. يرسم صفوف الحبال من الأسفل للأعلى."""
    out = shadow(cx+20, base+8, prof(0)*1.25, 22, .4, "soft")
    body = ""
    for i in range(rows):
        t = i/(rows-1)
        y = base - i*rw
        hw = prof(t)
        col = glaze or c
        body += (f'<rect x="{cx-hw}" y="{y-rw}" width="{2*hw}" height="{rw+1}" rx="{rw/2}" fill="{linear([(0,col[2]),(.25,col[1]),(.55,col[0]),(1,col[2])])}"/>'
                 f'<path d="M{cx-hw+rw*.4} {y-rw*.72} Q{cx} {y-rw*.92} {cx+hw-rw*.4} {y-rw*.72}" stroke="#fff" stroke-opacity=".22" stroke-width="{rw*.16}" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{cx-hw+rw*.3} {y} L{cx+hw-rw*.3} {y}" stroke="{col[2]}" stroke-opacity=".55" stroke-width="2"/>')
    top = base - rows*rw
    hw = prof(1)
    body += f'<ellipse cx="{cx}" cy="{top+rw*.25}" rx="{hw-2}" ry="{rw*.55}" fill="{(glaze or c)[2]}"/><ellipse cx="{cx}" cy="{top+rw*.32}" rx="{hw-rw*.6}" ry="{rw*.35}" fill="#4A2412"/>'
    return out + f'<g>{body}</g>'

def clay_lump(cx, cy, r, c=CLAY):
    d = f"M{cx-r} {cy+r*.35} C{cx-r*1.05} {cy-r*.4} {cx-r*.4} {cy-r*.85} {cx+r*.1} {cy-r*.8} C{cx+r*.8} {cy-r*.75} {cx+r*1.1} {cy-r*.1} {cx+r*.95} {cy+r*.4} C{cx+r*.7} {cy+r*.7} {cx-r*.7} {cy+r*.72} {cx-r} {cy+r*.35} Z"
    return (shadow(cx+r*.2, cy+r*.6, r*1.05, r*.18, .4) + f'<path d="{d}" fill="{radial(c[0], c[1], c[2], .4, .3, .8)}"/>'
            f'<path d="{d}" fill="#000" filter="url(#clay)"/>')

# ---- fish (الشكل والأرضية)
def fish_d(cx, cy, s):
    return (f"M{cx-s} {cy} C{cx-s*.6} {cy-s*.62} {cx+s*.3} {cy-s*.62} {cx+s*.62} {cy-s*.05} "
            f"L{cx+s} {cy-s*.42} L{cx+s*.92} {cy} L{cx+s} {cy+s*.42} L{cx+s*.62} {cy+s*.05} "
            f"C{cx+s*.3} {cy+s*.62} {cx-s*.6} {cy+s*.62} {cx-s} {cy} Z")

def fish_eye(cx, cy, s, col="#fff"):
    return f'<circle cx="{cx-s*.55}" cy="{cy-s*.12}" r="{s*.08}" fill="{col}"/>'

# ---------------------------------------------------------------- lessons
def L_comp():
    # 1 عناصر العمل الفني
    b = board()
    cells = [(120, 110, "النقطة"), (620, 110, "الخط"), (120, 425, "الشكل"), (620, 425, "اللون")]
    for x, y, t in cells:
        b += panel(x, y, 460, 290)
        b += tag(x+230, y+262, t, "#2E5E73")
    import random; random.seed(3)
    dots = "".join(f'<circle cx="{150+random.random()*400:.0f}" cy="{130+random.random()*180:.0f}" r="{random.choice([5,7,10,14,20])}" fill="{random.choice(["#2B2420","#C2552B","#2E7F92","#E7A532"])}"/>' for _ in range(26))
    b += dots
    b += f'<g filter="url(#pen)"><path d="M660 240 C720 140 800 300 870 190 S990 160 1040 230" stroke="#2B2420" stroke-width="7" fill="none" stroke-linecap="round"/></g>'
    b += '<circle cx="660" cy="240" r="10" fill="#C2552B"/>' + arrow(980, 170, 1050, 215, "#C2552B", 5)
    b += (f'<circle cx="230" cy="545" r="68" fill="{radial("#7FD0DF","#2E7F92","#174A57")}"/>'
          f'<rect x="330" y="482" width="120" height="120" rx="6" fill="{linear([(0,"#F4C76B"),(1,"#D08A1E")],0,0,1,1)}" transform="rotate(8 390 542)"/>'
          f'<polygon points="500,610 560,480 600,610" fill="{linear([(0,"#F08A6B"),(1,"#B33A21")],0,0,0,1)}"/>')
    for i, c in enumerate(["#D2352B", "#F2B632", "#2F8F5B", "#2462A8", "#6B3E8E"]):
        b += f'<path d="M{670+i*78} 500 c30 -30 60 10 50 50 c-8 40 -55 50 -70 25 c-15 -25 -5 -55 20 -75 Z" fill="{c}" opacity=".88" filter="url(#ink)"/>'
    b += brush(860, 650, 150, -18, "#2462A8", paint="#D2352B")
    save("comp-1", b + finish())

    # 2 أنواع الخطوط
    b = board()
    for i, (t, col) in enumerate([("أفقي: هدوء", "#2E7F92"), ("رأسي: قوة", "#6B4A2E"), ("مائل: حركة", "#C2552B"), ("منحنٍ ومتعرج", "#6B3E8E")]):
        x = 95 + (i % 2)*520; y = 100 + (i//2)*330
        b += panel(x, y, 490, 300) + tag(x+245, y+275, t, col)
    # sea horizon
    b += (f'<rect x="115" y="120" width="450" height="130" rx="12" fill="{linear([(0,"#FCE3B0"),(1,"#F7C98A")],0,0,0,1)}"/>'
          f'<circle cx="340" cy="210" r="34" fill="#F29B38"/>'
          f'<rect x="115" y="210" width="450" height="20" fill="#2E7F92"/>'
          + "".join(f'<path d="M{130+k*20} {222+k*0} H{540-k*14}" stroke="#7FC4D0" stroke-width="3" opacity=".7"/>' for k in range(1)) +
          '<path d="M115 212 H565" stroke="#174A57" stroke-width="5"/><path d="M150 240 H330 M380 240 H520" stroke="#2E7F92" stroke-width="5" stroke-linecap="round"/>')
    # palms vertical
    for k, px in enumerate([720, 830, 960]):
        h = [150, 175, 140][k]
        h -= 30
        b += f'<path d="M{px} 335 L{px+4} {335-h}" stroke="#7A5230" stroke-width="16" stroke-linecap="round"/>'
        for a in (-160, -120, -60, -20, -90):
            b += leaf(px+4, 335-h, 70, 12, a, "#8BBE4E", "#2F6B3A", kind="needle", stem=False, cast=False)
    b += '<path d="M640 337 H1080" stroke="#C9A77A" stroke-width="5"/>'
    # diagonal motion: rain & kite
    for k in range(9):
        b += f'<path d="M{150+k*45} {460} l60 120" stroke="#3E6FA8" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
    b += f'<polygon points="470,450 530,500 480,560 420,500" fill="#E7A532" stroke="#8A5A1E" stroke-width="3"/><path d="M480 560 q-20 40 10 70" stroke="#8A5A1E" stroke-width="3" fill="none"/>'
    # waves + lightning
    b += f'<path d="M650 560 q30 -40 60 0 t60 0 t60 0 t60 0 t60 0" stroke="#2E7F92" stroke-width="8" fill="none" stroke-linecap="round"/>'
    b += f'<path d="M650 600 q30 -40 60 0 t60 0 t60 0 t60 0 t60 0" stroke="#7FC4D0" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b += f'<polygon points="1040,450 990,520 1020,520 980,600 1060,505 1030,505 1070,450" fill="#F2C230" stroke="#B9860E" stroke-width="3"/>'
    save("comp-2", b + finish())

    # 3 مبادئ التكوين
    b = board()
    titles = [("الاتزان", "#2E7F92"), ("التكرار والإيقاع", "#C2552B"), ("مركز السيادة", "#B3264A"), ("الوحدة والتنوع", "#6B3E8E")]
    for i, (t, col) in enumerate(titles):
        x = 95 + (i % 2)*520; y = 100 + (i//2)*330
        b += panel(x, y, 490, 300) + tag(x+245, y+275, t, col)
    # balance: seesaw with equal weights
    b += '<polygon points="340,240 312,290 368,290" fill="#8A5A34"/>'
    b += '<rect x="150" y="228" width="380" height="14" rx="7" fill="#6B4A2E"/>'
    b += sphere(200, 192, 34, "#7FD0DF", "#2E7F92", "#174A57", cast=False) + sphere(478, 192, 34, "#7FD0DF", "#2E7F92", "#174A57", cast=False)
    b += f'<path d="M340 120 V300" stroke="#C2552B" stroke-width="3" stroke-dasharray="8 8"/>'
    # repetition: row of birds / flowers
    for k in range(6):
        x = 660+k*72; y = 190 + (18 if k % 2 else -18)
        b += f'<path d="M{x-22} {y} q11 -16 22 0 q11 -16 22 0" stroke="#2B2420" stroke-width="5" fill="none" stroke-linecap="round"/>'
    for k in range(6):
        x = 665+k*72
        b += f'<circle cx="{x}" cy="290" r="15" fill="{"#E7864A" if k%2==0 else "#F2B632"}"/><circle cx="{x}" cy="290" r="6" fill="#8A4424"/>'
    # dominance: big red flower among small grey
    for (x, y) in [(150, 470), (200, 560), (270, 480), (450, 470), (500, 560), (420, 590), (180, 620)]:
        b += f'<circle cx="{x}" cy="{y}" r="17" fill="#B8B2A8"/>'
    for a in range(0, 360, 45):
        b += f'<ellipse cx="{340+math.cos(math.radians(a))*42:.1f}" cy="{540+math.sin(math.radians(a))*42:.1f}" rx="30" ry="18" fill="{radial("#FF8A7A","#D2352B","#8A1E14")}" transform="rotate({a} {340+math.cos(math.radians(a))*42:.1f} {540+math.sin(math.radians(a))*42:.1f})"/>'
    b += sphere(340, 540, 24, "#FFE08A", "#F2B632", "#B9860E", cast=False)
    # unity & variety: family of leaves
    for k, (c1, c2, sz, ang) in enumerate([("#B9DD7A", "#4E8A2E", 90, -100), ("#9CCB5B", "#3F7A2A", 110, -80), ("#C7E08A", "#5E8A2A", 80, -60), ("#E9C46A", "#B9732E", 95, -95), ("#9CCB5B", "#2F6B3A", 100, -70)]):
        b += leaf(680+k*85, 610, sz, sz*.34, ang, c1, c2)
    save("comp-3", b + finish())

    # 4 خطوات رسم تكوين متزن: رسمة طفل ملونة على ورقة فوق الطاولة
    b = room(150, 30)
    b += '<rect x="196" y="126" width="820" height="560" rx="6" fill="#3A220F" opacity=".35" filter="url(#soft)" transform="rotate(-2 600 400)"/>'
    pic = (f'<rect x="180" y="110" width="820" height="560" rx="6" fill="url(#paper)"/>'
           f'<rect x="200" y="130" width="780" height="330" fill="{linear([(0,"#BFE3F2"),(1,"#EAF6FA")],0,0,0,1)}" opacity=".9" filter="url(#pen)"/>'
           f'<rect x="200" y="460" width="780" height="190" fill="{linear([(0,"#F2D49B"),(1,"#E2B66A")],0,0,0,1)}" filter="url(#pen)"/>'
           f'<circle cx="880" cy="210" r="48" fill="#F2B632" filter="url(#pen)"/>'
           + "".join(f'<path d="M{880+math.cos(math.radians(a))*62:.0f} {210+math.sin(math.radians(a))*62:.0f} L{880+math.cos(math.radians(a))*86:.0f} {210+math.sin(math.radians(a))*86:.0f}" stroke="#F2B632" stroke-width="7" stroke-linecap="round"/>' for a in range(0, 360, 40)) +
           f'<path d="M430 560 L436 250" stroke="#7A5230" stroke-width="30" stroke-linecap="round" filter="url(#pen)"/>'
           + "".join(leaf(436, 250, 150, 26, a, "#8BBE4E", "#2F6B3A", kind="needle", stem=False, cast=False) for a in (-175, -140, -100, -60, -25, -5)) +
           "".join(f'<circle cx="{420+dx}" cy="{280+dy}" r="11" fill="#8A3A1E"/>' for dx, dy in ((0, 10), (22, 16), (8, 30))) +
           f'<rect x="640" y="400" width="200" height="150" fill="#E9D3B0" stroke="#8A5A34" stroke-width="4" filter="url(#pen)"/>'
           f'<rect x="715" y="470" width="50" height="80" fill="#8A5A34"/><rect x="665" y="425" width="40" height="40" fill="#7FC4D0" stroke="#5B3B1E" stroke-width="3"/><rect x="775" y="425" width="40" height="40" fill="#7FC4D0" stroke="#5B3B1E" stroke-width="3"/>'
           f'<path d="M630 402 L850 402" stroke="#8A5A34" stroke-width="10"/>'
           + "".join(f'<path d="M{x-16} {y} q8 -12 16 0 q8 -12 16 0" stroke="#2B2420" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((580, 190), (640, 170), (700, 200), (760, 175)))
           + "".join(f'<circle cx="{x}" cy="600" r="11" fill="{c}"/><circle cx="{x}" cy="600" r="4" fill="#fff"/>' for x, c in ((260, "#D2352B"), (320, "#F2B632"), (560, "#D2352B"), (620, "#F2B632"), (900, "#D2352B"), (950, "#F2B632")))
           + '<rect x="180" y="110" width="820" height="560" rx="6" fill="#000" filter="url(#ptex)"/>')
    b += g(pic, 0, 0, 1, -2, 'transform-origin="600 400"').replace('translate(0.0 0.0) rotate(-2)', 'rotate(-2 600 400)')
    for i, (x, y) in enumerate([(240, 165), (500, 300), (930, 320), (640, 165), (300, 640)]):
        b += num(x, y, str(i+1))
    b += pencil(1010, 640, 150, "#D2352B", -60) + pencil(1060, 640, 150, "#2F8F5B", -70)
    save("comp-4", b + finish())


def L_light():
    # cover: still life lit by lamp from left
    b = room(230, 30)
    b += '<path d="M0 0 L380 0 L1200 800 L0 800 Z" fill="#FFF2CF" opacity=".12"/>'
    b += f'<path d="M150 0 L150 120" stroke="#3B3B3B" stroke-width="6"/><path d="M80 120 L220 120 L250 200 L50 200 Z" fill="{linear([(0,"#3E5B66"),(1,"#22343B")])}"/>'
    b += '<ellipse cx="150" cy="200" rx="100" ry="14" fill="#FFF3C4"/>'
    b += '<path d="M50 200 L250 200 L860 800 L-60 800 Z" fill="#FFF7DA" opacity=".18"/>'
    # cloth
    b += f'<path d="M250 560 C400 520 700 530 980 560 L1040 760 C760 720 420 720 200 770 Z" fill="{linear([(0,"#E7E1D6"),(1,"#BFB4A2")],0,0,0,1)}"/>'
    b += '<path d="M330 600 C420 630 470 700 450 740" stroke="#A89C88" stroke-width="5" fill="none" opacity=".6"/><path d="M820 590 C780 640 800 700 860 740" stroke="#A89C88" stroke-width="5" fill="none" opacity=".6"/>'
    # long cast shadows to the right
    for cx, cy, r in ((470, 560, 90), (680, 585, 75), (820, 520, 55)):
        b += f'<ellipse cx="{cx+r*1.2}" cy="{cy+r*.88}" rx="{r*1.5}" ry="{r*.3}" fill="#3A220F" opacity=".38" filter="url(#soft)"/>'
    b += pear(820, 520, 95) + orange(470, 560, 90, cast=False) + apple(680, 585, 75, cast=False)
    b += banana(360, 690, 110, -8)
    save("light", b + finish())

    # 1 مصدر الضوء
    b = board()
    b += f'<path d="M150 90 L150 170" stroke="#3B3B3B" stroke-width="6"/><path d="M90 170 L210 170 L240 240 L60 240 Z" fill="{linear([(0,"#3E5B66"),(1,"#22343B")])}"/><ellipse cx="150" cy="240" rx="90" ry="12" fill="#FFF3C4"/>'
    b += '<path d="M60 240 L240 240 L760 700 L330 740 Z" fill="#FFF2B8" opacity=".35"/>'
    b += arrow(250, 280, 470, 400, "#E7A532", 10)
    b += f'<ellipse cx="790" cy="600" rx="230" ry="38" fill="#3A220F" opacity=".35" filter="url(#soft)"/>'
    b += sphere(620, 470, 140, "#FFE6C8", "#F08A24", "#6E2E08", cast=False)
    b += tag(470, 180, "مصدر الضوء", "#B9860E") + tag(560, 680, "جهة مضيئة", "#C2552B") + tag(880, 420, "جهة مظلمة", "#4A3A2E")
    b += arrow(830, 440, 735, 480, "#4A3A2E", 5) + arrow(560, 650, 560, 560, "#C2552B", 5)
    save("light-1", b + finish())

    # 2 مناطق الضوء والظل
    b = board()
    b += '<path d="M50 56 L380 56 L760 560 L50 700 Z" fill="#FFF2B8" opacity=".25"/>'
    b += arrow(120, 120, 300, 250, "#E7A532", 9) + '<circle cx="110" cy="110" r="26" fill="#F2B632"/>'
    b += '<ellipse cx="740" cy="590" rx="260" ry="44" fill="#3A220F" opacity=".42" filter="url(#soft)"/>'
    b += sphere(560, 420, 170, "#FFFFFF", "#9EA7AD", "#2E3338", cast=False, hl=True)
    b += tag(300, 330, "البقعة اللامعة", "#B9860E") + arrow(390, 340, 485, 340, "#B9860E", 4)
    b += tag(260, 470, "المنطقة المضيئة", "#2E7F92") + arrow(370, 470, 455, 440, "#2E7F92", 4)
    b += tag(930, 360, "الظل الذاتي", "#4A3A2E") + arrow(840, 380, 690, 450, "#4A3A2E", 4)
    b += tag(960, 640, "الظل الساقط", "#6B3E8E") + arrow(960, 610, 880, 595, "#6B3E8E", 4)
    save("light-2", b + finish())

    # 3 التدرج اللوني
    b = board()
    b += panel(100, 100, 1000, 170)
    for i in range(7):
        v = int(245 - i*33)
        b += f'<rect x="{140+i*132}" y="130" width="118" height="110" rx="10" fill="rgb({v},{v-4},{v-10})" filter="url(#pen)"/>'
    b += arrow(160, 290, 1040, 290, "#4A3A2E", 5)
    b += tag(250, 330, "فاتح: ضغط خفيف", "#B9860E", 24) + tag(950, 330, "داكن: ضغط قوي", "#4A3A2E", 24)
    # pencil-shaded sphere vs colored sphere
    b += panel(100, 380, 480, 330) + panel(620, 380, 480, 330)
    hatch = "".join(f'<path d="M{250+k*10} {600} l90 -150" stroke="#3B3B3B" stroke-width="2" opacity="{min(.9,.12+k*.03):.2f}"/>' for k in range(26))
    b += shadow(380, 650, 120, 18, .35)
    b += f'<circle cx="340" cy="540" r="110" fill="{radial("#FFFFFF","#BDBDBD","#4A4A4A")}"/>'
    b += f'<g clip-path="{clip("M340 430 a110 110 0 1 1 -0.1 0 Z")}" filter="url(#pen)">{hatch}</g>'
    b += graphite(470, 640, 120, -40)
    b += orange(860, 540, 110)
    b += tag(340, 690, "بالقلم الرصاص", "#4A3A2E", 24) + tag(860, 690, "بالألوان الخشبية", "#C2552B", 24)
    save("light-3", b + finish())

    # 4 رسم الثمار من أشكال بسيطة
    b = board()
    cols = [(220, "دائرة ← برتقالة"), (600, "دائرتان ← كمثرى"), (980, "هلال ← موزة")]
    for x, t in cols:
        b += panel(x-170, 100, 340, 620) + tag(x, 690, t, "#2E5E73", 24)
    b += '<g stroke="#6B6157" stroke-width="3" fill="none" stroke-dasharray="9 8" filter="url(#pen)">'
    b += '<circle cx="220" cy="250" r="90"/><circle cx="600" cy="200" r="48"/><circle cx="600" cy="300" r="80"/>'
    b += '<path d="M880 230 C930 330 1040 330 1080 220 C1040 290 930 290 880 230 Z"/></g>'
    b += arrow(220, 365, 220, 410, "#C2552B", 6) + arrow(600, 395, 600, 420, "#C2552B", 6) + arrow(980, 360, 980, 410, "#C2552B", 6)
    b += orange(220, 520, 95) + pear(600, 540, 100) + banana(980, 520, 120, -4)
    save("light-4", b + finish())


AUT = [("#F7D26A", "#D98A1E"), ("#F2A04A", "#C2552B"), ("#E8684A", "#8A1E14"), ("#C79A5A", "#6B4A2E")]
GRN = [("#B9DD7A", "#4E8A2E"), ("#9CCB5B", "#2F6B3A"), ("#C7E08A", "#5E8A2A")]

def L_leaves():
    b = room(200, 30)
    items = [(200, 420, 170, 60, -20, *GRN[0], "oval"), (420, 560, 150, 70, 15, *AUT[1], "heart"), (980, 400, 170, 55, 200, *AUT[0], "serrated"),
             (860, 620, 140, 50, -150, *AUT[2], "oval"), (140, 660, 130, 48, -60, *GRN[1], "serrated")]
    for x, y, L, W, a, c1, c2, k in items:
        b += leaf(x, y, L, W, a, c1, c2, kind=k)
    b += palmate(1050, 640, 150, -120, *AUT[1]) + pinnate(380, 330, 240, -30, *GRN[2])
    # sketchbook with leaf drawing
    b += '<rect x="520" y="300" width="380" height="270" rx="6" fill="#3A220F" opacity=".35" filter="url(#soft)" transform="rotate(4 710 435)"/>'
    sk = (f'<rect x="500" y="280" width="380" height="270" rx="6" fill="url(#paper)"/>'
          f'<g filter="url(#pen)" fill="none" stroke="#4A4038" stroke-width="3"><path d="{leaf_path(230, 80, "oval")}" transform="translate(570 420) rotate(-15)"/>'
          f'<path d="M570 420 L 795 360" stroke-width="2"/></g>' +
          g(f'<path d="{leaf_path(230, 80, "oval")}" fill="{linear([(0,"#B9DD7A"),(1,"#4E8A2E")],0,0,0,1)}" opacity=".85" filter="url(#pen)"/>', 570, 420, r=-15).replace("<g ", '<g clip-path="' + clip("M500 280 H690 V550 H500 Z") + '" ', 1) +
          '<rect x="500" y="280" width="380" height="270" rx="6" fill="#000" filter="url(#ptex)"/>')
    b += f'<g transform="rotate(-4 690 415)">{sk}</g>'
    b += pencil(830, 560, 170, "#2F8F5B", -35) + graphite(600, 610, 160, -12)
    save("leaves", b + finish())

    # 1 أشكال الأوراق
    b = board()
    specs = [("بيضاوية", lambda x, y: leaf(x-95, y+20, 190, 62, -15, *GRN[1])),
             ("قلبية", lambda x, y: leaf(x-85, y+10, 175, 80, -20, *GRN[0], kind="heart")),
             ("كفّية", lambda x, y: palmate(x, y+95, 120, -90, *GRN[1])),
             ("إبرية", lambda x, y: needles(x-90, y+70, 190, -25)),
             ("ريشية", lambda x, y: pinnate(x-100, y+75, 210, -25, *GRN[2])),
             ("مسننة", lambda x, y: leaf(x-95, y+20, 190, 58, -15, *GRN[0], kind="serrated"))]
    for i, (t, f) in enumerate(specs):
        x = 230 + (i % 3)*370; y = 150 + (i//3)*320
        b += panel(x-160, y-60, 320, 290) + f(x, y) + tag(x, y+200, t, "#2F6B3A")
    save("leaves-1", b + finish())

    # 2 أجزاء الورقة
    b = board()
    b += leaf(340, 430, 560, 190, -12, *GRN[1])
    b += f'<path d="M340 430 L170 480" stroke="#2F6B3A" stroke-width="18" stroke-linecap="round"/>'
    b += tag(1000, 200, "النصل", "#2F6B3A") + arrow(930, 220, 760, 300, "#2F6B3A", 5)
    b += tag(1000, 420, "العرق الرئيس", "#8A5A1E") + arrow(900, 410, 760, 340, "#8A5A1E", 5)
    b += tag(560, 680, "العروق الفرعية", "#2E7F92") + arrow(560, 645, 590, 470, "#2E7F92", 5)
    b += tag(190, 600, "العنق", "#6B4A2E") + arrow(190, 565, 205, 495, "#6B4A2E", 5)
    save("leaves-2", b + finish())

    # 3 خطوات الرسم
    b = board()
    for i in range(4):
        x = 80 + i*265
        b += panel(x, 110, 245, 560) + num(x+122, 150, str(i+1))
        cx, cy = x+60, 520
        lp = leaf_path(170, 58, "oval" if i < 4 else "serrated")
        mid = f'<path d="M{cx} {cy} Q{cx+70} {cy-120} {cx+150} {cy-300}" stroke="#4A4038" stroke-width="5" fill="none" filter="url(#pen)"/>'
        b += mid
        if i >= 1:
            b += g(f'<path d="{lp if i<3 else leaf_path(170,58,"serrated")}" fill="{"none" if i<3 else linear([(0,"#B9DD7A"),(1,"#4E8A2E")],0,0,0,1)}" stroke="#4A4038" stroke-width="5" filter="url(#pen)"/>', cx+5, cy-15, 1.15, -62)
        if i >= 2:
            for k in range(1, 5):
                t = k/5; px, py = cx+5+170*1.15*t*math.cos(math.radians(-62)), cy-15+170*1.15*t*math.sin(math.radians(-62))
                b += f'<path d="M{px:.0f} {py:.0f} l38 -30 M{px:.0f} {py:.0f} l-18 -46" stroke="#4A4038" stroke-width="4" filter="url(#pen)"/>'
        if i >= 3:
            b += f'<path d="M{cx+5} {cy-15} l-25 50" stroke="#4E8A2E" stroke-width="8" stroke-linecap="round"/>'
    b += tag(200, 640, "العرق", "#4A4038", 22) + tag(465, 640, "الشكل", "#4A4038", 22) + tag(730, 640, "العروق الفرعية", "#4A4038", 22) + tag(995, 640, "العنق والحافة", "#4A4038", 22)
    save("leaves-3", b + finish())

    # 4 تلوين الورقة
    b = board()
    b += panel(90, 100, 330, 600) + panel(440, 100, 330, 600) + panel(790, 100, 330, 600)
    b += leaf(150, 480, 260, 90, -60, "#D8F09A", "#2F6B3A")
    b += leaf(500, 480, 260, 95, -60, "#F7D26A", "#B3261E", kind="serrated")
    # crayon rubbing
    rub = "".join(f'<path d="M{820+k*14} 560 l120 -260" stroke="#E7864A" stroke-width="9" opacity=".55" stroke-linecap="round"/>' for k in range(18))
    b += f'<g clip-path="{clip("M" + leaf_path(250, 85, "oval")[1:])}" >{""}</g>'
    lp = leaf_path(250, 88, "oval")
    cid = clip(lp)
    b += g(f'<g clip-path="{cid}">' + "".join(f'<path d="M{-20+k*14} 120 l60 -260" stroke="#E7864A" stroke-width="9" opacity=".6" stroke-linecap="round" filter="url(#pen)"/>' for k in range(22)) +
           f'<path d="M0 0 Q125 -5 250 0" stroke="#8A3A1E" stroke-width="6" fill="none"/>' + "".join(f'<path d="M{40*k} 0 q20 -30 40 -60 M{40*k} 0 q20 30 40 60" stroke="#8A3A1E" stroke-width="4" fill="none"/>' for k in range(1, 6)) + '</g>', 840, 480, r=-60)
    b += g('<rect x="0" y="0" width="120" height="36" rx="8" fill="#E7864A"/><rect x="0" y="0" width="120" height="10" fill="#fff" opacity=".3"/><rect x="20" y="0" width="70" height="36" fill="#fff" opacity=".35"/>', 950, 560, r=-30)
    b += tag(255, 670, "الربيع: درجات الأخضر", "#2F6B3A", 22) + tag(605, 670, "الخريف: أصفر وأحمر", "#B3261E", 22) + tag(955, 670, "طباعة الملمس", "#C2552B", 22)
    save("leaves-4", b + finish())


def L_geo():
    # cover: روشان خشبي بزخرفة هندسية والضوء يدخل منه
    b = '<rect width="1200" height="800" fill="#2A1A10"/>'
    b += f'<rect x="0" y="0" width="1200" height="800" fill="{linear([(0,"#5A3A22"),(1,"#2A1A10")],0,0,0,1)}"/>'
    frame = '<rect x="160" y="60" width="880" height="680" rx="14" fill="#6B4226"/>'
    inner = tile_field(200, 100, 8, 6, 100, "#E8C27A", "#C99A4E", "#2E7F92", bg="#FFE9B8", line="#5B3517")
    cid = clip("M200 100 H1000 V700 H200 Z")
    b += f'<rect x="170" y="74" width="880" height="680" rx="14" fill="#000" opacity=".5" filter="url(#soft)"/>' + frame
    b += f'<g clip-path="{cid}">{inner}<rect x="200" y="100" width="800" height="600" fill="{radial("#FFF7DA","#FFE3A0","#C9902E",.3,.25,.95)}" opacity=".35"/></g>'
    b += '<rect x="200" y="100" width="800" height="600" fill="#000" filter="url(#grain)" opacity=".5"/>'
    b += f'<rect x="160" y="60" width="880" height="680" rx="14" fill="none" stroke="#3E2414" stroke-width="10"/><rect x="190" y="90" width="820" height="620" fill="none" stroke="#3E2414" stroke-width="8"/>'
    b += '<path d="M0 800 L380 700 L820 700 L1200 800 Z" fill="#FFE3A0" opacity=".12"/>'
    save("geo", b + '<rect width="1200" height="800" fill="url(#vig)"/>')

    # 1 ما الزخرفة الهندسية
    b = board()
    b += panel(90, 100, 500, 600) + panel(620, 100, 490, 600)
    cid = clip("M130 140 H550 V600 H130 Z")
    b += f'<g clip-path="{cid}">{tile_field(130, 140, 5, 5, 92, "#2E7F92", "#E7A532", "#C2552B", bg="#F6EEDC")}</g>'
    # mosque window/arch with pattern
    arch = "M700 640 V330 A165 165 0 0 1 1030 330 V640 Z"
    cid2 = clip(arch)
    b += f'<path d="{arch}" fill="#6B4226" transform="translate(-14 -14) scale(1.0)"/>'
    b += f'<g clip-path="{cid2}">{tile_field(690, 160, 4, 6, 85, "#E8C27A", "#C99A4E", "#2E7F92", bg="#FFE9B8", line="#5B3517")}</g>'
    b += f'<path d="{arch}" fill="none" stroke="#5B3517" stroke-width="14"/>'
    b += tag(340, 670, "تكرار بنظام", "#2E7F92") + tag(865, 670, "على النوافذ والأبواب", "#8A5A1E", 24)
    save("geo-1", b + finish())

    # 2 الأشكال الأساسية
    b = board()
    shapes = [("المربع", lambda x, y: f'<rect x="{x-75}" y="{y-75}" width="150" height="150" fill="{linear([(0,"#7FD0DF"),(1,"#2E7F92")],0,0,1,1)}" stroke="#174A57" stroke-width="4"/>'),
              ("المثلث", lambda x, y: f'<polygon points="{reg_poly(x, y+15, 95, 3)}" fill="{linear([(0,"#F5B48A"),(1,"#C2552B")],0,0,0,1)}" stroke="#7A2E14" stroke-width="4"/>'),
              ("الدائرة", lambda x, y: f'<circle cx="{x}" cy="{y}" r="80" fill="{radial("#FFE08A","#E7A532","#9A6A0E")}" stroke="#7A5208" stroke-width="4"/>'),
              ("المعيّن", lambda x, y: f'<polygon points="{reg_poly(x, y, 95, 4)}" fill="{linear([(0,"#B99AD8"),(1,"#6B3E8E")],0,0,1,1)}" stroke="#3E1F5A" stroke-width="4"/>'),
              ("المسدس", lambda x, y: f'<polygon points="{reg_poly(x, y, 88, 6, 0)}" fill="{linear([(0,"#A8D88A"),(1,"#2F8F5B")],0,0,1,1)}" stroke="#1C5A36" stroke-width="4"/>'),
              ("النجمة الثمانية", lambda x, y: f'<rect x="{x-62}" y="{y-62}" width="124" height="124" fill="none" stroke="#C2552B" stroke-width="3" stroke-dasharray="7 6"/><rect x="{x-62}" y="{y-62}" width="124" height="124" fill="none" stroke="#2E7F92" stroke-width="3" stroke-dasharray="7 6" transform="rotate(45 {x} {y})"/>' + oct_star(x, y, 88, "#E8C27A", "#5B3517", 4).replace('fill="#E8C27A"', f'fill="{linear([(0,"#F6DCA0"),(1,"#C99A4E")],0,0,1,1)}" fill-opacity=".85"'))]
    for i, (t, f) in enumerate(shapes):
        x = 230 + (i % 3)*370; y = 245 + (i//3)*305
        b += panel(x-160, y-135, 320, 285) + f'<g transform="translate(6 10)" opacity=".25" filter="url(#soft2)">{f(x, y)}</g>' + f(x, y) + tag(x, y+122, t, "#2E5E73", 24)
    save("geo-2", b + finish())

    # 3 الوحدة الزخرفية والتكرار
    b = board()
    def unit(x, y, s, flip=False, mirror=False):
        tr = f"translate({x} {y})" + (" rotate(180)" if flip else "") + (" scale(-1 1)" if mirror else "")
        return (f'<g transform="{tr}"><polygon points="{-s},{s} 0,{-s} {s},{s}" fill="#2E7F92"/><circle cx="{s*.5}" cy="{-s*.55}" r="{s*.3}" fill="#E7A532"/>'
                f'<rect x="{-s*.6}" y="{s*.35}" width="{s*.45}" height="{s*.45}" fill="#C2552B"/></g>')
    rows = [("تكرار عادي", lambda k: unit(0, 0, 40)), ("تكرار متبادل", lambda k: unit(0, 0, 40, flip=k % 2 == 1)), ("تكرار متناظر", lambda k: unit(0, 0, 40, mirror=k % 2 == 1))]
    for r, (t, f) in enumerate(rows):
        y = 150 + r*200
        b += panel(90, y-60, 1020, 170)
        for k in range(8):
            b += f'<g transform="translate({190+k*100} {y+25})">{f(k)}</g>'
        b += tag(1000, y+92, t, "#6B3E8E", 22)
    b += f'<path d="M190 {550+25} " />'
    b += '<path d="M640 470 V650" stroke="#C2552B" stroke-width="3" stroke-dasharray="8 6"/>'[0:0]
    b += tag(260, 720, "الوحدة الزخرفية", "#2E7F92", 22) + arrow(260, 690, 190, 205, "#2E7F92", 4)
    save("geo-3", b + finish())

    # 4 أدوات الرسم الدقيق
    b = room(110, 20)
    gp = '<rect x="250" y="140" width="700" height="520" fill="url(#paper)"/>' + "".join(f'<path d="M{250+i*35} 140 V660" stroke="#9CC3D6" stroke-width="1.4"/>' for i in range(21)) + "".join(f'<path d="M250 {140+j*35} H950" stroke="#9CC3D6" stroke-width="1.4"/>' for j in range(15))
    b += '<rect x="265" y="158" width="700" height="520" fill="#3A220F" opacity=".35" filter="url(#soft)"/>' + gp
    b += f'<g filter="url(#pen)">{oct_star(600, 400, 175, "none", "#6B6157", 2.5)}<circle cx="600" cy="400" r="175" fill="none" stroke="#9A8F84" stroke-width="2"/><path d="M425 400 H775 M600 225 V575 M476 276 L724 524 M724 276 L476 524" stroke="#B5ABA0" stroke-width="1.6"/></g>'
    b += oct_star(600, 400, 175, "#F2D49B", "#5B3517", 3).replace('fill="#F2D49B"', 'fill="#F2D49B" fill-opacity=".8"') + oct_star(600, 400, 70, "#2E7F92", "#5B3517", 3)
    b += ruler(120, 600, 520, -12) + compass(890, 220, 1.0, 26) + graphite(150, 250, 220, 25)
    b += tag(310, 730, "المسطرة", "#8A5A1E", 24) + tag(960, 560, "الفرجار", "#2F3A45", 24) + tag(800, 110, "ورق المربعات", "#2E7F92", 24)
    save("geo-4", b + finish())


def diag_grid(cx, cy, s, stage, colors=None):
    h = s/2
    out = f'<rect x="{cx-h}" y="{cy-h}" width="{s}" height="{s}" fill="none" stroke="#2B2420" stroke-width="5"/>'
    if stage >= 1:
        out += f'<path d="M{cx-h} {cy-h} L{cx+h} {cy+h} M{cx+h} {cy-h} L{cx-h} {cy+h}" stroke="#C2552B" stroke-width="3"/>'
    if stage >= 2:
        out += f'<path d="M{cx} {cy-h} V{cy+h} M{cx-h} {cy} H{cx+h}" stroke="#2E7F92" stroke-width="3"/>'
    if stage >= 3:
        out += f'<circle cx="{cx}" cy="{cy}" r="{h*.86}" fill="none" stroke="#6B3E8E" stroke-width="3"/>'
        for i in range(8):
            a = math.radians(-90+i*45)
            out += f'<circle cx="{cx+h*.86*math.cos(a):.1f}" cy="{cy+h*.86*math.sin(a):.1f}" r="7" fill="#6B3E8E"/>'
    if stage >= 4:
        r = h*.86
        pts = [(cx+r*math.cos(math.radians(-90+i*45)), cy+r*math.sin(math.radians(-90+i*45))) for i in range(8)]
        d = "M" + " L".join(f"{pts[(i*3) % 8][0]:.1f} {pts[(i*3) % 8][1]:.1f}" for i in range(9))
        out += f'<path d="{d}" fill="{colors or "none"}" fill-rule="nonzero" stroke="#2B2420" stroke-width="5" stroke-linejoin="round"/>'
    return out

def colored_star(cx, cy, r, c1, c2, c3):
    pts = [(cx+r*math.cos(math.radians(-90+i*45)), cy+r*math.sin(math.radians(-90+i*45))) for i in range(8)]
    d = "M" + " L".join(f"{pts[(i*3) % 8][0]:.1f} {pts[(i*3) % 8][1]:.1f}" for i in range(9)) + " Z"
    # النقاط الداخلية للنجمة (تقاطعات)
    ri = r*math.cos(math.radians(67.5))/math.cos(math.radians(22.5))
    inner = [(cx+ri*math.cos(math.radians(-67.5+i*45)), cy+ri*math.sin(math.radians(-67.5+i*45))) for i in range(8)]
    out = f'<circle cx="{cx}" cy="{cy}" r="{r*1.08}" fill="{c3}" opacity=".35"/>'
    for i in range(8):
        p, q, n = inner[i-1], pts[i], inner[i]
        out += f'<polygon points="{p[0]:.1f},{p[1]:.1f} {q[0]:.1f},{q[1]:.1f} {n[0]:.1f},{n[1]:.1f} {cx},{cy}" fill="{c1 if i % 2 == 0 else c2}" stroke="#2B2420" stroke-width="3" stroke-linejoin="round"/>'
    out += f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in inner)}" fill="{c3}" stroke="#2B2420" stroke-width="3"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{ri*.35}" fill="#FFF6E0" stroke="#2B2420" stroke-width="3"/>'
    return out

def L_diag():
    b = room(150, 25)
    b += '<rect x="315" y="125" width="600" height="600" fill="#3A220F" opacity=".35" filter="url(#soft)"/><rect x="300" y="110" width="600" height="600" fill="url(#paper)"/><rect x="300" y="110" width="600" height="600" fill="#000" filter="url(#ptex)"/>'
    b += f'<g filter="url(#pen)">{diag_grid(600, 410, 480, 3)}</g>'
    b += colored_star(600, 410, 206, "#2E7F92", "#E7A532", "#C2552B").replace('opacity=".35"', 'opacity="0"')
    b += compass(760, 160, 1.0, 22) + ruler(40, 720, 420, -8) + graphite(940, 620, 200, -150)
    save("diag", b + finish())

    b = board()
    b += panel(110, 100, 470, 600) + panel(620, 100, 470, 600)
    b += f'<rect x="185" y="175" width="320" height="320" fill="{linear([(0,"#FDF6E6"),(1,"#F2E4C8")],0,0,1,1)}" stroke="#2B2420" stroke-width="5"/>'
    b += '<path d="M185 175 L505 495" stroke="#C2552B" stroke-width="7" stroke-linecap="round"/><path d="M505 175 L185 495" stroke="#C2552B" stroke-width="7" stroke-linecap="round" opacity=".55"/><circle cx="345" cy="335" r="10" fill="#2B2420"/>'
    b += f'<circle cx="855" cy="335" r="165" fill="{linear([(0,"#FDF6E6"),(1,"#F2E4C8")],0,0,1,1)}" stroke="#2B2420" stroke-width="5"/><path d="M690 335 H1020" stroke="#2E7F92" stroke-width="7" stroke-linecap="round"/><circle cx="855" cy="335" r="10" fill="#2B2420"/>'
    b += tag(345, 580, "قطر المربع", "#C2552B") + tag(855, 580, "قطر الدائرة", "#2E7F92") + tag(345, 645, "زاوية ← زاوية", "#6B5A48", 22) + tag(855, 645, "يمرّ بالمركز", "#6B5A48", 22)
    save("diag-1", b + finish())

    b = board()
    cx, cy, h = 600, 380, 270
    corners = [(cx, cy-h), (cx+h, cy-h), (cx+h, cy), (cx+h, cy+h), (cx, cy+h), (cx-h, cy+h), (cx-h, cy), (cx-h, cy-h)]
    for i in range(8):
        p, q = corners[i], corners[(i+1) % 8]
        b += f'<polygon points="{cx},{cy} {p[0]},{p[1]} {q[0]},{q[1]}" fill="{"#2E7F92" if i % 2 == 0 else "#F2D49B"}" stroke="#2B2420" stroke-width="3"/>'
        mx, my = (cx+p[0]+q[0])/3, (cy+p[1]+q[1])/3
        b += text(mx, my+12, str(i+1), 34, "#fff" if i % 2 == 0 else "#7A5208")
    b += f'<rect x="{cx-h}" y="{cy-h}" width="{2*h}" height="{2*h}" fill="none" stroke="#2B2420" stroke-width="6"/>'
    b += tag(600, 712, "قطران + محوران = ٨ مثلثات متساوية", "#2E5E73", 26)
    save("diag-2", b + finish())

    b = board()
    for i in range(4):
        x = 80 + i*265
        b += panel(x, 110, 245, 560) + num(x+122, 150, str(i+1))
        b += f'<g filter="url(#pen)">{diag_grid(x+122, 400, 190, [1, 2, 3, 4][i] if i < 3 else 4)}</g>'
        if i == 0:
            b = b.replace('', '')
    b += tag(202, 630, "المربع والقطران", "#4A4038", 20) + tag(467, 630, "المحوران", "#4A4038", 20) + tag(732, 630, "دائرة ونقاط", "#4A4038", 20) + tag(997, 630, "صل كل ثالثة", "#4A4038", 20)
    save("diag-3", b + finish())

    b = board()
    b += colored_star(420, 400, 260, "#2E7F92", "#E7A532", "#C2552B")
    for i, (c, t) in enumerate([("#2E7F92", "لون ١"), ("#E7A532", "لون ٢"), ("#C2552B", "لون ٣")]):
        y = 230 + i*130
        b += f'<circle cx="{830}" cy="{y}" r="40" fill="{c}" stroke="#2B2420" stroke-width="3"/>' + text(930, y+12, t, 34)
    b += tag(900, 640, "المتقابل باللون نفسه", "#2E5E73", 24)
    b += brush(760, 690, 170, -20, "#2462A8", paint="#E7A532")
    save("diag-4", b + finish())


def stamp_print(x, y, kind, col, s=1, rot=0):
    if kind == "star":
        body = f'<polygon points="{star_pts(0, 0, 38, 16, 5)}" fill="{col}"/>'
    elif kind == "circle":
        body = f'<circle r="32" fill="none" stroke="{col}" stroke-width="10"/>'
    elif kind == "pepper":
        body = f'<path d="M-36 0 C-38 -30 -12 -38 0 -26 C12 -38 38 -30 36 0 C34 30 12 38 0 32 C-12 38 -34 30 -36 0 Z" fill="none" stroke="{col}" stroke-width="9"/><path d="M0 -26 V28 M-30 -5 C-15 0 -8 10 0 28 M30 -5 C15 0 8 10 0 28" stroke="{col}" stroke-width="5" fill="none"/>'
    elif kind == "leaf":
        body = f'<path d="{leaf_path(90, 30, "oval")}" fill="{col}" transform="translate(-45 0)"/>' + "".join(f'<path d="M{-45+k*15} 0 l12 -16 M{-45+k*15} 0 l12 16" stroke="#FFFDF7" stroke-width="3"/>' for k in range(1, 6)) + '<path d="M-45 0 H43" stroke="#FFFDF7" stroke-width="3"/>'
    elif kind == "sponge":
        body = f'<rect x="-36" y="-26" width="72" height="52" rx="6" fill="{col}" filter="url(#sponge)"/>'
    elif kind == "string":
        body = f'<path d="M-36 -20 q12 -14 24 0 t24 0 t24 0 M-36 0 q12 -14 24 0 t24 0 t24 0 M-36 20 q12 -14 24 0 t24 0 t24 0" stroke="{col}" stroke-width="5" fill="none"/>'
    else:  # cardboard
        body = "".join(f'<rect x="{-36+k*12}" y="-30" width="7" height="60" fill="{col}"/>' for k in range(7))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#ink)" opacity=".92">{body}</g>'

def potato_stamp(x, y, s=1, rot=0, paint="#2462A8"):
    return g(shadow(10, 52, 95, 18, .35) +
             f'<ellipse cx="0" cy="18" rx="92" ry="52" fill="{radial("#D9B07A","#A9773E","#6B4A22",.4,.3,.8)}"/>'
             f'<ellipse cx="0" cy="0" rx="90" ry="48" fill="{radial("#FFF4C8","#F2DE9A","#D8BE6A",.4,.4,.8)}"/>'
             + "".join(f'<circle cx="{a}" cy="{b}" r="3" fill="#E6CF86"/>' for a, b in ((-50, -10), (30, 20), (55, -18), (-20, 25))) +
             f'<polygon points="{star_pts(0, 0, 36, 15, 5)}" fill="{paint}" transform="translate(0 -4)"/><polygon points="{star_pts(0, 0, 36, 15, 5)}" fill="#fff" opacity=".18" transform="translate(-2 -7)"/>', x, y, s, rot)

def L_print():
    b = room(180, 30)
    # paper with printed rows
    b += '<rect x="340" y="250" width="620" height="430" fill="#3A220F" opacity=".35" filter="url(#soft)" transform="rotate(-3 650 465)"/>'
    pr = '<rect x="320" y="230" width="620" height="430" fill="url(#paper)"/>'
    cols = ["#2462A8", "#E7A532", "#C2552B"]
    for r in range(4):
        for c in range(6):
            pr += stamp_print(380+c*100, 290+r*100, "star" if r % 2 == 0 else "circle", cols[(r+c) % 3], .95, c*7)
    pr += '<rect x="320" y="230" width="620" height="430" fill="#000" filter="url(#ptex)"/>'
    b += f'<g transform="rotate(-3 630 445)">{pr}</g>'
    b += potato_stamp(170, 560, 1.1, -12) + paint_pot(170, 380, "#2462A8") + paint_pot(1060, 360, "#E7A532") + paint_pot(1080, 520, "#C2552B")
    b += brush(980, 690, 160, -25, "#2F8F5B", paint="#2462A8")
    save("print", b + finish())

    b = board()
    b += panel(100, 120, 440, 560) + panel(660, 120, 440, 560)
    b += potato_stamp(320, 330, 1.3, 0)
    b += arrow(560, 400, 650, 400, "#C2552B", 9)
    for c in range(3):
        for r in range(3):
            b += stamp_print(760+c*100, 280+r*110, "star", "#2462A8", 1.05, (c+r)*9)
    b += tag(320, 600, "القالب", "#8A5A1E") + tag(880, 640, "الأثر المطبوع", "#2462A8")
    save("print-1", b + finish())

    b = board()
    items = [("نصف بطاطس", "star", "#2462A8"), ("شريحة فلفل", "pepper", "#2F8F5B"), ("ورقة شجر", "leaf", "#C2552B"),
             ("إسفنج", "sponge", "#6B3E8E"), ("غطاء قارورة", "circle", "#E7A532"), ("خيط ملفوف", "string", "#2E7F92"), ("كرتون مضلّع", "card", "#8A5A34")]
    for i, (t, k, c) in enumerate(items):
        x = 175 + (i % 4)*285; y = 220 + (i//4)*290
        b += panel(x-125, y-110, 250, 260)
        for j in range(3):
            b += stamp_print(x-70+j*70, y-10+(j % 2)*20, k, c, .8, j*12)
        b += tag(x, y+122, t, "#4A3A2E", 22)
    b += potato_stamp(1035, 540, .9, -10, "#2462A8")
    save("print-2", b + finish())

    b = board()
    for i in range(4):
        x = 80 + i*265
        b += panel(x, 110, 245, 560) + num(x+122, 150, str(i+1))
    b += potato_stamp(202, 420, .85, 0, "#F0E6C0") + brush(150, 330, 110, 30, "#C0392B", paint="#2462A8") + paint_pot(202, 560, "#2462A8", .8)
    b += f'<rect x="380" y="520" width="200" height="110" fill="url(#paper)" stroke="#D8CBB6"/>' + potato_stamp(467, 440, .85, 180) + arrow(467, 300, 467, 370, "#C2552B", 7)
    b += f'<rect x="645" y="520" width="200" height="110" fill="url(#paper)" stroke="#D8CBB6"/>' + stamp_print(745, 575, "star", "#2462A8", 1.1) + potato_stamp(732, 330, .85, 180) + arrow(732, 450, 732, 390, "#C2552B", 7)
    b += f'<rect x="910" y="230" width="200" height="420" fill="url(#paper)" stroke="#D8CBB6"/>'
    for r in range(4):
        for c in range(2):
            b += stamp_print(960+c*95, 285+r*100, "star", ["#2462A8", "#E7A532"][(r+c) % 2], .9)
    b += tag(202, 640, "لوّن القالب", "#4A4038", 20) + tag(467, 660, "اضغط بثبات", "#4A4038", 20) + tag(732, 660, "ارفعه مستقيماً", "#4A4038", 20) + tag(1010, 690, "كرّر بنظام", "#4A4038", 20)
    save("print-3", b + finish())

    b = board()
    tiles = ["افرش جريدة", "البس مريلة", "لون قليل", "اسأل الكبار", "نظّف مكانك"]
    for i, t in enumerate(tiles):
        x = 90 + i*208
        b += panel(x, 150, 190, 470) + tag(x+95, 590, t, "#2F6B3A", 20)
    # newspaper
    b += f'<rect x="110" y="250" width="150" height="190" fill="#E8E4DA" stroke="#B8B2A8" stroke-width="2" transform="rotate(-6 185 345)"/>' + "".join(f'<path d="M125 {275+k*18} h{120 if k%3 else 60}" stroke="#9A948A" stroke-width="5" transform="rotate(-6 185 345)"/>' for k in range(9))
    # apron
    b += f'<path d="M340 260 h50 l10 40 c20 0 30 10 30 30 v150 c0 15 -10 20 -20 20 h-90 c-10 0 -20 -5 -20 -20 v-150 c0 -20 10 -30 30 -30 Z" fill="{linear([(0,"#7FC4D0"),(1,"#2E7F92")],0,0,0,1)}"/><path d="M345 260 q20 -40 40 0" stroke="#174A57" stroke-width="6" fill="none"/><rect x="335" y="380" width="60" height="45" rx="6" fill="#174A57" opacity=".4"/>'
    b += stamp_print(500, 300, "circle", "#C2552B", .8) + brush(470, 420, 110, -30, "#2462A8", paint="#C2552B") + '<path d="M520 380 l30 30 m0 -30 l-30 30" stroke="#B3261E" stroke-width="0"/>'
    # knife + adult hand symbol
    b += g('<rect x="0" y="-8" width="70" height="16" rx="6" fill="#4B3621"/><path d="M70 -9 L170 -4 C175 0 170 8 160 9 L70 9 Z" fill="#C9D1D8"/><path d="M70 -9 L170 -4 L165 -1 L70 -2 Z" fill="#fff" opacity=".6"/>', 650, 380, r=-30)
    b += '<circle cx="770" cy="270" r="28" fill="#F2B632"/>' + text(770, 282, "!", 36, "#7A5208")
    # sink/water + sponge
    b += f'<path d="M880 340 h140 l-10 120 h-120 Z" fill="{linear([(0,"#E6EEF2"),(1,"#A9B9C2")],0,0,0,1)}"/><path d="M950 270 v40 h20" stroke="#8A969E" stroke-width="10" fill="none"/>'
    b += '<path d="M965 320 q-5 15 0 25" stroke="#7FC4D0" stroke-width="6" fill="none"/>' + f'<rect x="905" y="400" width="70" height="40" rx="8" fill="#F2C230" filter="url(#sponge)"/>'
    save("print-4", b + finish())


def L_fg():
    b = room(160, 25)
    b += '<rect x="215" y="135" width="780" height="560" fill="#3A220F" opacity=".38" filter="url(#soft)"/>'
    pr = '<rect x="200" y="120" width="780" height="560" fill="url(#paper)"/>'
    A, B = "#2462A8", "#E7864A"
    for r in range(4):
        for c in range(5):
            x, y = 200+c*156, 120+r*140
            pos = (r+c) % 2 == 0
            col = A if r % 2 == 0 else B
            if pos:
                pr += f'<path d="{fish_d(x+78, y+70, 58)}" fill="{col}" filter="url(#ink)"/>' + fish_eye(x+78, y+70, 58, "#FFFDF7")
            else:
                pr += f'<g filter="url(#ink)"><path d="M{x+8} {y+8} h140 v124 h-140 Z {fish_d(x+78, y+70, 58)}" fill="{col}" fill-rule="evenodd"/></g>'
    pr += '<rect x="200" y="120" width="780" height="560" fill="#000" filter="url(#ptex)"/>'
    b += pr
    b += f'<g transform="translate(1000 520) rotate(18)"><rect x="-10" y="-10" width="170" height="130" fill="#3A220F" opacity=".3" filter="url(#soft2)"/><rect x="-20" y="-20" width="170" height="130" fill="#C9A26A"/><path d="{fish_d(65, 45, 52)}" fill="#B08650" stroke="#8A6534" stroke-width="2"/></g>'
    b += brush(80, 700, 170, -20, "#2462A8", paint="#E7864A")
    save("fg", b + finish())

    b = board()
    b += f'<rect x="250" y="130" width="700" height="480" rx="14" fill="{linear([(0,"#BFE3F2"),(1,"#5FAFC9")],0,0,0,1)}"/>'
    b += "".join(f'<circle cx="{c[0]}" cy="{c[1]}" r="{c[2]}" fill="#fff" opacity=".5"/>' for c in ((330, 200, 10), (360, 260, 6), (870, 520, 12), (900, 470, 7)))
    b += '<path d="M260 560 q40 -60 60 0 q20 -70 50 0" stroke="#2F8F5B" stroke-width="10" fill="none"/>'
    b += f'<path d="{fish_d(600, 370, 190)}" fill="{linear([(0,"#FFB37A"),(1,"#D2552B")],0,0,0,1)}" stroke="#8A2E14" stroke-width="5"/>' + fish_eye(600, 370, 190)
    b += f'<circle cx="{600-190*.55}" cy="{370-190*.12}" r="7" fill="#2B2420"/>'
    b += tag(600, 380+10, "الشكل", "#8A2E14").replace('fill="#8A2E14"', 'fill="#8A2E14" opacity=".92"', 1)
    b += tag(1030, 250, "الأرضية", "#174A57") + arrow(1030, 280, 900, 300, "#174A57", 5)
    save("fg-1", b + finish())

    b = board()
    b += panel(100, 110, 480, 520) + panel(620, 110, 480, 520)
    b += f'<rect x="150" y="160" width="380" height="380" fill="#FFFDF7"/><path d="{fish_d(340, 350, 140)}" fill="#2462A8" filter="url(#ink)"/>' + fish_eye(340, 350, 140)
    b += f'<g filter="url(#ink)"><path d="M670 160 h380 v380 h-380 Z {fish_d(860, 350, 140)}" fill="#2462A8" fill-rule="evenodd"/></g>' + fish_eye(860, 350, 140, "#2462A8")
    b += tag(340, 600, "طباعة موجبة", "#2462A8") + tag(860, 600, "طباعة سالبة", "#C2552B")
    b += text(340, 700, "الشكل ملوّن", 26, "#6B5A48", "normal") + text(860, 700, "الأرضية ملوّنة", 26, "#6B5A48", "normal")
    save("fg-2", b + finish())

    b = board()
    card = linear([(0, "#D9B77E"), (1, "#B08650")], 0, 0, 1, 1)
    b += f'<rect x="130" y="180" width="380" height="300" fill="{card}" stroke="#8A6534" stroke-width="3"/><path d="{fish_d(320, 330, 120)}" fill="none" stroke="#3B2A1E" stroke-width="4" stroke-dasharray="10 7"/>'
    # scissors
    b += g('<circle cx="-30" cy="-18" r="22" fill="none" stroke="#C2552B" stroke-width="10"/><circle cx="-30" cy="22" r="22" fill="none" stroke="#C2552B" stroke-width="10"/><path d="M-10 -10 L110 18 M-10 10 L110 -18" stroke="#9AA4AC" stroke-width="12" stroke-linecap="round"/><circle cx="8" cy="0" r="6" fill="#555"/>', 470, 520, r=-25)
    b += arrow(540, 330, 640, 330, "#C2552B", 8)
    b += f'<g transform="translate(700 150)"><rect x="8" y="10" width="360" height="200" fill="#3A220F" opacity=".25" filter="url(#soft2)"/><rect width="360" height="200" fill="#8A6534"/><path d="{fish_d(180, 100, 115)}" fill="{card}" stroke="#6B4A22" stroke-width="3"/></g>'
    b += f'<g transform="translate(700 400)"><rect x="8" y="10" width="360" height="220" fill="#3A220F" opacity=".25" filter="url(#soft2)"/><path d="M0 0 h360 v220 h-360 Z {fish_d(180, 110, 115)}" fill="{card}" fill-rule="evenodd" stroke="#6B4A22" stroke-width="3"/></g>'
    b += tag(320, 580, "ارسم وقصّ بعناية", "#8A5A1E", 24) + tag(880, 120, "قالب الشكل", "#2462A8", 24) + tag(880, 680, "قالب الأرضية", "#C2552B", 24)
    save("fg-3", b + finish())

    b = board()
    A, B = "#2462A8", "#E7864A"
    for r in range(4):
        for c in range(6):
            x, y = 120+c*160, 100+r*150
            col = A if (r+c) % 2 == 0 else B
            if (r+c) % 2 == 0:
                b += f'<rect x="{x}" y="{y}" width="150" height="140" fill="#FFFDF7"/><path d="{fish_d(x+75, y+70, 55)}" fill="{col}" filter="url(#ink)"/>' + fish_eye(x+75, y+70, 55)
            else:
                b += f'<g filter="url(#ink)"><path d="M{x} {y} h150 v140 h-150 Z {fish_d(x+75, y+70, 55)}" fill="{col}" fill-rule="evenodd"/></g>' + fish_eye(x+75, y+70, 55, col)
    b += tag(600, 728, "بالتبادل مثل رقعة الشطرنج", "#2E5E73", 26)
    save("fg-4", b + finish())


def L_coil():
    b = room(190, 30)
    prof = lambda t: 95 + 60*math.sin(math.pi*min(1, t*1.15)) - 20*t
    b += coil_pot(560, 650, 13, 30, prof)
    b += coil_stroke("M150 700 C230 690 300 705 380 695", 30) + coil_stroke("M130 620 C210 600 300 625 360 610", 30)
    b += coil_stroke(spiral_d(930, 640, 3.2, 26), 24)
    b += clay_lump(1000, 470, 75)
    b += g(f'<rect x="0" y="-7" width="140" height="14" rx="7" fill="#A9773E"/><path d="M140 -10 L190 0 L140 10 Z" fill="#C9D1D8"/>', 720, 700, r=-10)
    b += f'<rect x="0" y="0" width="1200" height="800" fill="#000" opacity="0"/>'
    save("coil", b + finish())

    b = board()
    for i in range(3):
        x = 90 + i*350
        b += panel(x, 130, 330, 520)
    b += clay_lump(255, 380, 95) + '<path d="M180 250 q20 -30 40 0 q20 30 40 0" stroke="#4A90B8" stroke-width="6" fill="none"/>' + text(310, 240, "+ ماء", 26, "#4A90B8")
    b += arrow(430, 390, 480, 390, "#C2552B", 7) + arrow(780, 390, 830, 390, "#C2552B", 7)
    # kiln
    b += f'<rect x="510" y="250" width="240" height="280" rx="18" fill="{linear([(0,"#8A969E"),(1,"#4A545B")])}"/><rect x="545" y="300" width="170" height="150" rx="10" fill="#2B1A10"/><rect x="555" y="310" width="150" height="130" rx="8" fill="{radial("#FFE08A","#F08A24","#8A2E14",.5,.6,.7)}"/>'
    b += coil_pot(630, 430, 4, 22, lambda t: 40-6*t, ("#F7C08A", "#E07A3E", "#A84A1E"))
    b += coil_pot(950, 520, 9, 30, lambda t: 80+40*math.sin(math.pi*t), ("#D88A5A", "#A8552A", "#6B2E14"))
    b += tag(255, 610, "طين لين", "#8A4424") + tag(630, 610, "الحرق في الفرن", "#4A545B", 24) + tag(950, 610, "خزف صلب", "#6B2E14")
    save("coil-1", b + finish())

    b = board()
    for i in range(3):
        x = 90 + i*350
        b += panel(x, 130, 330, 520) + num(x+165, 175, str(i+1))
    b += clay_lump(255, 400, 85)
    # hands rolling: two simplified palms over coil
    b += coil_stroke("M480 450 L740 450", 34)
    for hx in (530, 690):
        b += f'<path d="M{hx-55} 420 C{hx-60} 360 {hx+60} 360 {hx+55} 420 Z" fill="{linear([(0,"#E9BE96"),(1,"#C4906A")],0,0,0,1)}" stroke="#A8724E" stroke-width="3"/>'
    b += arrow(600, 520, 500, 520, "#C2552B", 5) + arrow(620, 520, 720, 520, "#C2552B", 5)
    for k in range(4):
        b += coil_stroke(f"M840 {300+k*60} C900 {290+k*60} 980 {310+k*60} 1060 {300+k*60}", 26)
    b += f'<path d="M820 520 C900 500 1000 540 1080 515 L1080 600 L820 600 Z" fill="#CFE3E8" opacity=".75"/>'
    b += tag(255, 610, "كرة طين", "#8A4424") + tag(610, 610, "دحرج من الوسط", "#8A4424", 24) + tag(950, 630, "غطّها بقماش مبلل", "#2E7F92", 22)
    save("coil-2", b + finish())

    b = board()
    for i in range(4):
        x = 80 + i*265
        b += panel(x, 110, 245, 560) + num(x+122, 150, str(i+1))
    b += coil_stroke(spiral_d(202, 420, 3, 20), 20)
    b += f'<ellipse cx="467" cy="430" rx="95" ry="38" fill="{radial(*CLAY)}"/>' + "".join(f'<path d="M{400+k*16} {415+(k%2)*10} l12 18" stroke="#6B2E14" stroke-width="3"/>' for k in range(8)) + brush(420, 330, 90, 35, "#C0392B", paint="#E8D0B8")
    b += coil_pot(732, 520, 5, 26, lambda t: 85)
    b += arrow(732, 260, 732, 360, "#C2552B", 6) + coil_stroke("M650 250 C700 240 760 260 815 250", 22)
    b += coil_pot(997, 560, 9, 30, lambda t: 80+15*math.sin(math.pi*t))
    b += f'<path d="M940 380 q30 30 0 60" stroke="#E9BE96" stroke-width="22" fill="none" stroke-linecap="round"/>'
    b += tag(202, 640, "القاعدة", "#4A4038", 20) + tag(467, 640, "خرّش وبلّل", "#4A4038", 20) + tag(732, 640, "رصّ الحبال", "#4A4038", 20) + tag(997, 640, "اضغط من الداخل", "#4A4038", 20)
    save("coil-3", b + finish())

    b = board()
    for i in range(3):
        x = 90 + i*350
        b += panel(x, 130, 330, 520)
    pf = lambda t: 70+40*math.sin(math.pi*t)
    b += coil_pot(255, 500, 9, 28, pf, ("#E8C4A6", "#D2A07C", "#A8785A"))
    b += '<circle cx="190" cy="220" r="26" fill="#F2B632" opacity=".5"/>' + '<path d="M120 210 h300" stroke="#9A948A" stroke-width="0"/>'
    b += coil_pot(605, 500, 9, 28, pf, ("#D88A5A", "#A8552A", "#6B2E14"))
    b += '<path d="M560 230 q10 -30 0 -50 M605 230 q10 -30 0 -50 M650 230 q10 -30 0 -50" stroke="#F08A24" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += coil_pot(955, 500, 9, 28, pf, ("#7FD0DF", "#2E7F92", "#174A57"))
    b += f'<path d="M890 420 C930 400 980 440 1020 410" stroke="#F2D49B" stroke-width="10" fill="none"/>'
    b += tag(255, 610, "الجفاف في الظل", "#8A6A4E", 24) + tag(605, 610, "الحرق", "#A8552A") + tag(955, 610, "الطلاء", "#2E7F92")
    save("coil-4", b + finish())


def L_coilc():
    b = room(190, 30)
    # spiral vase
    vase = coil_pot(330, 640, 12, 30, lambda t: 80+35*math.sin(math.pi*t*1.1))
    b += vase
    for k in range(5):
        b += coil_stroke(spiral_d(270+(k % 2)*120, 330+k*60, 1.6, 7), 9, ("#F0B48A", "#D2804E", "#9A4A24"))
    # basket
    b += shadow(690, 660, 160, 24, .4, "soft")
    for k in range(5):
        y = 640 - k*42
        b += coil_stroke(f"M{560+k*6} {y} C{620} {y+20} {760} {y+20} {820-k*6} {y}", 18)
    for k in range(7):
        x = 570 + k*40
        b += coil_stroke(f"M{x} 470 C{x+18} 540 {x-6} 590 {x+10} 645", 14)
    # pen holder with waves
    b += coil_pot(1000, 650, 10, 28, lambda t: 70)
    for k in range(3):
        y = 470 + k*55
        b += coil_stroke(f"M940 {y} q15 -18 30 0 t30 0 t30 0 t30 0", 10, ("#F0B48A", "#D2804E", "#9A4A24"))
    b += pencil(960, 330, 160, "#2462A8", -80) + pencil(1010, 340, 150, "#D2352B", -95)
    save("coilc", b + finish())

    b = board()
    shapes = [("الحلزون", coil_stroke(spiral_d(0, 0, 3, 18), 18)),
              ("حرف S", coil_stroke(spiral_d(-45, -28, 1.6, 15)[0:] , 18) + coil_stroke("M-45 -28 C 0 0 0 0 45 28", 18) + coil_stroke(spiral_d(45, 28, 1.6, 15), 18)),
              ("الموجة", coil_stroke("M-110 0 q27 -40 55 0 t55 0 t55 0 t55 0", 18)),
              ("الضفيرة", coil_stroke("M-100 -15 C-70 25 -40 25 -10 -15 C20 -55 50 -55 80 -15 C95 5 105 5 110 0", 16) + coil_stroke("M-100 15 C-70 -25 -40 -25 -10 15 C20 55 50 55 80 15 C95 -5 105 -5 110 0", 16, ("#F0B48A", "#D2804E", "#9A4A24"))),
              ("الحلقة", coil_stroke("M0 -70 A70 70 0 1 1 -0.1 -70", 20)),
              ("القلب", coil_stroke(spiral_d(-40, -10, 1.7, 14), 16) + coil_stroke("M-40 -10 L0 70 L40 -10", 0)[0:0] + coil_stroke(spiral_d(40, -10, 1.7, 14), 16) + coil_stroke("M-75 0 C-70 40 -30 60 0 80 C30 60 70 40 75 0", 16))]
    for i, (t, sh) in enumerate(shapes):
        x = 230 + (i % 3)*370; y = 245 + (i//3)*305
        b += panel(x-160, y-135, 320, 285) + g(sh, x, y-15) + tag(x, y+122, t, "#8A4424", 24)
    save("coilc-1", b + finish())

    b = board()
    for i in range(4):
        x = 80 + i*265
        b += panel(x, 110, 245, 560)
    b += coil_pot(202, 520, 10, 28, lambda t: 60+25*math.sin(math.pi*t))
    for k in range(4):
        b += coil_stroke(spiral_d(170+(k % 2)*60, 300+k*55, 1.3, 6), 7, ("#F0B48A", "#D2804E", "#9A4A24"))
    for k in range(4):
        y = 520 - k*42
        b += coil_stroke(f"M{380+k*4} {y} C{420} {y+16} {520} {y+16} {555-k*4} {y}", 14)
    for k in range(5):
        x = 392 + k*38
        b += coil_stroke(f"M{x} 380 C{x+14} 430 {x-5} 470 {x+6} 525", 11)
    b += coil_pot(732, 540, 10, 28, lambda t: 62)
    for k in range(3):
        b += coil_stroke(f"M685 {340+k*55} q12 -14 24 0 t24 0 t24 0 t24 0", 8, ("#F0B48A", "#D2804E", "#9A4A24"))
    b += f'<circle cx="997" cy="380" r="110" fill="{radial(*CLAY)}"/>' + coil_stroke(spiral_d(997, 380, 2.2, 15), 12, ("#F0B48A", "#D2804E", "#9A4A24"))
    b += tag(202, 640, "مزهرية حلزونية", "#8A4424", 20) + tag(467, 640, "سلة الحبال", "#8A4424", 20) + tag(732, 640, "حامل أقلام", "#8A4424", 20) + tag(997, 640, "لوحة جدارية", "#8A4424", 20)
    save("coilc-2", b + finish())

    b = board()
    for i in range(4):
        x = 80 + i*265
        b += panel(x, 110, 245, 560) + num(x+122, 150, str(i+1))
    b += f'<rect x="120" y="230" width="165" height="220" fill="url(#paper)" stroke="#D8CBB6"/><g filter="url(#pen)" stroke="#4A4038" stroke-width="3" fill="none"><path d="M170 420 C150 360 170 300 200 280 C230 300 250 360 230 420 Z"/><path d="{spiral_d(200, 330, 1.5, 6)}"/><path d="{spiral_d(195, 385, 1.5, 6)}"/></g>' + graphite(150, 500, 140, -20)
    for k in range(3):
        b += coil_stroke(spiral_d(430+(k % 2)*70, 300+k*90, 1.6, 9), 11)
    b += coil_pot(732, 540, 8, 28, lambda t: 70) + coil_stroke(spiral_d(732, 400, 1.6, 8), 10, ("#F0B48A", "#D2804E", "#9A4A24")) + brush(780, 300, 80, 120, "#C0392B", paint="#E8D0B8")
    b += coil_pot(997, 540, 8, 28, lambda t: 70, ("#E8C4A6", "#D2A07C", "#A8785A")) + coil_stroke(spiral_d(997, 400, 1.6, 8), 10, ("#E8C4A6", "#D2A07C", "#A8785A"))
    b += '<circle cx="1050" cy="250" r="30" fill="#F2B632" opacity=".6"/>'
    b += tag(202, 640, "ارسم فكرتك", "#4A4038", 20) + tag(467, 640, "شكّل الحبال", "#4A4038", 20) + tag(732, 640, "ركّب وثبّت", "#4A4038", 20) + tag(997, 640, "جفّف ببطء", "#4A4038", 20)
    save("coilc-3", b + finish())

    # عرض العمل
    b = room(200, 25)
    b += '<path d="M0 0 L380 0 L700 800 L0 800 Z" fill="#FFF2CF" opacity=".1"/>'
    b += f'<rect x="440" y="520" width="320" height="240" fill="{linear([(0,"#F2EEE6"),(1,"#C9C2B6")])}"/><rect x="420" y="500" width="360" height="30" fill="#E8E2D6"/>'
    b += coil_pot(600, 500, 11, 28, lambda t: 75+35*math.sin(math.pi*t*1.1), ("#7FD0DF", "#2E7F92", "#174A57"))
    for k in range(3):
        b += coil_stroke(spiral_d(560+(k % 2)*80, 290+k*65, 1.4, 6), 8, ("#F2D49B", "#D9A441", "#9A6A0E"))
    b += f'<g transform="rotate(-4 940 520)"><rect x="830" y="440" width="230" height="160" rx="10" fill="#3A220F" opacity=".3" filter="url(#soft2)"/><rect x="820" y="430" width="230" height="160" rx="10" fill="#FFFDF7"/>'
    b += "".join(f'<path d="M850 {475+k*32} h{170 if k else 120}" stroke="{"#2E7F92" if k==0 else "#B8B2A8"}" stroke-width="{10 if k==0 else 7}" stroke-linecap="round"/>' for k in range(4)) + '</g>'
    b += '<g fill="#F2B632">' + "".join(f'<polygon points="{star_pts(x, y, 18, 8, 5)}"/>' for x, y in ((870, 380), (920, 360), (970, 380))) + '</g>'
    save("coilc-4", b + finish())


if __name__ == "__main__":
    for f in (L_comp, L_light, L_leaves, L_geo, L_diag, L_print, L_fg, L_coil, L_coilc):
        f()
    print("done")
