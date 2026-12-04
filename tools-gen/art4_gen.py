import re
import math, os
OUT = "/home/claude/repo/img/art4"
os.makedirs(OUT, exist_ok=True)
INK = "#1F2A33"; BG = "#FBFAF6"
ST = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
F = 'font-family="Tahoma, Arial, sans-serif"'

def svg(body, bg=BG):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" width="1200" height="800"><rect width="1200" height="800" rx="28" fill="{bg}"/>{body}</svg>'

def T(x, y, s, size=30, w=800, fill=INK, anchor="middle"):
    return f'<text x="{x}" y="{y}" {F} font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{s}</text>'

def title(s): return T(600, 90, s, 44)

def dedup(x):
    def fix(m):
        tag=m.group(0)
        attrs=re.findall(r'([\w:-]+)="([^"]*)"',tag)
        name=re.match(r'<([\w:-]+)',tag).group(1)
        d={}
        for k,v in attrs: d[k]=v
        end='/>' if tag.endswith('/>') else '>'
        return '<'+name+''.join(f' {k}="{v}"' for k,v in d.items())+end
    return re.sub(r'<[a-zA-Z][^<>]*>',fix,x)
def save(name, body, bg=BG):
    body=dedup(body)
    open(f"{OUT}/{name}.svg", "w", encoding="utf8").write(svg(body, bg))

def poly(pts, fill="none", extra=""):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="{fill}" {ST} {extra}/>'

def star(cx, cy, r1, r2, n=8, rot=0):
    pts = []
    for i in range(2*n):
        r = r1 if i % 2 == 0 else r2
        a = rot + math.pi*i/n
        pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return pts

def sphere(cx, cy, r, col, dark, lx=-0.4, ly=-0.4, shadow=True, gid="g"):
    g = f'<defs><radialGradient id="{gid}" cx="{0.5+lx*0.6}" cy="{0.5+ly*0.6}" r="0.75"><stop offset="0" stop-color="#ffffff"/><stop offset="0.18" stop-color="{col}"/><stop offset="1" stop-color="{dark}"/></radialGradient></defs>'
    sh = f'<ellipse cx="{cx-lx*r*1.1:.0f}" cy="{cy+r*0.95:.0f}" rx="{r*1.05:.0f}" ry="{r*0.22:.0f}" fill="#00000026"/>' if shadow else ""
    return g + sh + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})" stroke="{INK}" stroke-width="3"/>'

def leaf(cx, cy, L, W, ang, fill, kind="oval", veins=True):
    # leaf pointing up, rotated
    h = L/2
    if kind == "oval":
        d = f"M0,{h} C{W},{h*0.4} {W*0.8},{-h*0.6} 0,{-h} C{-W*0.8},{-h*0.6} {-W},{h*0.4} 0,{h}Z"
    elif kind == "heart":
        d = f"M0,{h} C{W*1.1},{h*0.2} {W*0.9},{-h*0.9} {W*0.25},{-h*0.95} C{W*0.1},{-h*0.95} 0,{-h*0.8} 0,{-h*0.7} C0,{-h*0.8} {-W*0.1},{-h*0.95} {-W*0.25},{-h*0.95} C{-W*0.9},{-h*0.9} {-W*1.1},{h*0.2} 0,{h}Z"
    elif kind == "needle":
        d = f"M0,{h} C{W*0.25},0 {W*0.15},{-h*0.7} 0,{-h} C{-W*0.15},{-h*0.7} {-W*0.25},0 0,{h}Z"
    v = ""
    if veins:
        v = f'<path d="M0,{h+18} L0,{-h*0.85}" stroke="{INK}" stroke-width="3" fill="none"/>'
        for k in range(1, 5):
            y = h - k*(L/5.2)
            v += f'<path d="M0,{y:.0f} L{W*0.55:.0f},{y-W*0.45:.0f} M0,{y:.0f} L{-W*0.55:.0f},{y-W*0.45:.0f}" stroke="{INK}" stroke-width="2" opacity=".7" fill="none"/>'
    return f'<g transform="translate({cx},{cy}) rotate({ang})"><path d="{d}" fill="{fill}" {ST}/>{v}</g>'

def palmate(cx, cy, s, ang, fill):
    lobes = ""
    for a in (-70, -35, 0, 35, 70):
        lobes += f'<g transform="rotate({a})"><path d="M0,0 C{s*0.35},{-s*0.3} {s*0.25},{-s*0.85} 0,{-s} C{-s*0.25},{-s*0.85} {-s*0.35},{-s*0.3} 0,0Z" fill="{fill}" {ST}/><path d="M0,0 L0,{-s*0.9}" stroke="{INK}" stroke-width="2"/></g>'
    return f'<g transform="translate({cx},{cy}) rotate({ang})">{lobes}<path d="M0,0 L0,{s*0.45}" {ST}/></g>'

def pot(cx, base, w, h, rows, col, dark, coils_visible=True):
    out = ""
    for i in range(rows):
        t = i/(rows-1) if rows > 1 else 0
        bulge = math.sin(t*math.pi)*0.35 + 1 - 0.25*t
        rw = w/2*bulge
        y = base - i*(h/rows)
        rh = h/rows/2
        out += f'<rect x="{cx-rw:.0f}" y="{y-rh*2:.0f}" width="{2*rw:.0f}" height="{rh*2:.0f}" rx="{rh:.0f}" fill="{col if i%2==0 else dark}" {ST}/>'
    return out

