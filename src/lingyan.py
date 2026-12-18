"""卷首 · 灵岩山麓、过街石拱和江南田畴。World X increases towards the right margin."""
from watercity import *
from ground import banks

# Profiles of the broken ridge, with a saddle for the mountain monastery.
_RIDGE = (
    (1683,-32,28,32,23), (1699,-42,35,38,43), (1716,-50,31,32,36),
    (1703,-19,21,29,27), (1733,-21,29,30,24), (1750,-47,42,38,35),
    (1764,-24,37,35,22), (1784,-33,24,31,13), (1712,-9,19,23,15),
    (1833,-53,31,24,28), (1830,-35,26,24,19), (1854,-29,31,23,13),
    (1861,-55,21,20,16), (1884,-60,33,19,5),
    (1690,63,28,19,9), (1712,58,23,18,11), (1730,59,23,19,6)
)

def _fall(v):
    t=max(0.,min(1.,v))
    return t*t*(3-2*t)

def _peak(x,z):
    # Warp spurs sideways so they turn over like the overlapping rock folds in the scroll.
    u=x+.106*z+1.51*sin(z*.147+x*.076)+1.44*sin(x*.184-z*.067)
    v=z+1.86*cos(x*.143)+.88*cos(z*.25+x*.16)
    a,b=0.,0.
    for cx,cz,rx,rz,scale in _RIDGE:
        if abs(u-cx)>rx or abs(v-cz)>rz:continue
        d=((u-cx)/rx)**2+((v-cz)/rz)**2
        if d>=1: continue
        h=scale*(1-d**.712)**1.65
        if h>a:b,a=a,h
        elif h>b:b=h
    if a:
        r=1+.063*cos(u*.584+v*.225)+.043*sin(v*.814+u*.176)+.022*cos(1.437*u+.885*v)
        a=(a+b*.095)*r
    if z<25:
        ledge=_fall((17-abs(x-1722))/6)*_fall((13-abs(z+7))/7)
        a=a*(1-ledge)+12.34*ledge
        a*=min(_fall((banks(x)[0]-z-6)/9),_fall((z+77)/10))
    else:a*=min(_fall((x-1671)/8),_fall((z-banks(x)[1]-4)/6),_fall((77-z)/5))
    return a-.19

def _mountains(g):
    # Full overlap at the buried perimeter avoids a ridge seam at water level.
    xs=range(1645,1919);zs=range(-77,78)
    field={(x,z):_peak(x,z) for x in xs for z in zs}
    def at(x,z):return field.get((x,z),-.19)
    def ground(x,z):
        a,b=math.floor(x),math.floor(z);u,v=x-a,z-b
        if u>=v:
            h=at(a,b)*(1-u)+at(a+1,b)*(u-v)+at(a+1,b+1)*v
        else:
            h=at(a,b)*(1-v)+at(a,b+1)*(v-u)+at(a+1,b+1)*u
        return max(0.,h)
    for x in xs:
        for z in zs:
            h=at(x,z);b=at(x+1,z);c=at(x+1,z+1);d=at(x,z+1)
            if max(h,b,c,d)<=0:continue
            steep=abs(b-h)+abs(d-h)
            fleck=sin(x*.75+z*.234+sin(z*.33))+sin(z*.67-x*.25)
            if steep>1.42+fleck*.26:
                tone=0xb6a68b if fleck>-.8 else 0x8a8373
            elif h>23: tone=0x9e9a68
            elif h>8: tone=0x84905e
            else: tone=0x747e54
            q((x,h,z),(x+1,b,z),(x+1,c,z+1),(x,d,z+1),
              tint(tone,g.uniform(.957,1.047)+.035*fleck))
    # A sparse grove of windswept, broad flat pines on the shoulders.
    trees=[]
    for j in range(1400):
        x=g.uniform(1658,1893);z=g.uniform(-72,70);y=ground(x,z)
        if y<.55 or y>32 or abs(x-1722)<13 and -17<z<15: continue
        if abs(ground(x-.7,z+.5)-y)>1.17: continue
        if any((x-u)**2+(z-v)**2 < 14 for u,v in trees): continue
        if g.random()<.42:
            _pine(g,x,y,z,g.uniform(.42,1.09),False)
            trees.append((x,z))
        else:
            bulb(x,y-.13,z,g.uniform(.5,2),g.uniform(.74,1.49),
                 g.choice([0x7c8868,0x6a7454,0x545f4b,0x657453]),6,4)
        if len(trees)==142: break
    return ground

