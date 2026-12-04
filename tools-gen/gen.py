import json,re,sys,os
sys.path.insert(0,'/home/claude/gen');from icons import *
OUT='/home/claude/work/out/img/'
miss=json.load(open('/home/claude/miss.json'))
BG={'sci':('#eef8ff','#d6ecf7','#2a6fb0'),'soc':('#fdf1dc','#f3dcb2','#8a5a24'),'life':('#fff1ec','#fde0d6','#b8506b'),'art':('#fbf6ea','#efe2c4','#7a4b16')}
def esc(t):return t.replace('&','و').replace('<','').replace('>','')
def T(x,y,t,sz,c,w='bold',anchor='middle'):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" font-weight="{w}" text-anchor="{anchor}" direction="rtl">{esc(t)}</text>'
def clean(s):return re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',s)).strip()
def short(s,n=24):
    s=clean(s).strip(' :،.')
    if len(s)<=n:return s
    w=s.split(' ');o=''
    for x in w:
        if len(o+' '+x)>n:break
        o=(o+' '+x).strip()
    return o or s[:n]
def labels(b):
    if 'class="flow"' in b: return 'flow',[short(x,22) for x in re.findall(r'<span>(.*?)</span>',b)][:5]
    if '<tr' in b:
        rows=re.findall(r'<tr>(.*?)</tr>',b,re.S);out=[]
        for r in rows[1:]:
            c=re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)
            if c: out.append(short(c[0],20))
        return 'cards',out[:5]
    t=re.findall(r'<div class="tile">\s*<b>(.*?)</b>',b)
    if t: return 'cards',[short(x,22) for x in t][:5]
    li=re.findall(r'<li>(.*?)</li>',b,re.S)
    if li:
        return 'cards',[short(re.findall(r'<b>(.*?)</b>',x)[0] if '<b>' in x else x,22) for x in li][:5]
    bs=[short(x,22) for x in re.findall(r'<b>(.*?)</b>',b)]
    bs=[x for x in dict.fromkeys(bs) if x][:4]
    return 'chips',bs