# ===================== مبادئ التكوين =====================
def comp_scene(x0=0, y0=0, sc=1.0):
    g = f'<g transform="translate({x0},{y0}) scale({sc})">'
    g += f'<rect x="150" y="140" width="900" height="560" rx="20" fill="#DDEEF7" {ST}/>'
    g += f'<rect x="150" y="520" width="900" height="180" rx="0" fill="#E9C98D"/><rect x="150" y="140" width="900" height="560" rx="20" fill="none" {ST}/>'
    g += f'<circle cx="900" cy="240" r="60" fill="#F5B83D" {ST}/>'
    # palm (dominant)
    g += f'<path d="M520,700 C515,600 525,480 540,360" stroke="#7A5230" stroke-width="26" fill="none" stroke-linecap="round"/>'
    for a in (-60, -25, 10, 45, 80, 115, 150):
        g += f'<path d="M540,360 q{120*math.cos(math.radians(a)):.0f},{-60+70*math.sin(math.radians(a)):.0f} {190*math.cos(math.radians(a)):.0f},{40+70*math.sin(math.radians(a)):.0f}" stroke="#2E8B57" stroke-width="22" fill="none" stroke-linecap="round"/>'
    # house
    g += f'<rect x="700" y="470" width="200" height="150" fill="#F2E3C6" {ST}/><polygon points="690,470 800,400 910,470" fill="#C8643B" {ST}/><rect x="780" y="540" width="40" height="80" fill="#7A5230" {ST}/>'
    # birds repetition
    for i,(bx,by) in enumerate([(260,230),(320,200),(380,235)]):
        g += f'<path d="M{bx},{by} q15,-15 30,0 q15,-15 30,0" stroke="{INK}" stroke-width="4" fill="none"/>'
    g += '</g>'
    return g
save("comp", comp_scene() + T(540, 120, "مركز السيادة", 30, fill="#C2255C") + f'<path d="M540,130 L540,300" stroke="#C2255C" stroke-width="4" stroke-dasharray="10 8"/>')

b = title("عناصر العمل الفني")
b += f'<circle cx="230" cy="380" r="14" fill="{INK}"/>' + T(230, 560, "النقطة")
b += f'<path d="M380,380 C430,300 500,460 560,380" {ST} fill="none" stroke-width="8"/>' + T(470, 560, "الخط")
b += f'<rect x="650" y="300" width="150" height="150" fill="#9FB4FF" {ST}/>' + T(725, 560, "الشكل")
b += ''.join(f'<rect x="{880+i*55}" y="{300+ (i%2)*40}" width="50" height="110" rx="10" fill="{c}" {ST}/>' for i,c in enumerate(["#E03131","#F5B83D","#1971C2","#2E8B57"])) + T(980, 560, "اللون")
save("comp-1", b)

b = title("أنواع الخطوط")
labels = [("أفقي: هدوء", lambda x,y: ''.join(f'<path d="M{x-110},{y-40+i*25} L{x+110},{y-40+i*25}" {ST} fill="none"/>' for i in range(4))),
          ("رأسي: ثبات", lambda x,y: ''.join(f'<path d="M{x-75+i*50},{y-80} L{x-75+i*50},{y+40}" {ST} fill="none"/>' for i in range(4))),
          ("مائل: حركة", lambda x,y: ''.join(f'<path d="M{x-110+i*45},{y+40} L{x-40+i*45},{y-80}" {ST} fill="none"/>' for i in range(4))),
          ("منحنٍ: ليونة", lambda x,y: ''.join(f'<path d="M{x-110},{y-40+i*30} q55,-35 110,0 t110,0" {ST} fill="none"/>' for i in range(4)))]
for i,(lab,fn) in enumerate(labels):
    x = 1020 - i*270; y = 380
    b += f'<rect x="{x-130}" y="{y-120}" width="260" height="220" rx="18" fill="#FFFFFF" {ST}/>' + fn(x, y) + T(x, y+160, lab, 28)
save("comp-2", b)

b = title("مبادئ التكوين")
# balance
b += f'<path d="M180,520 L420,520" {ST} stroke-width="8"/><polygon points="300,520 280,570 320,570" fill="{INK}"/><circle cx="220" cy="480" r="38" fill="#9FB4FF" {ST}/><circle cx="380" cy="480" r="38" fill="#9FB4FF" {ST}/>' + T(300, 640, "الاتزان")
# repetition
b += ''.join(f'<polygon points="{500+i*55},520 {525+i*55},460 {550+i*55},520" fill="#F5B83D" {ST}/>' for i in range(4)) + T(610, 640, "التكرار")
# dominance
b += ''.join(f'<circle cx="{x}" cy="{y}" r="22" fill="#CFD8E3" {ST}/>' for x,y in [(830,430),(1080,440),(850,560),(1070,560)]) + f'<circle cx="955" cy="495" r="70" fill="#E03131" {ST}/>' + T(955, 640, "مركز السيادة")
save("comp-3", b)

save("comp-4", title("تكوين متزن") + comp_scene(150, 90, 0.75))

# ===================== الضوء والظل =====================
def sun(x, y):
    s = f'<circle cx="{x}" cy="{y}" r="34" fill="#F5B83D" {ST}/>'
    for k in range(8):
        a = k*math.pi/4
        s += f'<path d="M{x+46*math.cos(a):.0f},{y+46*math.sin(a):.0f} L{x+66*math.cos(a):.0f},{y+66*math.sin(a):.0f}" {ST}/>'
    return s
b = f'<rect x="0" y="560" width="1200" height="240" fill="#E9DCC4"/>' + sun(180, 150)
b += sphere(520, 470, 110, "#F08C2E", "#8A3B0E", gid="o1") + sphere(760, 500, 90, "#E03131", "#6B1010", gid="o2")
b += f'<path d="M770,412 q10,-30 30,-40" stroke="#7A5230" stroke-width="8" fill="none"/>' + leaf(820, 385, 60, 26, 60, "#2E8B57", veins=False)
b += sphere(960, 515, 75, "#E8D44D", "#7A6A10", gid="o3")
save("light", b)