def _pine(g,x,y,z,s,hero=True):
    trunk=0x4a3b33
    col=g.choice((0x334e42,0x365243,0x435842,0x455d50,0x536145,0x425342))
    az=g.random()*2*pi
    def p(u,h,v):
        return (x+s*(u+.85*cos(az)*sin(h*.7)),y+s*h,z+s*(v+.65*sin(az)*sin(.68*h)))
    for i in range(3):
        beam(p(0,-.58 if not i else 2*i,0),p(0,2*i+2,0),
             s*(.31-i*.08),trunk,s*(.23-i*.08),5)
    for j in range(8 if hero else 5):
        a=az+j*2.41
        h=3+j*(.41 if hero else .73)
        r=g.uniform(1.8,3.)*(6.97-h)/4.2
        u=cos(a)*r;v=sin(a)*r
        end=p(u,h+.63,v)
        if hero:
            beam(p(0,h-.27,0),p(u*.71,h-.03,v*.71),.146*s,trunk,.093*s)
            beam(p(u*.71,h-.03,v*.71),end,.093*s,trunk,.057*s)
        else:beam(p(0,h-.27,0),end,.137*s,trunk,.073*s)
        bulb(*end,s*g.uniform(1.02,1.61),s*g.uniform(.45,.92),tint(col,g.uniform(.82,1.12)),6,4,.81)
        if hero:
            bulb(*p(u+.58,h+.94,v-.24),s*.84,s*.47,tint(col,1.19),5,4,.79)

