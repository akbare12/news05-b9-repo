from PIL import Image, ImageDraw, ImageFont
import textwrap, math, random
W=1024
SER="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SAN="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COND="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,W),(243,234,216)); d=ImageDraw.Draw(img)
INK=(24,28,32); CREAM=(250,246,235); GOLD=(232,176,75); RED=(178,34,34)
TEAL=(14,47,56); TEAL2=(18,70,82); MUT=(95,90,80)
def wrap(t,font,width):
    words=t.split(); lines=[]; cur=""
    for w in words:
        s=(cur+" "+w).strip()
        if d.textlength(s,font=font)<=width: cur=s
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,width=None,lh=None,maxlines=9):
    lines=wrap(t,font,width) if width else [t]
    lh=lh or int(font.size*1.18)
    for i,ln in enumerate(lines[:maxlines]): d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+min(len(lines),maxlines)*lh
def pill(x,y,t,bg):
    f=F(BOLD,8); w=int(d.textlength(t,font=f))+10
    d.rounded_rectangle([x,y,x+w,y+14],7,fill=bg); d.text((x+5,y+2),t,font=f,fill=(255,255,255)); return w
def scene(x,y,w,h,kind,seed):
    pal=[((28,52,86),(214,120,64)),((16,74,80),(240,190,90)),((70,38,72),(230,150,90)),((24,84,60),(210,220,140)),((90,30,34),(245,170,80)),((34,44,96),(150,200,230))]
    top,acc=pal[seed%len(pal)]; rnd=random.Random(seed*17+9)
    for i in range(h):
        r=int(top[0]+(acc[0]-top[0])*i/max(h,1)*.55); g=int(top[1]+(acc[1]-top[1])*i/max(h,1)*.55); b=int(top[2]+(acc[2]-top[2])*i/max(h,1)*.55)
        d.line([(x,y+i),(x+w,y+i)],fill=(r,g,b))
    d.ellipse([x+w-52,y+10,x+w-18,y+44],fill=(250,220,150))
    for i in range(7):
        bx=x+6+i*(w//7); bh=rnd.randint(h//4,h//2)
        d.rectangle([bx,y+h-bh,bx+w//9,y+h],fill=(18,24,34))
        for wy in range(y+h-bh+6,y+h-6,10): d.rectangle([bx+4,wy,bx+9,wy+4],fill=(250,214,120))
    cx,cy=x+w//2,y+h//2
    if kind in("fire","blast","missile","war"):
        for a in range(0,360,30):
            d.line([(cx,cy),(cx+int(34*math.cos(math.radians(a))),cy+int(24*math.sin(math.radians(a))))],fill=(255,190,70),width=4)
        d.ellipse([cx-16,cy-14,cx+16,cy+14],fill=(255,120,40))
    elif kind=="vote":
        d.rectangle([cx-42,cy-8,cx+42,cy+34],fill=(245,240,225)); d.rectangle([cx-30,cy-16,cx+30,cy-8],fill=(40,40,40))
        for dx in(-24,0,24): d.ellipse([cx+dx-9,cy-42,cx+dx+9,cy-24],fill=acc,outline=(255,255,255),width=2)
    elif kind in("jet","tanker","sea"):
        d.polygon([(cx-52,cy+12),(cx+8,cy-18),(cx+54,cy+8),(cx+10,cy+4)],fill=(235,240,245))
        for i in range(4): d.arc([x+8+i*38,y+h-24,x+48+i*38,y+h-2],0,180,fill=(180,225,240),width=3)
    elif kind=="coin":
        d.ellipse([cx-34,cy-34,cx+34,cy+34],fill=(245,190,60),outline=(255,240,180),width=4)
        d.text((cx-11,cy-20),"B",font=F(SER,34),fill=(120,75,10))
        d.line([(cx+38,cy-30),(cx+58,cy+22)],fill=RED,width=5); d.polygon([(cx+58,cy+30),(cx+46,cy+12),(cx+66,cy+10)],fill=RED)
    elif kind=="mine":
        d.polygon([(x+8,y+h),(cx,y+12),(x+w-8,y+h)],fill=(52,44,40)); d.rectangle([cx-16,cy+8,cx+16,y+h],fill=(10,10,12))
        d.line([(cx-40,y+h),(cx,y+22),(cx+40,y+h)],fill=GOLD,width=3)
    elif kind=="power":
        d.polygon([(cx+8,y+8),(cx-24,cy+8),(cx-2,cy+8),(cx-14,y+h-8),(cx+28,cy-4),(cx+4,cy-4)],fill=(255,220,80))
    elif kind=="court":
        for dx in(-44,-22,0,22,44): d.rectangle([cx+dx-6,cy-24,cx+dx+6,cy+30],fill=(240,235,220))
        d.polygon([(cx-58,cy-24),(cx,cy-46),(cx+58,cy-24)],fill=(240,235,220))
    else:
        d.ellipse([cx-30,cy-30,cx+30,cy+30],outline=(255,255,255),width=4)
        d.line([(cx-30,cy),(cx+30,cy)],fill=(255,255,255),width=2); d.ellipse([cx-12,cy-30,cx+12,cy+30],outline=(255,255,255),width=2)
    d.rectangle([x,y,x+w-1,y+h-1],outline=(20,20,20),width=1)
# left rail
d.rectangle([0,0,204,W],fill=TEAL); d.rectangle([204,0,208,W],fill=GOLD)
text(16,18,"THE SATURDAY",F(COND,19),CREAM); text(16,44,"LEDGER",F(SER,36),CREAM)
d.line([(16,94),(188,94)],fill=GOLD,width=3)
text(16,104,"Saturday",F(SER,26),GOLD); text(16,138,"5 December",F(SER,24),CREAM); text(16,170,"2026",F(SER,42),CREAM)
text(16,224,"31 STORIES",F(BOLD,16),(255,255,255)); text(16,246,"13 PICTURED SCENES",F(BOLD,11),GOLD)
text(16,272,"ONE DAY · WORLDWIDE",F(BOLD,9),(190,215,220))
kpis=[("1.15M","Gambia voters"),("123","drones over Ukraine"),("25","cruise missiles"),("4","killed Kyiv / Kaniv"),("26","dead Fujian tunnel"),("5 + ~30","Reko Diq dead/hostages"),("1961","last US military execution")]
y=306
for v,lab in kpis:
    d.line([(16,y),(188,y)],fill=(70,110,118),width=1); text(16,y+5,v,F(SER,25),GOLD); text(16,y+34,lab,F(SAN,10),(225,235,235),172,12,2); y+=58
d.rounded_rectangle([12,724,192,812],8,fill=(250,240,205))
text(20,732,"DATE CHECK",F(BOLD,13),RED); text(20,752,"Bolton, US jobs and Tunisia were 4 Dec finals — left out of today's leads.",F(SAN,11),INK,164,14,4)
text(16,830,"STATUS PILLS",F(BOLD,11),GOLD)
text(16,850,"CONFIRMED = established",F(SAN,10),(225,235,235)); text(16,866,"REPORTED = wire reports",F(SAN,10),(225,235,235)); text(16,882,"CLAIM = disputed",F(SAN,10),(225,235,235))
text(16,916,"Numbers on scenes match map pins 1-13.",F(SAN,10),(190,215,220),172,14)
text(16,972,"Sources: wire + aggregator consensus, 5 Dec 2026.",F(SAN,9),(160,190,195),172,12)
# ticker
d.rectangle([208,0,W,32],fill=RED); text(218,8,"KYIV BARRAGE  •  GAMBIA VOTES  •  HORMUZ CLAIM  •  BITCOIN BELOW $50K  •  REKO DIQ HOSTAGES",F(BOLD,12),(255,255,255))
heroes=[
(1,"EUROPE · WAR","Russian barrage hits Kyiv and Kaniv","123 drones and 25 cruise missiles overnight; 4 killed. Kaniv dam hit is a CLAIM.","WHY: Ukraine's grid and cities face another all-day emergency.","war","CONFIRMED"),
(2,"AFRICA · ELECTION","Gambia votes as Barrow seeks third term","1.15M voters, 7 candidates, marble ballots in a close national test.","WHY: term limits and living costs dominate the choice.","vote","CONFIRMED"),
(3,"AMERICAS · JUSTICE","Fort Hood firing squad set for 1pm CST","Hasan, who killed 13 in 2009, faces first US military execution since 1961.","WHY: scheduled today — not yet carried out at press time.","court","CONFIRMED")]
x=212
for n,kick,head,deck,why,kind,st in heroes:
    d.rectangle([x,40,x+264,318],fill=CREAM,outline=(190,175,145))
    scene(x+6,46,252,112,kind,n); d.ellipse([x+10,50,x+40,80],fill=RED); text(x+19 if n<10 else x+15,56,str(n),F(BOLD,15),(255,255,255))
    text(x+8,164,kick,F(BOLD,9),RED); pill(x+196,162,st,(30,120,70) if st=="CONFIRMED" else (180,120,20))
    yy=text(x+8,182,head,F(SER,19),INK,248,22,3); yy=text(x+8,yy+2,deck,F(SAN,11),INK,248,14,3); text(x+8,286,why,F(BOLD,9),(70,70,70),248,11,3)
    x+=272
cards=[
(4,"MIDDLE EAST · CONFLICT","Missile downed over Riyadh, 3rd night","Houthi attack intercepted again.","missile","REPORTED"),
(5,"MIDDLE EAST · CONFLICT","Farasan pier hit, limited damage","Strike reported on Saudi coast.","sea","REPORTED"),
(6,"MIDDLE EAST · CLAIM","US F-16 down near Hormuz","Pilot ejected, rescued by drone boat; cause disputed.","jet","CLAIM"),
(7,"ASIA · DISASTER","Fujian tunnel truck fire kills 26","Blaze in highway tunnel, China.","fire","CONFIRMED"),
(8,"ASIA · CONFLICT","Reko Diq mine attack: 5 killed","~24-30 hostages incl. foreigners; 950+ secured.","mine","REPORTED"),
(9,"GLOBAL · MARKETS","Bitcoin below $50k","~$41-45k intraday on quantum/AI encryption fears.","coin","REPORTED"),
(10,"EUROPE · ENERGY","Ukraine all-day power cuts","Grid strikes force nationwide limits.","power","CONFIRMED"),
(11,"MIDDLE EAST · DIPLOMACY","Doha Forum opens","Iran/US stalemate; Araghchi attends.","globe","REPORTED"),
(12,"MIDDLE EAST · SHIPPING","Tankers hit off Fujairah","Fire reported near Hormuz route.","tanker","REPORTED"),
(13,"EUROPE · BLAST","Sarov explosion kills 5","Radiation reported normal.","blast","REPORTED")]
for i,(n,kick,head,deck,kind,st) in enumerate(cards):
    cx=212+(i%5)*163; cy=326+(i//5)*164
    d.rectangle([cx,cy,cx+156,cy+156],fill=(255,252,244),outline=(190,175,145))
    scene(cx+5,cy+5,146,50,kind,n); d.ellipse([cx+8,cy+8,cx+30,cy+30],fill=TEAL); text(cx+14 if n<10 else cx+11,cy+12,str(n),F(BOLD,11),(255,255,255))
    text(cx+7,cy+59,kick,F(BOLD,7),RED,142,9,1)
    yy=text(cx+7,cy+70,head,F(BOLD,12),INK,142,14,3); text(cx+7,yy+1,deck,F(SAN,9),MUT,142,11,3)
    pill(cx+7,cy+138,st,(30,120,70) if st=="CONFIRMED" else (190,60,40) if st=="CLAIM" else (180,120,20))
# map
mx,my,mw,mh=212,654,398,362
d.rectangle([mx,my,mx+mw,my+mh],fill=(16,42,66),outline=GOLD,width=2)
text(mx+12,my+8,"WORLD MAP — PINS MATCH SCENES 1-13",F(BOLD,12),CREAM)
# rough continents as polygons in map coords
land=(92,150,110)
polys=[[(18,58),(62,38),(108,44),(118,70),(96,86),(104,104),(78,112),(66,96),(44,104),(30,84)],[(66,118),(92,112),(104,138),(88,196),(70,232),(56,178),(50,140)],[(150,52),(196,40),(214,62),(198,84),(172,78),(158,96),(140,76)],[(146,104),(196,96),(222,124),(208,190),(182,224),(158,176),(140,138)],[(214,58),(292,38),(352,54),(366,92),(330,112),(300,96),(282,126),(258,104),(232,116),(218,88)],[(300,150),(344,142),(362,172),(330,196),(302,178)]]
for p in polys: d.polygon([(mx+a,my+30+b) for a,b in p],fill=land,outline=(150,200,160))
pins={1:(206,70),2:(146,132),3:(70,92),4:(238,104),5:(228,122),6:(262,108),7:(326,104),8:(282,112),9:(96,70),10:(212,82),11:(244,116),12:(270,118),13:(252,58)}
for n,(px,py) in pins.items():
    d.ellipse([mx+px-9,my+30+py-9,mx+px+9,my+30+py+9],fill=RED,outline=(255,255,255),width=1)
    text(mx+px-(3 if n<10 else 6),my+30+py-6,str(n),F(BOLD,9),(255,255,255))
text(mx+12,my+mh-28,"1 Kyiv  2 Gambia  3 Fort Hood  4-6 Gulf  7 Fujian  8 Reko Diq  13 Sarov",F(SAN,9),(200,225,235))
# also
ax,ay=618,654; d.rectangle([ax,ay,ax+402,ay+362],fill=(38,34,48),outline=GOLD,width=2)
text(ax+12,ay+8,"ALSO TODAY — 14 TO 31",F(BOLD,14),GOLD); text(ax+300,ay+10,"REPORTED",F(BOLD,9),(200,200,210))
also=["Russia summons UK/French envoys over 'fake' transcript","Lula warns Mercosur partners on separate trade deals","Papua unrest death toll reaches 62 in Indonesia","Conservatives win Spain election, ending Sanchez era","Seoul court cuts Yoon sentence to 23 years","India central bank raises rates by 50 basis points","Christine Lagarde chosen to lead World Economic Forum","TSMC adds $100 billion to Arizona buildout","Gaia unveils 2-billion-star map of our galaxy","China's Tianwen-2 collects first asteroid samples","Hadjar takes maiden F1 pole in Abu Dhabi","Chelsea beat Liverpool 3-0 at Stamford Bridge","Sydney Sixers win third WBBL title","Hezbollah's Qassem launches protest campaign","China-linked hackers Artex claim; China denies","Waltz named White House press secretary","Estonia closes border as Russia expands bases","Floods hit Gaza tent camps; meningitis cases rise"]
yy=ay+34
for i,t in enumerate(also):
    n=14+i; d.ellipse([ax+10,yy,ax+30,yy+15],fill=GOLD); text(ax+13,yy+2,str(n),F(BOLD,8),INK)
    text(ax+36,yy+1,t,F(SAN,11),(245,242,235),356,13,1); yy+=17
text(ax+12,yy+4,"Every number above is a separate 5 Dec story.",F(BOLD,9),GOLD)
img.save("entry.png",optimize=True)
print("saved entry.png 1024x1024")