b = title("مصدر الضوء") + sun(250, 230) + f'<path d="M310,280 L520,400" {ST} stroke-width="6" marker-end=""/><polygon points="520,400 490,375 485,405" fill="{INK}"/>'
b += sphere(700, 480, 150, "#F08C2E", "#8A3B0E", gid="l1") + T(560, 330, "جهة مضيئة", 28, fill="#B85A00") + T(900, 650, "جهة مظلمة", 28, fill="#5A2A0A")
save("light-1", b)

b = title("مناطق الضوء والظل") + sphere(560, 450, 170, "#9FB4FF", "#22346E", gid="l2")
for (x,y,tx,ty,lab) in [(475,365,250,230,"البقعة اللامعة"),(520,470,240,470,"المنطقة المضيئة"),(660,540,960,420,"الظل الذاتي"),(700,650,960,690,"الظل الساقط")]:
    b += f'<path d="M{x},{y} L{tx+(100 if tx<560 else -100)},{ty}" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>' + T(tx, ty+10, lab, 28)
save("light-2", b)

b = title("التدرج من الفاتح إلى الداكن")
for i in range(7):
    v = int(245 - i*30)
    b += f'<rect x="{180+i*120}" y="300" width="110" height="160" fill="rgb({v},{v},{v})" {ST}/>'
b += T(235, 520, "فاتح", 28) + T(955, 520, "داكن", 28) + f'<path d="M300,560 L900,560" {ST}/><polygon points="900,560 870,545 870,575" fill="{INK}"/>'
save("light-3", b)

b = title("الثمار من أشكال بسيطة")
b += f'<circle cx="270" cy="380" r="95" fill="none" stroke="#8A94A6" stroke-width="3" stroke-dasharray="10 8"/>' + sphere(270, 380, 95, "#F08C2E", "#8A3B0E", shadow=False, gid="f1") + T(270, 560, "برتقالة: دائرة")
b += f'<circle cx="600" cy="330" r="50" fill="#D3D94A" {ST}/><circle cx="600" cy="430" r="85" fill="#D3D94A" {ST}/><path d="M600,280 q5,-25 20,-35" stroke="#7A5230" stroke-width="7" fill="none"/>' + T(600, 580, "كمثرى: دائرتان")
b += f'<path d="M800,300 C870,480 1040,500 1080,400 C1000,440 900,400 840,290 Z" fill="#F2D23C" {ST}/>' + T(950, 580, "موزة: هلال")
save("light-4", b)

# ===================== أوراق الشجر =====================
b = f'<rect x="0" y="0" width="1200" height="800" rx="28" fill="#F3EFE2"/>'
b += f'<path d="M80,700 C300,560 600,520 1120,170" stroke="#7A5230" stroke-width="18" fill="none" stroke-linecap="round"/>'
cols = ["#2E8B57","#4CAF50","#F5B83D","#E8590C","#C2255C","#7CB342"]
for i,t in enumerate([0.15,0.3,0.45,0.6,0.75,0.9]):
    x = 80 + t*1040; y = 700 - t*530 - 20*math.sin(t*3)
    side = -1 if i%2 else 1
    b += leaf(x+side*40, y-70*side, 170, 60, 25*side+(0 if side>0 else 180)-20, cols[i])
b += palmate(330, 300, 120, -20, "#E8590C") + leaf(900, 600, 180, 80, -30, "#F5B83D", kind="heart")
save("leaves", b)

b = title("أشكال الأوراق")
def pinnate(x,y):
    o=f'<path d="M{x},{y+110} L{x},{y-110}" {ST}/>'
    for k in range(6):
        yy=y+80-k*35
        o+=leaf(x+28,yy-8,60,14,60,"#2E8B57",kind="needle",veins=False)+leaf(x-28,yy-8,60,14,-60,"#2E8B57",kind="needle",veins=False)
    return o
def serrated(x,y):
    pts=[]
    for i in range(41):
        t=i/40*2*math.pi; r=1+(0.08 if i%2 else 0)
        pts.append((x+60*r*math.sin(t), y-100*r*math.cos(t)*0.95))
    return poly(pts,"#7CB342")+f'<path d="M{x},{y+100} L{x},{y-90}" stroke="{INK}" stroke-width="3"/>'
items = [("بيضاوية", lambda x,y: leaf(x, y, 190, 66, 0, "#4CAF50")),("قلبية", lambda x,y: leaf(x, y, 190, 86, 0, "#7CB342", kind="heart")),
         ("كفّية", lambda x,y: palmate(x, y+50, 95, 0, "#E8590C")),("إبرية", lambda x,y: ''.join(leaf(x-30+i*20, y, 190, 14, -15+i*10, "#2E8B57", kind="needle", veins=False) for i in range(4))),
         ("ريشية", pinnate),("مسننة الحافة", serrated)]