def panel(kind,labs,ac):
    o=''
    if not labs:return o
    if kind=='flow':
        n=len(labs);h=min(58,300//n);y0=135+(300-n*h)//2
        for i,l in enumerate(labs):
            y=y0+i*h
            o+=R(470,y,300,h-16,'#fffaf0',12,f'stroke="{ac}" stroke-width="2.5"')+T(620,y+(h-16)/2+7,l,19,ac)
            if i<n-1:o+=P(f'M620 {y+h-14} v10','none',ac,3)+P(f'M613 {y+h-8} l7 8 l7-8','none',ac,3)
        return o
    n=len(labs);h=min(62,310//n);y0=135+(310-n*h)//2
    for i,l in enumerate(labs):
        y=y0+i*h
        o+=R(470,y,300,h-14,'#ffffff',14,f'opacity=".92" stroke="{ac}" stroke-width="2"')+C(750,y+(h-14)/2,9,ac)+T(605,y+(h-14)/2+7,l,19,'#333')
    return o
# ---- scenes: return svg body drawn in left zone (x 20..450, y 90..440)
def ground(c='#e8d2a4'):return P('M20 400 Q235 380 450 395 V440 H20Z',c)
S={}
def s(k,i):return lambda f:S.__setitem__((k,i),f) or f
# science
S[('sci-scientist',0)]=lambda:magnifier(170,250,1.6)+flask(330,300,1.4)+C(140,230,8,'#fff')
S[('sci-scientist',2)]=lambda:bulb(240,250,1.8)+plant(110,390,.9,False)+sun(380,150,30)
S[('sci-scientist',3)]=lambda:lamp(130,280,1.3)+plant(250,390,1,False)+plant(360,390,.6,False)+T(250,425,'مستقل ← تابع',20,'#2a6fb0')
S[('sci-scientist',4)]=lambda:eye(140,190,1.2)+ruler(320,200,1.1)+magnifier(140,330,1)+checklist(330,330,.9)
S[('sci-safety',0)]=lambda:goggles(235,200,1.6)+flask(150,340,1)+hazard(330,330,1.1,'!')
S[('sci-safety',2)]=lambda:glove(160,270,1.4)+goggles(330,190,1)+flask(330,330,1)
S[('sci-safety',3)]=lambda:broom(170,270,1.6)+R(270,300,140,90,'#7fb8d9',10)+T(340,355,'♻',50,'#fff')
S[('sci-safety',4)]=lambda:hazard(140,200,1.2,'!')+hazard(330,200,1.2,'✂')+hazard(140,340,1.2,'♨')+hazard(330,340,1.2,'☣')
S[('sci-classify',0)]=lambda:fish(130,190,1.4)+frog(320,200,1.3)+bird(140,330,2.5,'#3d5a80')+tree(330,400,1.2)+plant(230,400,.6,False)
S[('sci-classify',2)]=lambda:tag(235,190,1.6)+leopard(235,330,1.3)
S[('sci-classify',4)]=lambda:fish(120,180,1.2)+frog(330,180,1.1)+bird(120,320,2.5)+leopard(320,330,.9)+P('M60 260 H420','none','#2a6fb0',3,'stroke-dasharray="8 6"')
S[('sci-classify',5)]=lambda:fork(235,260,2.2)
S[('sci-plants',0)]=lambda:plant(235,380,2.2)+C(380,160,30,'#7cc35f','stroke="#3f8a3a" stroke-width="4"')+C(380,160,10,'#2f6e25')
S[('sci-plants',4)]=lambda:plant(235,390,2)+T(110,170,'O₂',36,'#2a6fb0')+T(370,170,'CO₂',36,'#8a5a24')+C(100,230,6,'#9fd3f5')+C(120,260,5,'#9fd3f5')+C(360,230,6,'#ccc')
S[('sci-repro',0)]=lambda:plant(140,390,1.2,False)+plant(250,390,.8,False)+plant(340,390,.5,False)+frog(330,230,1)+P('M120 200 q100-60 200 0','none','#4f8a3a',4,'stroke-dasharray="8 6"')
S[('sci-repro',2)]=lambda:cell(130,250,40,'#bfe3ff','#3d7ea6')+T(205,262,'+',46,'#555')+cell(280,250,55,'#ffd6e4','#b83b66')+T(370,262,'=',46,'#555')+cell(235,370,45,'#d8f5d0','#3f8a3a')
S[('sci-repro',4)]=lambda:dna(140,260,1.6)+ruler(330,200,.9)+book(330,330,.9,'#4aa3df')
S[('sci-lifecycle',0)]=lambda:arrowc(235,265,120)+plant(235,215,.55,False)+C(235,140,10,'#a0764b')+flower(345,345,.6)+plant(125,345,.4,False)
S[('sci-lifecycle',1)]=lambda:flower(235,420,3.2)
S[('sci-relations',4)]=lambda:flower(170,400,2)+bee(320,200,1.6)+P('M300 220 q-60 60-120 40','none','#c9a227',3,'stroke-dasharray="6 6"')
S[('sci-adapt',4)]=lambda:ground('#e8c48e')+cactus(160,400,1.8)+sun(370,150,35)+plant(340,400,.8,False)
S[('sci-adapt',5)]=lambda:''.join(bird(80+i*50,150+(i%3)*25,2) for i in range(6))+tree(140,400,1.4,'#a3a35a')+tree(340,400,1.4)+P('M180 300 h120','none','#4f8a3a',5)+P('M290 290 l15 10 l-15 10','none','#4f8a3a',5)
S[('sci-cycles',3)]=lambda:cloud(235,160,1.6,'#e3f1fa')+T(235,170,'N₂ 78٪',22,'#2a6fb0')+plant(160,400,1.1)+plant(320,400,1.1)+''.join(C(a,425,4,'#9a6fb0') for a in range(120,360,25))+arrowc(235,300,70,'#9a6fb0')
S[('sci-changes1',1)]=lambda:rock(80,400,.7)+grass(180,400,1)+tree(280,400,.8,'#7cc35f')+tree(380,400,1.3)+P('M70 300 H410','none','#4f8a3a',3,'stroke-dasharray="8 6"')+P('M400 292 l12 8 l-12 8','#4f8a3a')
S[('sci-changes1',2)]=lambda:ground('#6b6b6b')+rock(150,400,1.6)+rock(330,400,1.1)+grass(330,365,.6)+C(260,330,8,'#7cc35f')
S[('sci-changes1',3)]=lambda:ground('#7a5230')+fire(130,400,1.6)+tree(240,400,.6,'#555')+grass(330,400,1.2)+tree(380,400,.8,'#7cc35f')
S[('sci-changes1',4)]=lambda:rock(130,250,1.1)+T(130,300,'الأولي',22,'#555')+grass(330,240,1.2)+tree(380,240,.6)+T(340,300,'الثانوي',22,'#3f8a3a')+P('M235 160 V400','none','#999',3,'stroke-dasharray="6 6"')
S[('sci-changes2',1)]=lambda:ground('#e0b35a')+leopard(235,330,2)+T(235,180,'⚠',60,'#e53935')
S[('sci-changes2',2)]=lambda:ground('#a8d08d')+''.join(plant(80+i*55,400,.5+(i%2)*.15,False) for i in range(7))+T(235,190,'نوع دخيل',30,'#b83b66')
S[('sci-changes2',4)]=lambda:ground('#e8c48e')+''.join(tree(60+i*50,400-(i%2)*20,.9+(i%3)*.2) for i in range(8))+sun(380,150,30)
# art
S[('art-minarets',0)]=lambda:dome(235,410,1.5)
S[('art-stencilpat',1)]=lambda:''.join(star8(90+c*100,170+r*95,30,['#2f8f5b','#c97b4a'][(c+r)%2]) for c in range(4) for r in range(3))
S[('art-slabs',2)]=lambda:G('translate(235,300)',P('M-90 0 L0-45 L90 0 L0 45Z','#d99a6c')+P('M-90 0 V80 L0 125 V45Z','#c27f52')+P('M90 0 V80 L0 125 V45Z','#a8673f'))+T(235,180,'قاعدة + 4 جدران',24,'#7a4b16')
# social
sky=lambda:''.join(C((i*97)%430+20,(i*53)%330+100,1.5,'#fff') for i in range(40))
S[('soc-solar',0)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+G('translate(235,265)',''.join(f'<ellipse rx="{150-i*12}" ry="{50-i*4}" fill="none" stroke="#c9b6ff" stroke-width="{3-i*.3}" opacity=".6" transform="rotate({i*25})"/>' for i in range(6))+C(0,0,18,'#fff3c4'))
S[('soc-solar',1)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+sun(70,265,45)+''.join(C(130+i*42,265,r,c) for i,(r,c) in enumerate([(5,'#aaa'),(8,'#e8c07a'),(9,'#4aa3df'),(7,'#d9623b'),(20,'#d9a35f'),(17,'#e8d08a'),(12,'#9fe0e8'),(12,'#3d6bd9')]))
S[('soc-solar',2)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+sun(60,265,35)+''.join(C(110+i*30,265,r,c) for i,(r,c) in enumerate([(5,'#aaa'),(8,'#e8c07a'),(9,'#4aa3df'),(7,'#d9623b')]))+''.join(C(260+i*48,265,r,c) for i,(r,c) in enumerate([(22,'#d9a35f'),(18,'#e8d08a'),(13,'#9fe0e8'),(13,'#3d6bd9')]))+P('M235 130 V400','none','#fff',2,'stroke-dasharray="6 6"')+T(145,160,'صخرية',22,'#fff')+T(340,160,'غازية',22,'#fff')
S[('soc-shape',0)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+G('translate(235,265) scale(1.08,1)',globe(0,0,120)[len('<g transform="translate(0,0)">'):-4])
S[('soc-shape',1)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+globe(150,270,70)+C(340,270,55,'#d9d9d9')+P('M300 230 a55 55 0 0 1 0 80 a40 55 0 0 0 0-80z','#333',extra='opacity=".7"')+P('M225 270 h50','none','#ffd24d',3,'stroke-dasharray="6 5"')
S[('soc-shape',2)]=lambda:globe(235,260,130)+P('M105 260 H365','none','#e53935',4)+T(235,250,'40,075 كم',24,'#fff')
S[('soc-coords',0)]=lambda:globe(235,265,150,True)
S[('soc-coords',1)]=lambda:globe(235,265,150,True)+P('M85 265 H385','none','#e53935',6)+T(235,255,'0°',22,'#fff')
S[('soc-coords',2)]=lambda:globe(235,265,150,True)+P('M235 115 V415','none','#ffca28',6)+T(255,140,'غرينتش',20,'#fff','bold','start')
S[('soc-motion',0)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+orbit(235,265,1.6)
S[('soc-motion',1)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+G('translate(235,265) rotate(-23.5)',globe(0,0,110)+P('M0-140 V140','none','#fff',3,'stroke-dasharray="8 6"'))+sun(70,140,30)+arrowc(235,265,140,'#ffd24d')
S[('soc-motion',2)]=lambda:R(20,90,430,350,'#14213d',20)+sky()+orbit(235,265,1.8)+T(235,410,'365¼ يوماً',22,'#ffd24d')
S[('soc-surface',0)]=lambda:globe(235,265,140)+R(110,395,250,16,'#e0b35a',8)+R(110,395,177,16,'#4aa3df',8)
S[('soc-surface',1)]=lambda:R(20,90,430,350,'#4aa3df',20)+G('translate(235,265) scale(1.6)',''.join(P(d,'#6cbf5a','#3f8a3a',1.5) for d in ['M-120-60 q30-20 60 0 q-10 30-40 40 q-20-10-20-40z','M-90 10 q20 0 25 20 q-5 30-20 45 q-15-30-5-65z','M-20-55 q40-10 70 5 q10 25-20 30 q-30-5-50-35z','M-15-10 q30 0 35 25 q-10 30-30 35 q-15-25-5-60z','M60-20 q50-15 80 10 q-5 30-45 30 q-30-10-35-40z','M90 45 q25-5 30 15 q-15 10-30-15z']))
S[('soc-surface',2)]=lambda:R(20,90,430,350,'#cfe8f7',20)+mountain(130,400,1)+R(220,320,160,80,'#c9a27a')+P('M20 400 H450 V440 H20Z','#a8d08d')+P('M380 400 q20-30 70-20 V440 H380z','#4aa3df')
S[('soc-ancient',0)]=lambda:ground()+P('M20 415 q120-20 220 0 t210 0','none','#4aa3df',8)+''.join(plant(60+i*40,400,.35,False) for i in range(4))+house(260,390,.8)+ziggurat(380,395,.8)
S[('soc-ancient',1)]=lambda:ground()+pyramid(130,400,1.4)+pyramid(240,400,.9)+ziggurat(360,400,1)
S[('soc-ancient',2)]=lambda:ground('#d98a6a')+petra(235,400,1.6)
S[('soc-islamic',0)]=lambda:ground()+dome(235,400,1.4)+book(80,170,.6)
S[('soc-islamic',1)]=lambda:star8(235,250,90)+star8(235,250,50,'#c97b4a')
S[('soc-islamic',2)]=lambda:ground()+dome(120,400,.8)+dome(330,400,.8,'#3d6bd9')+palm(230,400,.8)
S[('soc-sciences',0)]=lambda:book(235,270,2.4)+T(235,230,'اقرأ',28,'#fff')
S[('soc-sciences',1)]=lambda:astrolabe(140,250,1.6)+flask(340,300,1.2,'#9fd3f5')+book(340,170,.6,'#8a5a24')
S[('soc-sciences',2)]=lambda:ground()+dome(235,400,1.2)+book(90,180,.6,'#3d6bd9')+book(380,180,.6,'#8a5a24')
S[('soc-arts',0)]=lambda:ground()+dome(235,400,1.5)
S[('soc-arts',1)]=lambda:arch(140,330,1.4)+dome(340,400,.9)
S[('soc-arts',2)]=lambda:''.join(star8(110+c*125,180+r*130,45,['#2f8f5b','#3d6bd9','#c97b4a'][(c+r)%3]) for c in range(3) for r in range(2))
S[('soc-economy',0)]=lambda:ground('#a8d08d')+''.join(plant(60+i*45,400,.45,False) for i in range(5))+arrowc(370,300,45,'#4aa3df')+R(355,330,30,70,'#8c6a3e')+pot(370,230,.8)
S[('soc-economy',1)]=lambda:ground()+camel(110,390,1.5)+camel(220,390,1.2)+ship(360,330,1.1)
S[('soc-economy',2)]=lambda:coins(235,260,2.6)
S[('soc-plan',0)]=lambda:target(170,260,1.6)+checklist(350,270,1.2)
S[('soc-plan',1)]=lambda:''.join(C(80+i*75,260,26,['#e53935','#f6b21b','#4aa3df','#2e9e5b','#9a6fb0'][i])+T(80+i*75,270,str(i+1),26,'#fff') for i in range(5))+P('M110 260 H390','none','#999',3,'stroke-dasharray="6 6"')
S[('soc-plan',2)]=lambda:target(235,270,2.4)
S[('soc-time',0)]=lambda:clock(235,265,130)
S[('soc-time',1)]=lambda:phone(150,270,1.6)+clock(340,270,60)+T(340,370,'تسويف',24,'#e53935')
S[('soc-time',2)]=lambda:checklist(140,270,1.5)+clock(340,270,70)
S[('soc-arabia',0)]=lambda:arabia(235,265,1.75)
S[('soc-arabia',1)]=lambda:ground()+''.join(tent(80+i*80,400,1) for i in range(5))+camel(370,330,.9)+palm(60,400,.8)
S[('soc-arabia',2)]=lambda:ground()+tent(150,400,2.2)+R(270,345,70,50,'#c9a227',8)+P('M340 355 q25 0 25 18 q0 15-25 15','none','#c9a227',5)+C(305,330,10,'#fffaf0')+palm(400,400,.8)
S[('soc-before',0)]=lambda:ground()+mountain(90,400,.8)+mountain(390,400,.7)+kaaba(235,400,1.6)
S[('soc-before',1)]=lambda:ground('#e8d2a4')+''.join(tent(80+i*70,400,.9) for i in range(3))+sheep(330,370,1.3)+palm(410,400,.7)
S[('soc-before',2)]=lambda:ground()+sheep(110,380,1.2)+camel(250,385,1.1)+ship(380,240,.6).replace('#4aa3df','#d9a35f')
S[('soc-wahy',0)]=lambda:R(20,90,430,350,'#1f2f4f',20)+sky()+light(235,260,1.3)+mountain(235,420,1.6,'#6b4a3a',True)
S[('soc-wahy',1)]=lambda:ground()+house(140,400,1.3)+kaaba(330,400,1)+mountain(420,400,.4)
S[('soc-wahy',2)]=lambda:star8(235,250,90,'#2f8f5b')+''.join(C(235+120*math.cos(math.radians(a)),250+120*math.sin(math.radians(a)),14,'#c9a227') for a in range(0,360,45))
S[('soc-hijra',0)]=lambda:ground()+kaaba(130,400,1)+P('M200 360 q60-60 120 0','none','#8c6a3e',4,'stroke-dasharray="8 6"')+dome(370,400,.55)
S[('soc-hijra',1)]=lambda:R(20,90,430,350,'#1f2f4f',20)+sky()+mountain(150,420,1.1,'#6b4a3a',True)+P('M230 390 q80-80 190-60','none','#e0b35a',4,'stroke-dasharray="8 6"')+camel(380,330,.8)+P('M70 140 a22 22 0 1 0 16 38 a17 17 0 1 1-16-38z','#fbe7a1')
S[('soc-hijra',2)]=lambda:ground('#d6bf92')+dome(235,400,1.4)+palm(70,400,.8)+palm(410,400,.7)
# life
S[('life-weight',0)]=lambda:scale_(235,330,2.2)+ruler(235,170,1.6)
S[('life-weight',1)]=lambda:bowl(130,300,1).replace('#f0a24a','#d9623b')+salad(340,300,1)+T(130,390,'✗',40,'#e53935')+T(340,390,'✓',40,'#2e9e5b')
S[('life-weight',2)]=lambda:''.join(C(150+((i*37)%180),180+((i*53)%200),20,'#e53935',f'opacity="{.4+(i%3)*.2}"') for i in range(12))+T(330,300,'Fe',60,'#8a5a24')
S[('life-body',0)]=lambda:soap(150,290,1.6)+glass(340,280,1.1)
S[('life-body',1)]=lambda:tooth(140,270,1.6)+brush(330,220,1.2)+R(270,300,120,30,'#e0f2fe',8)
S[('life-body',2)]=lambda:soap(235,300,2)+''.join(C(120+i*60,170,10,'#9fd3f5') for i in range(5))
S[('life-app1',0)]=lambda:bag(235,280,2.2)
S[('life-app1',1)]=lambda:sun(110,180,35)+glass(330,200,.9)+clock(130,340,55)+bowl(330,350,.9)
S[('life-deal',0)]=lambda:bubble(170,220,1.6)+bubble(320,330,1.4,'#2e9e5b')
S[('life-deal',1)]=lambda:house(235,300,2)+heart(235,170,1.1)
S[('life-deal',2)]=lambda:bubble(160,220,1.5,'#9a6fb0')+bubble(320,330,1.4,'#f6b21b')+eye(320,190,.7)
S[('life-friend',0)]=lambda:hands(235,270,2.2)
S[('life-friend',1)]=lambda:heart(150,260,2)+shield(330,270,1.4)
S[('life-friend',2)]=lambda:hands(235,220,1.5)+bubble(235,350,1.2,'#2e9e5b')
S[('life-time',0)]=lambda:clock(235,265,130)+heart(370,140,.7)
S[('life-time',1)]=lambda:phone(150,270,1.6)+clock(340,270,60)+T(340,370,'لاحقاً؟',24,'#e53935')
S[('life-time',2)]=lambda:checklist(140,270,1.5)+clock(340,270,70)
S[('life-app2',0)]=lambda:masks(235,260,2.3)
S[('life-protect',0)]=lambda:shield(235,270,2.4)
S[('life-protect',1)]=lambda:R(80,190,310,150,'#e53935',75)+T(235,285,'لا',90,'#fff')
S[('life-protect',2)]=lambda:phone(170,270,1.8)+shield(340,260,1.2)
S[('life-app3',0)]=lambda:masks(170,250,1.4)+shield(350,280,1.2)
S[('life-sew',0)]=lambda:needle(235,260,2)
S[('life-sew',1)]=lambda:button_(130,230,1.6)+R(260,190,120,40,'#9aa5b1',20)+C(290,210,12,'#555')+C(350,210,12,'#ccc')+R(100,320,280,60,'#9fd3f5',10)+P('M110 350 H370','none','#fff',4,'stroke-dasharray="10 6"')
S[('life-sew',2)]=lambda:R(60,170,350,240,'#9fd3f5',18)+button_(235,290,2.4)+P('M235 290 L360 160','none','#e53935',3)
S[('life-app4',0)]=lambda:wallet(235,280,2.4)
S[('life-soup',0)]=lambda:bowl(150,300,1.2)+bowl(340,300,1,'#e8d08a')
S[('life-soup',1)]=lambda:pot(235,300,2.2)+fire(235,420,.6)+soap(380,180,.6)
S[('life-soup',2)]=lambda:bowl(235,290,2.2)
S[('life-salad',0)]=lambda:salad(235,300,2.4)
S[('life-salad',1)]=lambda:salad(130,300,1.1)+''.join(C(330+a,290+b,14,c) for a,b,c in ((-20,0,'#e53935'),(10,-10,'#f6b21b'),(25,12,'#9a6fb0'),(0,15,'#7cc35f')))+P('M270 300 q60 70 120 0z','#fff','#c9a27a',4)
S[('life-salad',2)]=lambda:soap(140,250,1.3)+R(260,250,150,100,'#e6c26a',12)+salad(335,260,.5)
S[('life-drinks',0)]=lambda:glass(235,280,2.6)
S[('life-drinks',1)]=lambda:glass(110,290,1.1)+glass(235,290,1.1,'#fff')+glass(360,290,1.1,'#ff8c42')+T(110,390,'✓',36,'#2e9e5b')+T(235,390,'✓',36,'#2e9e5b')+T(360,390,'باعتدال',22,'#e08a00')
S[('life-drinks',2)]=lambda:glass(170,290,1.6,'#fff3c4')+P('M330 230 q50 20 40 90 q-30-40-80-40 q10-40 40-50z','#ffe066','#c9a227',3)
S[('life-dates',0)]=lambda:dates(235,280,3)
S[('life-dates',1)]=lambda:palm(235,420,2.4)+''.join(C(235+a,190+b,9,c) for a,b,c in ((-20,10,'#7cc35f'),(-5,18,'#ffd24d'),(10,10,'#c97b4a'),(22,20,'#7a3b12')))
S[('life-dates',2)]=lambda:''.join(C(150+i*45,300+(i%2)*25,22,'#7a3b12') for i in range(5))+''.join(C(150+i*45+5,293+(i%2)*25,3,'#fff') for i in range(5))+P('M120 330 q115 60 230 0','none','#c9a27a',6)
S[('life-home',1)]=lambda:house(235,320,2.1)+checklist(400,180,.5)
S[('life-home',5)]=lambda:house(170,320,1.3)+broom(340,290,1.4)+heart(340,160,.8)
S[('life-app5',0)]=lambda:table_(235,290,2.3)
S[('life-app5',1)]=lambda:table_(200,310,1.6)+checklist(390,200,.7)
def build(o):
    sub=o['sub'];a,b,ac=BG[sub];kind,labs=labels(o['b'])
    sc=S[(o['k'],o['i'])]()
    body=f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><clipPath id="cl"><rect x="20" y="90" width="430" height="350" rx="20"/></clipPath></defs><rect width="800" height="450" fill="url(#g)"/>'
    body+=R(20,90,430,350,'#ffffff',20,'opacity=".45"')+f'<g clip-path="url(#cl)">{sc}</g>'
    body+=T(400,62,o['h'],34,ac)+P('M330 78 H470','none',ac,3,'opacity=".5"')+panel(kind,labs,ac)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" font-family="Tahoma,Arial,sans-serif">{body}</svg>'
done=[]
for o in miss:
    if o['k'] in('soc-ghazawat','soc-shamail','soc-wada') or o['k']=='sci-energy2':continue
    if (o['k'],o['i']) not in S: print('NOSCENE',o['k'],o['i']);continue
    fn=f"{o['sub']}/{o['k']}-{o['i']+1}.svg";os.makedirs(OUT+o['sub'],exist_ok=True)
    open(OUT+fn,'w').write(build(o));done.append((o['k'],o['i'],'img/'+fn))
json.dump(done,open('/home/claude/done.json','w'));print(len(done))