def _moon_bridge():
    # A single high, nearly circular opening and alternating voussoirs.
    x=1606.;a,b=banks(x);m=.5*(a+b)
    space(x,m,pi/2)
    radius=7.27;span=14.7
    def line(s):return 7.38*(1-abs(s/span)**1.57)
    def arc(u,dr=0):
        return (cos(u)*(radius+dr),-1.61+(7.43+dr)*sin(u))
    for i in range(32):
        a0=pi*i/32;a1=a0+pi/32
        u,v=arc(a0);x1,y1=arc(a1)
        q((u,v,-2.21),(x1,y1,-2.21),(x1,y1,2.21),(u,v,2.21),0x887968)
        for sign in (-1,1):
            for dr,c in ((.61,0xb3a383),(.89,0xd0bfa4)):
                t=(2.24-dr*.023)*sign
                U,V=arc(a0,dr);X,Y=arc(a1,dr)
                q((u,v,t),(x1,y1,t),(X,Y,t),(U,V,t),tint(c,.94+.092*(i%3==1)))
            t=2.21*sign
            q((u,v,t),(x1,y1,t),(x1,line(x1),t),(u,line(u),t),0xa99b83)
    n=64
    for j in range(n):
        u=(2*j/n-1)*span;v=u+2*span/n
        h,k=line(u),line(v)
        if max(abs(u),abs(v))>radius:
            l,r=(max(radius,u),v) if u>0 else (u,min(-radius,v))
            for t in (-2.21,2.21):
                q((l,-1.63,t),(r,-1.63,t),(r,line(r),t),(l,line(l),t),0xae9d86)
        q((u,h,-2.215),(u,h,2.215),(v,k,2.215),(v,k,-2.215),0xc9bc9e)
        for t in (-2.11,2.11):
            if j%4==0:
                box(u,h,t,.224,1.11,.244,0xb8af9c)
                bulb(u,h+1.12,t,.187,.175,0xd7ccb1,6)
            if j%4==0:
                r=u+4*2*span/n;rh=line(r)
                for dy in (.2,.88):
                    beam((u,h+dy,t),(r,rh+dy,t),.117,0xcabda8)
        if j%4==2:person(u,h+.034,(-1)**(j//4)*.91,un(.79,.99))
    for t in (-2.11,2.11):
        box(span,0,t,.226,1.11,.244,0xb8af9c)
        bulb(span,1.12,t,.187,.175,0xd7ccb1,6)
    space()

def _shrine(ground):
    red=0x923e29; b=12.55
    # Granite platform with a two-roofed temple front, lanterns and painted screen.
    box(1722,11.77,-7,21.2,.78,11.67,0x9b927f)
    box(1722,b,-9,13.9,4.18,4.25,0xd6b878)
    for i in range(-3,4):
        x=1722+2.07*i
        box(x,b+.29,-6.81,1.84,3.28,.19,0x482e24)
        for j in range(-2,3):
            box(x+j*.332,b+.81,-6.68,.059,2.58,.07,red)
        for j in range(4):box(x,b+1.23+.691*j,-6.68,1.84,.054,.074,0xb86838)
    for i in range(-3,4):
        x=1722+i*2.48
        for z in (-4.13,-11.08):
            box(x,b,z,.65,.28,.65,0xa09881)
            beam((x,b+.21,z),(x,b+4.16,z),.256,red,.234,8)
            box(x,b+3.53,z,1.18,.29,.49,0x564032)
            box(x,b+3.73,z,.69,.31,1.25,0x476456)
        if i%2:
            beam((x,b+3.83,-3.61),(x,b+2.47,-3.61),.041,wood)
            bulb(x,b+2.89,-3.61,.33,.51,0xcb3921,8)
    box(1722,b+3.87,-4.13,15.74,.426,.56,red)
    box(1722,b+3.02,-3.68,2.94,.87,.19,0x39382f)
    for i in (-1,0,1):
        box(1722+i*.78,b+3.18,-3.56,.36,.52,.054,0xdeaf51)
    roof(1722,b+4.25,-7.51,18.03,10.31,1.71,True)
    box(1722,b+5.23,-7.51,13.3,1.89,5.92,red)
    box(1722,b+6.43,-4.46,13.5,.42,.31,0x48524a)
    roof(1722,b+7.12,-7.51,15.38,7.68,2.15,True)
    for sign in (-1,1):
        x=1722+sign*8.67
        for j in range(4):
            box(x,b,-3.1-2.6*j,.21,1,.21,0xbdb599)
        beam((x,b+.77,-3.1),(x,b+.77,-10.9),.1,0xc3b994)
    for i in [-3,-2,0,4]:person(1722+i,b,-2.72,.97,0x9d6746)
    # Stair sections sample the actual folded ground. Two landings link hill and river.
    z0=-1.17;z1=banks(1722)[0]-.55
    steps=62
    profile=[]
    for j in range(steps+1):
        u=j/steps;z=z0+u*(z1-z0);x=1722+1.4*sin(u*5.3)**2
        h=max(ground(x+s,z+t) for s in (-1.55,0,1.55) for t in (0,-.21,.21))
        profile.append((x,max(h+.06,b*(1-u)**1.6),z))
    for j in range(steps-1,-1,-1):
        x,h,z=profile[j];profile[j]=(x,max(h,profile[j+1][1]-.04),z)
    for j in range(1,steps+1):
        x,h,z=profile[j];profile[j]=(x,max(h,profile[j-1][1]-.36),z)
    for j,(x,h,z) in enumerate(profile):
        box(x,-.04,z,3.22,h+.04,.495,tint(0xbcae8f,1-.05*(j%2)))
        if j%5==0:
            for s in (-1,1):
                box(x+s*1.5,h,z,.17,1.02,.17,0xa89e84)
                if j:
                    X,H,Z=profile[j-5]
                    beam((X+s*1.5,H+.85,Z),(x+s*1.5,h+.85,z),.093,0x938872)
        if j%9==6:person(x+.77*(-1)**j,h,z,.88)

def _hamlet(g,ground):
    # Compound walls are broken at the door. Curled gable parapets step above the tiles.
    def cottage(x,z,w,d,k=1):
        house(x,z,w,d,k,False)
        for sign in (-1,1):
            u=x+sign*(w*.5+.026)
            box(u,.1,z,.124,.42,d,0x756d62)
            for j in range(-2,3):
                h=k*2.85+(1.82-.56*abs(j))
                box(u,k*2.85-.09,z+j*d*.201,.19,h-k*2.85+.07,d*.204,0xe1d9c1)
                box(u,h-.05,z+j*d*.201,.311,.14,d*.234,tile)
            for j in (-1,1):
                box(u+sign*.076,1.53,z+j*d*.17,.131,.66,.55,0x594732)
    def compound(x,z,a):
        space(x,z,a)
        cottage(0,-4.5,9.78,5.42,g.choice((1,1,2)))
        cottage(-4.8,2,4.31,5.64)
        for u in (-1,1):
            box(u*7.48,0,0,.27,1.85,15.6,ivory)
            box(u*7.48,1.85,0,.47,.16,15.8,tile)
            box(u*4.32,0,7.7,6.46,1.85,.28,ivory)
            box(u*4.32,1.85,7.7,6.55,.16,.48,tile)
            box(u*1.18,0,7.72,.345,2.54,.51,wood)
            box(u*.85,.14,7.86,.34,2.07,.29,0x985236)
        box(0,0,-7.7,15.21,1.85,.28,ivory)
        box(0,1.85,-7.7,15.34,.16,.47,tile)
        box(0,2.36,7.76,2.75,.25,.58,wood)
        roof(0,2.61,7.76,3.33,1.73,.54,False)
        for j in range(7):
            box(.14,.015,6.8-1.25*j,1.48,.083,1.19,0xb9af99)
        tree(4.01,2.57,g.uniform(.72,1.28))
        person(-.46,.095,4.51,.91)
        person(1.21,0,.37,g.uniform(.83,.97))
        space()
    for p in [
      (1612,-29,-.12),(1634,-34,-.26),(1646,-13,.35),
      (1618,52,.09),(1642,48,-.16),(1661,57,.277),
      (1770,57,.16),(1791,57,-.28),(1813,51,-.218),(1836,49,.17),
      (1856,58,-.12),(1862,33,-.195),(1888,46,.11)]:
        compound(*p)
    # The two shell-white walls on the approach frame the village roofscape.
    for s,row in ((-1,[1613,1622,1631,1664,1777,1786,1794,1803,1812,1820,1828,1837,1845,1854]),
                  (1,[1615,1624,1633,1642,1651,1769,1778,1787,1796,1805,1814,1823,1832,1841])):
        for j,x in enumerate(row):
            u,v=banks(x)
            f=lambda x:banks(x)[int(s==1)]
            a=atan2(f(x+2)-f(x-2),4)
            z=f(x)+s*(8.9+g.uniform(-.67,.67))
            space(x,z,a)
            if j in (0,1,3,7,9):
                house(0,0,g.uniform(6.4,7.61),5.25,g.choice((1,2)),True)
            else:cottage(0,0,g.uniform(6.16,7.02),g.uniform(4.87,5.64),g.choice((1,1,2)))
            for i in range(g.randint(2,4)):
                person(-2.6+i*1.45,0,-s*g.uniform(3.77,5.33),g.uniform(.72,1.015))
            space()
    # Produce stands against the stone quay.
    for i,x in enumerate((1616,1624,1637,1669,1783,1796,1804,1810,1821,1836,1849)):
        z=banks(x)[0]-1.6
        kiosk(x,z,g.choice([0x866952,0xae8455,0x9c4933,0x526769,0x93886c]))
    return

def _crops(g):
    # Rice beds, a low bund and a repeating glint of irrigation water.
    def bed(x,z,w,d,a,green=True):
        space(x,z,a)
        c=g.choice((0x96a563,0x8b9856,0x9caa67,0xa0a764)) if green else g.choice((0xb6a35e,0xb7ad78,0xc3aa6c))
        box(0,.012,0,w,.063,d,c)
        for sign in (-1,1):
            box(w*.5*sign,.038,0,.27,.14,d,0x93834c)
            box(0,.038,d*.5*sign,w,.17,.235,0xa19463)
        rows=max(4,int(d/.83))
        for j in range(rows):
            v=((j+.5)/rows-.5)*d
            h=g.uniform(.177,.29)
            for sign in (-1,1):
                q((-w*.5,.084,v+.305*sign),(w*.5,.084,v+.305*sign),
                  (w*.5,h,v),(-w*.5,h,v),tint(c,g.uniform(1.02,1.22)))
            if j%4==0:
                q((-w*.47,.103,v+.357),(-w*.47,.103,v+.45),
                  (w*.47,.103,v+.45),(w*.47,.103,v+.357),0x929d87)
        if g.random()<.44:
            person(w*.474,.071,d*.17,.86)
            beam((w*.474,1.26,d*.17),(w*.474+.66,.04,d*.17+.43),.049,wood)
        space()
    for p in [
        (1617,-62,29,17,.06),(1643,-63,18,16,.06),(1649,-43,11,12,.16),
        (1610,-47,14,8,.14),(1629,-48,21,6,.035),
        (1610,70,18,11,-.13),(1633,68,23,13,-.03),
        (1651,69,11,9,.04),(1661,38,11,7,.28),
        (1781,72,32,7,.0),(1810,68,21,11,-.055),(1836,67,24,9,.12),
        (1878,66,17,15,-.15),(1907,63,17,17,.075),
        (1907,39,16,18,.05),(1891,29,14,11,-.04),
        (1880,-7,22,19,.04),(1904,-7,19,19,.025),(1904,-29,22,18,-.08),
        (1854,-10,18,7,-.07),(1809,-51,9,25,.035)
    ]:bed(*p,green=g.random()<.65)
    # Conical straw stacks with tied shoulders.
    for x,z in [(1640,-52),(1652,-23),(1615,60.4),(1849,43),(1880,40),(1900,25),
                (1891,-22),(1824,59),(1878,5),(1883,-23)]:
        for i in range(3):
            u=x+1.25*i;v=z+.66*(i%2)
            beam((u,0,v),(u,1.26,v),.64,0xad7d40,.37,8)
            beam((u,1.26,v),(u,1.76,v),.4,0xc59652,.13,8)
            beam((u,1.16,v),(u,1.26,v),.429,0x775333,.404,8)
            for a in (0,1,2,3,4,5):
                beam((u+.63*cos(a),.08,v+.63*sin(a)),(u+.37*cos(a),1.16,v+.37*sin(a)),.037,0xd4ab6a)

def _waterfront(g):
    def tan(x,side):
        return atan2(banks(x+1)[side]-banks(x-1)[side],2)
    # Edged stones run with the bend of both banks. The open stretches have wild rushes.
    for side in (0,1):
        sign=1-2*side
        for j in range(160):
            x=1600+2*j;u=x+2;z=banks(x)[side];v=banks(u)[side]
            if x<1652 or 1764<=x<=1854 or x>=1918:
                c=g.choice([0x948b75,0xbaa88c,0x9e9b86])
                q((x,-1.5,z+sign*.18),(u,-1.5,v+sign*.18),(u,.094,v+sign*.18),(x,.094,z+sign*.18),c)
                q((x,.094,z+sign*.18),(u,.094,v+sign*.18),(u,.094,v-sign*.37),(x,.094,z-sign*.37),0xc5b99d)
                if j%4==0 and x>1610:
                    beam((x,water,z+sign*.45),(x,.48,z+sign*.45),.155,wood,.147,6)
            elif g.random()<.69:
                # Sloping wild bank with broken blocks and a narrow leaf fringe.
                bulb(x+.77,-.35,z+.23*sign,g.uniform(.64,1.47),.928,
                     g.choice((0x939170,0x888358,0x8f8777)),6,0,.77)
                for i in range(14):
                    t=g.uniform(.15,1.88);f=z+(v-z)*.5*t+sign*g.uniform(.12,.62)
                    h=g.uniform(.33,1.016)
                    tri((x+t,-.76,f),(x+t+.162,-.76,f),
                        (x+t+g.uniform(-.35,.32),h,f+sign*.16),g.choice([0x767941,0x626d47,0x889356]))
    for i,x in enumerate((1619,1633,1654,1686,1723,1749,1776,1790,1805,1828,1859,1881)):
        side=1 if i in (0,3,5,6,9,10) else 0;sign=1-2*side
        space(x,banks(x)[side],tan(x,side))
        for j in range(6):box(0,-.18-j*.227,sign*(.31+j*.41),3.45,.255,.43,0xbdb395)
        for t in (-1,1):beam((t*1.89,water,sign*.46),(t*1.89,.47,sign*.46),.116,wood,.128,5)
        space()
    for i,x in enumerate((1616,1628,1644,1665,1691,1713,1742,1761,1782,1799,1815,1829,1845,1867,1900)):
        a,b=banks(x);l=g.uniform(6.74,9.86)
        boat(x,(a+b)*.5+g.uniform(-1.07,1.07),.5*(tan(x,0)+tan(x,1))+(pi if i%4==3 else 0),
             l,i in (1,9),g.choice([0,0,1,2,3]))

def _thicket(g,ground):
    # Trees in the distance are packed into short, asymmetric groves.
    for x,z,w,d,n in [
       (1607,-16,1,3,5),(1628,-20,5,2,5),(1648,-29,4,4,4),(1661,-37,3,28,12),
       (1672,-12,4,6,9),(1668,17,6,4,4),(1661,72,4,3,5),(1630,43,1,9,5),
       (1687,6,11,5,9),(1702,14,7,4,6),(1714,6,4,9,5),(1733,5,4,9,5),
       (1749,12,10,3,7),(1761,2,7,6,6),(1776,-7,7,6,5),(1790,-6,7,6,5),
       (1803,-24,4,12,7),(1818,-9,8,8,5),(1836,-7,5,4,4),
       (1842,-10,2,4,3),(1846.8,48,.52,3,4),(1878,30,4,5,4),(1876,49,2,5,6),
       (1887,-34,4,6,7),(1907,-52,7,6,8),(1906,-68,8,5,6),(1899,20,10,1,4),
       (1681,55,10,13,9),(1703,55,12,8,8),(1727,53,11,8,7),(1745,59,7,11,7),
       (1756,55,3,14,6),(1825,55,1,2,4)]:
        for j in range(n):
            u=x+g.uniform(-w,w);v=z+g.uniform(-d,d)
            a,b=banks(u)
            if a-1.4<v<b+1.4:continue
            y=ground(u,v)
            if y==0 and j%3==0:
                tree(u,v,g.uniform(.84,1.57),False)
            else:_pine(g,u,y,v,g.uniform(.82,1.59),j%3==1)
    for x,side in [(1611,1),(1621,0),(1638,1),(1657,0),(1674,1),(1680,0),(1697,0),
                   (1710,1),(1733,0),(1759,0),(1773,1),(1789,0),(1811,1),(1830,0),(1852,1),(1891,0)]:
        tree(x,banks(x)[side]+(2*side-1)*1.57,g.uniform(.82,1.34),True)

def build():
    state=R.getstate()
    R.seed(1824)
    g=random.Random(621)
    space()
    ground=_mountains(g)
    _shrine(ground)
    _moon_bridge()
    _hamlet(g,ground)
    _waterfront(g)
    _crops(g)
    _thicket(g,ground)
    space()
    R.setstate(state)