for i,(lab,fn) in enumerate(items):
    x = 1020 - (i%3)*340; y = 270 + (i//3)*285
    b += fn(x, y) + T(x, y+140, lab, 28)
save("leaves-1", b)

b = title("أجزاء الورقة") + leaf(560, 420, 420, 150, 0, "#7CB342")
for (x,y,tx,ty,lab) in [(600,380,900,330,"النصل"),(560,300,900,220,"العرق الرئيس"),(510,420,230,420,"عرق فرعي"),(560,650,900,640,"العنق")]:
    b += f'<path d="M{x},{y} L{tx-(90 if tx>560 else -90)},{ty}" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>' + T(tx, ty+10, lab, 30)
save("leaves-2", b)

b = title("خطوات رسم الورقة")
for i in range(4):
    x = 1030 - i*280; y = 410
    s = f'<rect x="{x-120}" y="{y-200}" width="240" height="360" rx="18" fill="#FFFFFF" {ST}/>'
    s += f'<path d="M{x},{y+110} C{x+10},{y+20} {x-5},{y-60} {x},{y-140}" stroke="{INK}" stroke-width="3" fill="none"/>'
    if i >= 1:
        s += f'<path d="M{x},{y+110} C{x+80},{y+50} {x+70},{y-80} {x},{y-140} C{x-70},{y-80} {x-80},{y+50} {x},{y+110}Z" fill="{"#C5E1A5" if i==3 else "none"}" {ST}/>'
    if i >= 2:
        s += ''.join(f'<path d="M{x},{y+70-k*45} L{x+40},{y+40-k*45} M{x},{y+70-k*45} L{x-40},{y+40-k*45}" stroke="{INK}" stroke-width="2"/>' for k in range(4))
    if i >= 3:
        s += f'<path d="M{x},{y+110} L{x},{y+150}" {ST}/>'
    b += s + f'<circle cx="{x}" cy="{y-170}" r="20" fill="#F5B83D"/>' + T(x, y-160, str(i+1), 26)
save("leaves-3", b)

b = title("ألوان الربيع والخريف")
for i,c in enumerate(["#1B5E20","#2E7D32","#43A047","#7CB342"]):
    b += leaf(260+i*95, 400, 200, 60, -10+i*8, c)
for i,c in enumerate(["#F5B83D","#E8590C","#C92A2A","#8D5524"]):
    b += leaf(700+i*110, 400, 200, 70, -10+i*8, c, kind="heart" if i%2 else "oval")
b += T(400, 600, "الربيع") + T(860, 600, "الخريف")
save("leaves-4", b)

# ===================== الزخرفة الهندسية =====================
def tile8(cx, cy, s, c1, c2, c3):
    o = f'<rect x="{cx-s}" y="{cy-s}" width="{2*s}" height="{2*s}" fill="{c3}" {ST}/>'
    o += poly(star(cx, cy, s*0.95, s*0.6, 8, math.pi/8), c1)
    o += poly(star(cx, cy, s*0.5, s*0.35, 8, 0), c2)
    return o
b = ''
pal = [("#1864AB","#F5B83D","#E7F0FA"),("#0B7285","#E8590C","#FFF4E0")]
for r in range(4):
    for c in range(6):
        p = pal[(r+c)%2]
        b += tile8(150+c*180, 130+r*180, 90, *p)
save("geo", b, bg="#E7F0FA")

b = title("الزخرفة الهندسية في العمارة")
b += f'<path d="M420,720 L420,330 Q600,150 780,330 L780,720Z" fill="#8D5524" {ST}/>'
for r in range(3):
    for c in range(2):
        b += tile8(510+c*180, 420+r*100, 45, "#F5B83D", "#C2255C", "#6D4320") if False else ''
for r in range(4):
    for c in range(3):
        b += poly(star(480+c*120, 400+r*85, 38, 24, 8, math.pi/8), "#F5B83D")
b += T(600, 770, "باب مزخرف بالنجوم الثمانية", 28)
save("geo-1", b)

b = title("الأشكال الأساسية")
shapes = [("مربع", f'<rect x="-70" y="-70" width="140" height="140" fill="#9FB4FF" {ST}/>'),
          ("مثلث", poly([(0,-80),(80,70),(-80,70)], "#F5B83D")),
          ("دائرة", f'<circle r="80" fill="#8CE99A" {ST}/>'),
          ("معيّن", poly([(0,-90),(70,0),(0,90),(-70,0)], "#FFA8A8")),
          ("مسدس", poly([(80*math.cos(k*math.pi/3),80*math.sin(k*math.pi/3)) for k in range(6)], "#E599F7")),
          ("نجمة ثمانية", poly(star(0,0,90,60,8,math.pi/8), "#FFD43B"))]
for i,(lab,sh) in enumerate(shapes):
    x = 1020 - (i%3)*340; y = 280 + (i//3)*290
    b += f'<g transform="translate({x},{y})">{sh}</g>' + T(x, y+135, lab, 28)
save("geo-2", b)

def unit(x, y, s, flip=False):
    k = -1 if flip else 1
    return f'<g transform="translate({x},{y}) scale(1,{k})">' + poly([(-s,s),(0,-s),(s,s)], "#1971C2") + f'<rect x="{-s*0.35}" y="{s*0.1}" width="{s*0.7}" height="{s*0.7}" fill="#F5B83D" {ST}/></g>'
b = title("الوحدة الزخرفية والتكرار")
b += f'<rect x="980" y="170" width="140" height="140" fill="#FFFFFF" {ST}/>' + unit(1050, 240, 50) + T(1050, 350, "الوحدة", 26)
b += T(940, 262, "تكرار عادي", 28, anchor="end") + ''.join(unit(130+i*105, 250, 42) for i in range(6))
b += T(940, 442, "تكرار متبادل", 28, anchor="end") + ''.join(unit(130+i*105, 430, 42, flip=i%2==1) for i in range(6))
def munit(x,y,s,m):
    return f'<g transform="translate({x},{y}) scale({-1 if m else 1},1)">'+poly([(-s,s),(s*0.6,-s),(s,s)], "#1971C2")+f'<circle cx="{-s*0.2}" cy="{s*0.4}" r="{s*0.3}" fill="#F5B83D" {ST}/></g>'
b += T(940, 622, "تكرار متناظر", 28, anchor="end") + f'<path d="M392,560 L392,700" stroke="#E03131" stroke-width="3" stroke-dasharray="8 6"/>' + ''.join(munit(130+i*105, 630, 42, i>=3) for i in range(6))
save("geo-3", b)

b = title("أدوات الرسم الدقيق")
b += f'<rect x="150" y="430" width="480" height="70" rx="8" fill="#FFE8A1" {ST}/>' + ''.join(f'<path d="M{170+i*22},430 L{170+i*22},{455 if i%5 else 470}" stroke="{INK}" stroke-width="3"/>' for i in range(21)) + T(390, 560, "المسطرة")
b += f'<path d="M900,200 L820,500 M900,200 L1000,480" {ST} stroke-width="10"/><circle cx="900" cy="200" r="16" fill="#ADB5BD" {ST}/><path d="M1000,480 L1010,515" {ST}/><circle cx="900" cy="480" r="100" fill="none" stroke="#1971C2" stroke-width="4" stroke-dasharray="12 8"/>' + T(900, 640, "الفرجار")
b += ''.join(f'<path d="M150,{580+i*20} L630,{580+i*20}" stroke="#A5D8FF" stroke-width="2"/>' for i in range(8))
save("geo-4", b)

# ===================== الأقطار =====================
def diag_grid(cx, cy, s, show_circle=True, show_star=False, colors=None):
    o = f'<rect x="{cx-s}" y="{cy-s}" width="{2*s}" height="{2*s}" fill="#FFFFFF" {ST}/>'
    if colors:
        corners = [(cx-s,cy-s),(cx,cy-s),(cx+s,cy-s),(cx+s,cy),(cx+s,cy+s),(cx,cy+s),(cx-s,cy+s),(cx-s,cy)]
        for i in range(8):
            o += poly([(cx,cy),corners[i],corners[(i+1)%8]], colors[i%2])
    o += f'<path d="M{cx-s},{cy-s} L{cx+s},{cy+s} M{cx+s},{cy-s} L{cx-s},{cy+s}" stroke="#E03131" stroke-width="3" stroke-dasharray="10 6"/>'
    o += f'<path d="M{cx},{cy-s} L{cx},{cy+s} M{cx-s},{cy} L{cx+s},{cy}" stroke="#1971C2" stroke-width="3" stroke-dasharray="10 6"/>'
    if show_circle: o += f'<circle cx="{cx}" cy="{cy}" r="{s*0.8}" fill="none" stroke="#2E8B57" stroke-width="3"/>'
    if show_star: o += poly(star(cx, cy, s*0.8, s*0.45, 8, -math.pi/2), "#F5B83D")
    o += f'<circle cx="{cx}" cy="{cy}" r="8" fill="{INK}"/>'
    return o
b = ''
for r in range(3):
    for c in range(5):
        b += diag_grid(160+c*220, 150+r*250, 100, show_circle=False, show_star=True, colors=["#0B7285","#C3FAE8"] if (r+c)%2 else ["#1864AB","#D0EBFF"])
save("diag", b, bg="#F1F3F5")

b = title("ما القطر؟")
b += f'<rect x="700" y="200" width="320" height="320" fill="#FFFFFF" {ST}/><path d="M700,200 L1020,520 M1020,200 L700,520" stroke="#E03131" stroke-width="6"/>' + T(860, 600, "قطرا المربع")
b += f'<circle cx="340" cy="360" r="160" fill="#FFFFFF" {ST}/><path d="M180,360 L500,360" stroke="#E03131" stroke-width="6"/><circle cx="340" cy="360" r="8" fill="{INK}"/>' + T(340, 600, "قطر الدائرة يمر بالمركز")
save("diag-1", b)

b = title("القطران والمحوران: 8 مثلثات") + diag_grid(600, 440, 230, show_circle=False, colors=["#FFD43B","#FFF3BF"])
b += T(930, 300, "قطر", 28, fill="#E03131") + T(930, 450, "محور", 28, fill="#1971C2")
save("diag-2", b)

b = title("بناء النجمة على الأقطار")
for i in range(3):
    x = 1000 - i*400
    b += diag_grid(x, 430, 150, show_circle=i>=1, show_star=i>=2) + f'<circle cx="{x}" cy="230" r="22" fill="#F5B83D"/>' + T(x, 240, str(i+1), 26)
save("diag-3", b)

b = title("تلوين متزن")
cx, cy, s = 600, 440, 230
corners = [(cx-s,cy-s),(cx,cy-s),(cx+s,cy-s),(cx+s,cy),(cx+s,cy+s),(cx,cy+s),(cx-s,cy+s),(cx-s,cy)]
b += f'<rect x="{cx-s}" y="{cy-s}" width="{2*s}" height="{2*s}" fill="#FFFFFF" {ST}/>'
for i in range(8):
    b += poly([(cx,cy),corners[i],corners[(i+1)%8]], ["#1864AB","#F5B83D"][i%2])
b += poly(star(cx, cy, 170, 90, 8, -math.pi/2), "#FFFFFF") + poly(star(cx, cy, 80, 45, 8, -math.pi/2+math.pi/8), "#C2255C")
save("diag-4", b)

# ===================== الطباعة بالخامات =====================
def potato(x, y, r, col):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".9"/>' + poly(star(x, y, r*0.7, r*0.35, 5, -math.pi/2), "#FFFFFF", 'stroke-width="0" stroke="none"').replace(f'stroke="{INK}" stroke-width="4"', 'stroke="none"')
b = ''
cols = ["#E03131","#1971C2","#F5B83D","#2E8B57"]
for r in range(4):
    for c in range(7):
        x = 140+c*155; y = 140+r*170
        k = (r+c) % 3
        if k == 0: b += potato(x, y, 55, cols[(r+c)%4])
        elif k == 1: b += f'<circle cx="{x}" cy="{y}" r="50" fill="none" stroke="{cols[(c)%4]}" stroke-width="12"/><circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{cols[(c)%4]}" stroke-width="8"/>'
        else: b += leaf(x, y, 120, 50, 30, cols[(r)%4], veins=True).replace(f'stroke="{INK}"', f'stroke="#FFFFFF"')
save("print", b, bg="#FFF9EC")

b = title("القالب والأثر")
b += f'<ellipse cx="320" cy="430" rx="160" ry="120" fill="#E9C98D" {ST}/>' + poly(star(320, 430, 90, 42, 5, -math.pi/2), "#E03131") + T(320, 620, "القالب: نصف بطاطس محفور")
b += f'<path d="M520,430 L680,430" {ST} stroke-width="6"/><polygon points="690,430 660,412 660,448" fill="{INK}"/>'
b += f'<rect x="740" y="250" width="340" height="340" fill="#FFFFFF" {ST}/>' + poly(star(910, 420, 110, 52, 5, -math.pi/2), "#E03131") + T(910, 640, "الأثر على الورق")
save("print-1", b)

b = title("خامات من البيئة")
mats = [("بطاطس", potato(0, 0, 70, "#E03131")),
        ("ورقة شجر", leaf(0, 0, 160, 60, 20, "#2E8B57")),
        ("إسفنج", ''.join(f'<circle cx="{(i*37)%120-60}" cy="{(i*53)%120-60}" r="{6+(i%3)*4}" fill="#1971C2"/>' for i in range(40))),
        ("غطاء قارورة", f'<circle r="60" fill="none" stroke="#F5B83D" stroke-width="14"/>'),
        ("خيط ملفوف", f'<path d="M-70,-50 q35,-30 70,0 t70,0 M-70,0 q35,-30 70,0 t70,0 M-70,50 q35,-30 70,0 t70,0" stroke="#C2255C" stroke-width="10" fill="none"/>'),
        ("كرتون مضلّع", ''.join(f'<path d="M{-70+i*20},-70 L{-70+i*20},70" stroke="#8D5524" stroke-width="9"/>' for i in range(8)))]
for i,(lab,sh) in enumerate(mats):
    x = 1020 - (i%3)*340; y = 290 + (i//3)*270
    b += f'<g transform="translate({x},{y})">{sh}</g>' + T(x, y+120, lab, 28)
save("print-2", b)

b = title("خطوات الطباعة")
steps = ["لوّن القالب","اضغط بثبات","ارفع للأعلى","كرّر بنظام"]
for i,lab in enumerate(steps):
    x = 1030 - i*280; y = 420
    b += f'<rect x="{x-120}" y="{y-170}" width="240" height="300" rx="18" fill="#FFFFFF" {ST}/>' + f'<circle cx="{x}" cy="{y-200}" r="22" fill="#F5B83D"/>' + T(x, y-190, str(i+1), 26)
    if i == 0: b += f'<ellipse cx="{x}" cy="{y}" rx="70" ry="50" fill="#E9C98D" {ST}/><path d="M{x+40},{y-110} L{x+5},{y-20}" stroke="#7A5230" stroke-width="12"/><path d="M{x+5},{y-20} l-10,25" stroke="#E03131" stroke-width="14" stroke-linecap="round"/>'
    if i == 1: b += f'<rect x="{x-80}" y="{y+20}" width="160" height="60" fill="#F1F3F5" {ST}/><ellipse cx="{x}" cy="{y-20}" rx="60" ry="40" fill="#E9C98D" {ST}/><path d="M{x},{y-140} L{x},{y-80}" {ST}/><polygon points="{x},{y-65} {x-14},{y-90} {x+14},{y-90}" fill="{INK}"/>'
    if i == 2: b += f'<rect x="{x-80}" y="{y+20}" width="160" height="60" fill="#F1F3F5" {ST}/>' + poly(star(x, y+50, 26, 12, 5, -math.pi/2), "#E03131") + f'<ellipse cx="{x}" cy="{y-90}" rx="60" ry="40" fill="#E9C98D" {ST}/><path d="M{x},{y-20} L{x},{y-40}" {ST}/>'
    if i == 3: b += ''.join(poly(star(x-70+(k%3)*70, y-60+(k//3)*90, 28, 13, 5, -math.pi/2), ["#E03131","#1971C2"][k%2]) for k in range(6))
    b += T(x, y+105, lab, 28)
save("print-3", b)

b = title("نظافة وسلامة")
b += f'<rect x="160" y="230" width="380" height="400" rx="16" fill="#F1F3F5" {ST}/>' + ''.join(f'<path d="M190,{270+i*30} L510,{270+i*30}" stroke="#ADB5BD" stroke-width="5"/>' for i in range(12)) + T(350, 690, "افرش جريدة")
b += f'<path d="M760,240 L880,240 L940,330 L940,640 L700,640 L700,330 Z" fill="#74C0FC" {ST}/><path d="M760,240 Q820,300 880,240" fill="none" {ST}/>' + T(820, 690, "البس مريلة")
b += f'<path d="M1000,560 q30,-60 60,0 q-30,40 -60,0" fill="#A5D8FF" {ST}/>' + T(1030, 620, "اغسل أدواتك", 24)
save("print-4", b)

# ===================== الشكل والأرضية =====================
def fish(x, y, s, col):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,0 C-30,-45 40,-45 60,0 C40,45 -30,45 -60,0 Z" fill="{col}"/><polygon points="55,0 95,-35 95,35" fill="{col}"/><circle cx="-30" cy="-8" r="7" fill="#FFFFFF"/></g>'
b = ''
for r in range(4):
    for c in range(6):
        x = 100+c*200; y = 100+r*200
        pos = (r+c) % 2 == 0
        b += f'<rect x="{x}" y="{y}" width="200" height="200" fill="{"#FFFFFF" if pos else "#1864AB"}"/>' + fish(x+100, y+100, 1.0, "#1864AB" if pos else "#FFFFFF")
b += f'<rect x="100" y="100" width="1200" height="800" fill="none"/>'
save("fg", f'<g transform="translate(-50,-50)">{b}</g>', bg="#FFFFFF")

b = title("الشكل والأرضية")
b += f'<rect x="200" y="200" width="800" height="460" rx="16" fill="#FFE8CC" {ST}/>' + fish(600, 430, 2.2, "#E8590C")
b += T(600, 720, "السمكة شكل، والمساحة البرتقالية الفاتحة حولها أرضية", 28)
save("fg-1", b)

b = title("موجبة وسالبة")
b += f'<rect x="680" y="200" width="380" height="380" fill="#FFFFFF" {ST}/>' + fish(870, 390, 2.0, "#1971C2") + T(870, 650, "موجبة: الشكل ملوّن")
b += f'<rect x="140" y="200" width="380" height="380" fill="#1971C2" {ST}/>' + fish(330, 390, 2.0, "#FFFFFF") + T(330, 650, "سالبة: الأرضية ملوّنة")
save("fg-2", b)

b = title("صناعة القالب")
b += f'<rect x="700" y="200" width="380" height="380" fill="#D9B98C" {ST}/>' + f'<g opacity=".95">{fish(890, 390, 2.0, "#FBFAF6")}</g>' + f'<path d="M890,390" />' + T(890, 650, "الجزء المفرّغ: قالب الأرضية")
b += fish(330, 390, 2.0, "#D9B98C") + f'<g transform="translate(330,390) scale(2)"><path d="M-60,0 C-30,-45 40,-45 60,0 C40,45 -30,45 -60,0 Z" fill="none" stroke="{INK}" stroke-width="2"/></g>' + T(330, 650, "الشكل المقصوص: قالب الشكل")
b += f'<path d="M560,300 l40,40 m0,-40 l-40,40" stroke="{INK}" stroke-width="5"/><circle cx="560" cy="300" r="10" fill="none" {ST}/><circle cx="560" cy="340" r="10" fill="none" {ST}/>'
save("fg-3", b)

b = title("تكوين متوازن بالتبادل")
for r in range(2):
    for c in range(3):
        x = 270+c*230; y = 180+r*230; pos = (r+c)%2==0
        b += f'<rect x="{x}" y="{y}" width="220" height="220" fill="{"#FFFFFF" if pos else "#E8590C"}" {ST}/>' + fish(x+110, y+110, 1.2, "#1864AB" if pos else "#FFFFFF")
save("fg-4", b)

# ===================== الحبال =====================
b = f'<rect x="0" y="600" width="1200" height="200" fill="#E9DCC4"/>'
b += pot(380, 640, 230, 380, 11, "#C9875C", "#B8754A") + pot(780, 640, 300, 300, 9, "#B8754A", "#A36440")
b += f'<g transform="translate(1030,600)">' + ''.join(f'<circle r="{18+i*16}" fill="none" stroke="#C9875C" stroke-width="16"/>' for i in range(4)) + '</g>'
save("coil", b, bg="#F6EFE4")

b = title("الطين والخزف")
b += f'<path d="M180,560 C160,420 300,380 360,420 C420,380 520,420 500,560 Z" fill="#A87C5A" {ST}/>' + T(340, 640, "طين لين")
b += f'<path d="M560,420 L640,420" {ST} stroke-width="6"/><polygon points="650,420 620,402 620,438" fill="{INK}"/>'
b += f'<rect x="700" y="260" width="300" height="300" rx="30" fill="#5C677D" {ST}/><rect x="760" y="330" width="180" height="150" rx="14" fill="#FF922B" {ST}/>' + ''.join(f'<path d="M{790+i*40},460 q10,-30 0,-60" stroke="#FFE066" stroke-width="6" fill="none"/>' for i in range(4)) + T(850, 640, "الفرن يحوّله إلى خزف")
save("coil-1", b)

b = title("دحرجة الحبل الطيني")
b += f'<rect x="150" y="470" width="900" height="40" rx="8" fill="#D9C4A6" {ST}/><rect x="260" y="430" width="680" height="40" rx="20" fill="#C9875C" {ST}/>'
for x in (430, 770):
    b += f'<path d="M{x-80},420 C{x-80},330 {x+80},330 {x+80},420 Z" fill="#FFD8A8" {ST}/><path d="M{x-120},380 L{x-160},380 M{x+120},380 L{x+160},380" stroke="#8A94A6" stroke-width="5"/><polygon points="{x-170},380 {x-150},368 {x-150},392" fill="#8A94A6"/><polygon points="{x+170},380 {x+150},368 {x+150},392" fill="#8A94A6"/>'
b += T(600, 600, "سمك متساوٍ تقريباً كسمك القلم", 30)
save("coil-2", b)

b = title("بناء الآنية حبلاً فوق حبل")
for i in range(3):
    x = 1000 - i*400
    b += f'<ellipse cx="{x}" cy="600" rx="130" ry="30" fill="#B8754A" {ST}/>'
    b += pot(x, 590, 220, 60*(i+1)*1.4, 2+i*3, "#C9875C", "#B8754A") if i else ''
    b += f'<circle cx="{x}" cy="230" r="22" fill="#F5B83D"/>' + T(x, 240, str(i+1), 26)
b += T(1000, 680, "القاعدة", 28) + T(600, 680, "الحبال الأولى", 28) + T(200, 680, "الجدار كاملاً", 28)
save("coil-3", b)

b = title("الجفاف والحرق والتلوين")
b += pot(250, 600, 180, 260, 8, "#C9875C", "#B8754A") + T(250, 680, "يجف في الظل")
b += f'<rect x="460" y="300" width="280" height="300" rx="26" fill="#5C677D" {ST}/>' + pot(600, 560, 120, 180, 6, "#E8590C", "#D9480F") + T(600, 680, "يُحرق في الفرن")
b += pot(950, 600, 180, 260, 8, "#1971C2", "#F5B83D") + T(950, 680, "يُلوَّن")
save("coil-4", b)

# ===================== تشكيلات مبتكرة =====================
def spiral(x, y, turns, r0, gap, col, w=12):
    pts = []
    for i in range(int(turns*60)):
        a = i/60*2*math.pi
        r = r0 + gap*a/(2*math.pi)
        pts.append(f"{x+r*math.cos(a):.1f},{y+r*math.sin(a):.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
def sshape(x, y, s, col):
    return spiral(x-s, y, 1.6, 2, s/2.2, col) + spiral(x+s, y, 1.6, 2, s/2.2, col).replace("polyline", "polyline transform=\"rotate(180 %d %d)\"" % (x+s, y))
b = f'<circle cx="600" cy="400" r="330" fill="#D9B98C" {ST}/>'
for k in range(8):
    a = k*math.pi/4
    b += spiral(600+210*math.cos(a), 400+210*math.sin(a), 2.2, 3, 22, "#B8754A", 14)
b += spiral(600, 400, 3, 4, 30, "#8D5524", 16)
save("coilc", b, bg="#F6EFE4")

b = title("أشكال الحبال")
forms = [("حلزون", spiral(0, 0, 3, 3, 22, "#C9875C", 14)),
         ("حرف S", spiral(-45, 0, 1.8, 2, 22, "#C9875C", 14) + f'<g transform="rotate(180 45 0)">{spiral(45, 0, 1.8, 2, 22, "#C9875C", 14)}</g>' + f'<path d="M-45,40 C-10,40 10,-40 45,-40" stroke="#C9875C" stroke-width="14" fill="none"/>'),
         ("موجة", f'<path d="M-100,0 q25,-50 50,0 t50,0 t50,0 t50,0" stroke="#C9875C" stroke-width="14" fill="none" stroke-linecap="round"/>'),
         ("ضفيرة", ''.join(f'<path d="M-100,{-10+k*10} q25,{(-1)**k*30} 50,0 t50,0 t50,0 t50,0" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>' for k,c in enumerate(["#C9875C","#A36440","#D9B98C"]))),
         ("حلقة", f'<circle r="60" fill="none" stroke="#C9875C" stroke-width="16"/>'),
         ("قلب", f'<g transform="translate(-35,0)">{spiral(0,0,1.7,2,20,"#C9875C",14)}</g><g transform="translate(35,0) scale(-1,1)">{spiral(0,0,1.7,2,20,"#C9875C",14)}</g><path d="M-75,10 L0,90 L75,10" stroke="#C9875C" stroke-width="14" fill="none" stroke-linecap="round"/>')]
for i,(lab,sh) in enumerate(forms):
    x = 1020 - (i%3)*340; y = 280 + (i//3)*270
    b += f'<g transform="translate({x},{y})">{sh}</g>' + T(x, y+125, lab, 28)
save("coilc-1", b)

b = title("أفكار للابتكار")
# vase of spirals
b += f'<path d="M190,640 L250,340 L350,340 L410,640 Z" fill="#D9B98C" {ST}/>' + ''.join(spiral(250+(k%2)*100, 400+(k//2)*80, 1.6, 2, 12, "#A36440", 9) for k in range(6)) + T(300, 700, "مزهرية حلزونية", 28)
# basket
b += f'<path d="M500,640 L470,380 L730,380 L700,640 Z" fill="none" {ST}/>' + ''.join(f'<path d="M{480+i*30},380 L{510+i*25},640" stroke="#C9875C" stroke-width="10"/>' for i in range(9)) + ''.join(f'<path d="M{475+i*3},{420+i*55} L{725-i*3},{420+i*55}" stroke="#A36440" stroke-width="10"/>' for i in range(4)) + T(600, 700, "سلة الحبال", 28)
# pen holder
b += f'<rect x="830" y="380" width="200" height="260" rx="12" fill="#D9B98C" {ST}/>' + ''.join(f'<path d="M840,{420+i*50} q22,-25 45,0 t45,0 t45,0 t45,0" stroke="#A36440" stroke-width="9" fill="none"/>' for i in range(5)) + ''.join(f'<path d="M{870+i*45},380 L{880+i*40},290" stroke="{c}" stroke-width="12" stroke-linecap="round"/>' for i,c in enumerate(["#E03131","#1971C2","#2E8B57"])) + T(930, 700, "حامل أقلام", 28)
save("coilc-2", b)

b = title("من الفكرة إلى العمل")
b += f'<rect x="140" y="220" width="280" height="360" rx="12" fill="#FFFFFF" {ST}/>' + f'<path d="M200,520 L230,320 L330,320 L360,520 Z" fill="none" stroke="#8A94A6" stroke-width="3" stroke-dasharray="8 6"/>' + spiral(280, 400, 1.5, 2, 14, "#8A94A6", 4) + T(280, 640, "ارسم الفكرة")
b += f'<path d="M460,400 L560,400" {ST} stroke-width="6"/><polygon points="570,400 540,382 540,418" fill="{INK}"/>'
b += ''.join(f'<rect x="{620}" y="{260+i*60}" width="200" height="36" rx="18" fill="#C9875C" {ST}/>' for i in range(5)) + T(720, 640, "جهّز الحبال")
b += f'<path d="M860,400 L940,400" {ST} stroke-width="6"/><polygon points="950,400 920,382 920,418" fill="{INK}"/>'
b += f'<path d="M980,560 L1010,320 L1110,320 L1140,560 Z" fill="#D9B98C" {ST}/>' + spiral(1060, 440, 1.6, 2, 14, "#A36440", 9) + T(1060, 640, "ركّب وجفّف")
save("coilc-3", b)

b = title("أعرض عملي")
b += f'<rect x="200" y="560" width="800" height="40" fill="#8D5524" {ST}/>'
b += f'<path d="M300,560 L330,380 L430,380 L460,560 Z" fill="#D9B98C" {ST}/>' + spiral(380, 470, 1.6, 2, 13, "#A36440", 9)
b += f'<circle cx="600" cy="470" r="90" fill="#C9875C" {ST}/>' + spiral(600, 470, 2.5, 2, 13, "#8D5524", 9)
b += pot(830, 560, 150, 200, 7, "#C9875C", "#B8754A")
for x,lab in [(380,"الفكرة"),(600,"الأشكال"),(830,"الاتزان")]:
    b += f'<rect x="{x-70}" y="640" width="140" height="50" rx="12" fill="#FFF3BF" {ST}/>' + T(x, 675, lab, 24)
save("coilc-4", b)
print(len(os.listdir(OUT)))
