"""Changmen, the barbican, the markets along the moat and the city behind them."""
from watercity import *
from ground import banks
from math import hypot
ash = 0x948e80
shell = 0xd7c8ae
lead = 0x414b55
cinnabar = 0x933c2d
umber = 0x48342d
wheat = 0xd3a864

def panel(x,y,z,width,h,c):
    q((x-width/2,y,z),(x+width/2,y,z),(x+width/2,y+h,z),(x-width/2,y+h,z),c)

def slab(x,z,w,d,c,h=.019):
    q((x-w/2,h,z-d/2),(x-w/2,h,z+d/2),(x+w/2,h,z+d/2),(x+w/2,h,z-d/2),c)

def parapet(l,h):
    parts=max(1,round(l/1.82))
    for z in (1.806,-1.806):
        box(0,h,z,l,.53,.39,0xb2a995)
        for i in range(parts):
            x=l*((i+.5)/parts-.5)
            box(x,h+.53,z,l*.614/parts,.578,.401,0xbab09a)
            box(x,h+1.106,z,l*.666/parts,.09,.47,0x8a806c)

def rampart(x,z,u,v):
    l=hypot(x-u,z-v)
    space((x+u)/2,(z+v)/2,atan2(v-z,u-x))
    box(0,0,0,l,6.04,4,ash)
    box(0,0,0,l,.77,4.32,0x817b70)
    box(0,5.75,0,l,.23,4.16,0x7b7568)
    box(0,5.98,0,l,.22,4.27,0xb4a990)
    for side in (-1,1):
        for j in range(8):
            panel(0,.76+j*.612,side*2.006,l,.059,0x7e7b70)
        for j in range(round(l*1.4)):
            panel(un(-l*.34,l*.34),.858+R.randrange(8)*.612,side*2.01,1.08,.45,pick([0x9c9588,0x8e897a]))
    parapet(l,6.2)
    space()

def vault(x,z):
    """Actual arched through passage beneath the tower."""
    space(x,z)
    r=2.915
    for k in (-1,1):
        p=k*(8+r)*.5
        box(p,0,0,8-r,6.2,4,ash)
        box(p,.02,0,8-r,.83,4.17,0x7f786c)
        for a in (-1,1):
            panel(k*(r+.245),0,a*2.104,.49,2.16,0x7f796e)
            for t in range(7):
                panel(p,.96+t*.663,a*2.01,8-r,.063,0x7c776d)
        box(k*2.91,0,0,.1,2.16,4.08,0x61483b)
    def arc(i,b,depth):
        a=i*pi/19
        return ((r+b)*cos(a),2.16+(r+b)*sin(a),depth)
    for i in range(16):
        q(arc(i,0,-2),arc(i,0,2),arc(i+1,0,2),arc(i+1,0,-2),0x645e55)
        for s in (-1,1):
            a,b=arc(i,0,2*s),arc(i+1,0,2*s)
            q(a,b,(b[0],6.2,s*2),(a[0],6.2,s*2),ash)
            q(arc(i,0,2.04*s),arc(i,.48,2.04*s),arc(i+1,.48,2.04*s),arc(i+1,0,2.04*s),pick([0x87796b,0xa0967b,0x8d8074]))
    box(0,5.98,0,16,.22,4.27,0xb4a990)
    parapet(16,6.2)
    space()

def hip(y,L,B,h,detail=False):
    """Curved hip roof with a short raised spine, sweeping corners and raking ridges."""
    a=max(.02,L-B*.924)
    def point(x,z,t):
        return ((a+(L-a)*t)*x,y+h*(1-t)**1.64+abs(x*z)**3*t**5*h*.32,z*t*B)
    for k in (-1,1):
        for f in (0,1):
            def p(t,u): return point(t,k,u) if not f else point(k,t,u)
            steps=14 if detail else 8
            for j in range(steps):
                t=j*2/steps-1
                e=(j+1)*2/steps-1
                for i in range(4):
                    u=i/4;v=(i+1)/4
                    col=tint(lead,1.135-.046*i+.044*(j%2))
                    if f and i==0:tri(p(t,u),p(e,v),p(t,v),col)
                    else:q(p(t,u),p(e,u),p(e,v),p(t,v),col)
                    if detail:beam(p(t,u),p(t,v),.041,0x667079)
                beam(p(e,1),p(t,1),.104,0x322d2a)
                beam(p(e,.951),p(t,.951),.095,0xc69b54)
        for m in (-1,1):
            for j in range(6):beam(point(m,k,j/6),point(m,k,(j+1)/6),.14,0x7d786c)
            x,b,z=point(m,k,1)
            beam((x,b,z),(x+.27*m,b+.57,z+.235*k),.18,0x616166,.079)
            bulb(x,b-.36,z,.114,.176,wheat,5)
    beam((-a,y+h,0),(a,y+h,0),.19,0x7d7869)
    for i in (-1,1):
        beam((i*a,y+h,0),(i*(a+.22),y+h+.54,0),.199,lead,.086,6)
        bulb((a+.22)*i,y+h+.58,0,.13,.12,wheat)

def watch(x,z,h,L=6.4):
    space(x,z)
    box(0,h,0,L*2+.3,.38,7.26,shell)
    box(0,h+.38,0,L*2,.22,7.2,umber)
    for k in [1,-1]:
        for p in range(13):
            a=(p/6-1)*L
            box(a,h+.57,k*3.48,.12,.81,.13,cinnabar)
            if p%2==0:bulb(a,h+1.42,k*3.48,.1,.093,wheat,4)
        for a in [.72,1.247]:box(0,h+a,k*3.48,L*2,.111,.12,0xad573e)
    for n in range(2):
        b=h+.6+3.36*n
        a=L-1-.79*n
        d=2.43-.39*n
        box(0,b,0,a*2,3.36,d*2,0x983e2f)
        for side in [1,-1]:
            for i in range(6):
                v=a*(i/2.5-1)
                beam((v,b,side*d),(v,b+3.36,side*d),.174,0xaf452b,n=6)
                box(v,b+2.61,side*d,.64,.193,1.08,0x325456)
                box(v,b+2.8,side*d,.98,.191,1.38,0x883324)
                if i<5:
                    u=v+a*.2
                    panel(u,b+.49,side*(d+.024),a*.34,1.93,0x442f28)
                    for j in [-2,-1,0,1,2]:panel(u+j*a*.053,b+.49,side*(d+.046),.067,1.93,0xc18453)
                    panel(u,b+2,side*(d+.053),a*.34,.083,wheat)
                if not n and i in (0,2,3,5):
                    beam((v,b+2.84,side*(d+.58)),(v,b+2.39,side*(d+.58)),.036,wood)
                    bulb(v,b+2.12,side*(d+.58),.269,.412,0xcb3921,8)
            box(0,b+2.97,side*d,2*a+.85,.13,.58,0xcd9153)
        hip(b+3.12,a+1.68,d+1.67,2.16 if n else 1.25,True)
    space()

def crossing(x0,z0,x1,z1,span,height,width,crowd):
    """Cut stone, wedge-shaped voussoirs, stepped approaches and stone rails."""
    L=hypot(x1-x0,z1-z0)*.5
    space((x0+x1)*.5,(z0+z1)*.5,atan2(z1-z0,x1-x0))
    def line(t):return height*(1-(t/L)**2)
    r=span/2
    def arc(i,b=0):
        a=i*pi/36
        return (cos(a)*(r+b),-1.74+(height+.637+b)*sin(a))
    for j in range(36):
        x,y=arc(j);u,v=arc(j+1)
        q((x,y,-width),(x,y,width),(u,v,width),(u,v,-width),0x78736a)
        for sign in (-1,1):
            p=width*sign
            q((x,y,p),(u,v,p),(u,line(u),p),(x,line(x),p),0xc0ad8e)
            a,b=arc(j,.46);c,d=arc(j+1,.46)
            p+=sign*.014
            q((x,y,p),(u,v,p),(c,d,p),(a,b,p),pick([0x90816b,0x9d907b,0xa7967b]))
    for s in (-1,1):
        for k in (-width,width):
            q((s*L,-1.76,k),(s*r,-1.76,k),(s*r,line(r),k),(s*L,0,k),0xb2a489)
    N=round(2.2*L)
    for i in range(N):
        a=L*(i/N*2-1)
        b=L*((i+1)/N*2-1)
        y=line(a);h=line(b)
        q((a,y,-width),(b,h,-width),(b,h,width),(a,y,width),pick([0xc6b897,0xc8b998,0xd7c3a0]))
        for j in (-1,1):
            v=j*(width-.105)
            if i%2==0:
                box(a,y,v,.24,.942,.25,shell)
                bulb(a,y+.94,v,.181,.178,0xbeb297,5)
            for f in (.24,.74):
                beam((a,y+f,v),(b,h+f,v),.124,shell)
    for j in range(crowd):
        v=(j+.5)/crowd
        a=L*(2*v-1)
        b=width*((j%3)-1)*.563+un(-.265,.265)
        person(a,line(a)+.004,b,un(.82,1.047))
    space()

def roofline(y,w,d,lively=False,rise=1.32):
    # Continuous tiled curves. A lighter upturned rim catches the afternoon light.
    paint=pick([0x555d62,0x595a60,0x60676a,0x4b545b,0x49545d,0x4f6062])
    for k in (-1,1):
        def p(a,b):
            return (a*(w/2+.36),y+rise*(1-b)**1.68+.315*abs(a)**6*(1+b*.51),k*b*(d/2+.51))
        for t in (-1,-.64,.0,.64):
            u=1 if t==.64 else (.64 if t==0 else (0 if t==-.64 else -.64))
            for j in range(3):
                q(p(t,j/3),p(t,(j+1)/3),p(u,(j+1)/3),p(u,j/3),tint(paint,1.122-.049*j))
            a,b=p(t,1),p(u,1)
            q(a,b,(b[0],b[1]-.128,b[2]),(a[0],a[1]-.128,a[2]),0x353436)
        if lively:
            for i in range(17):
                t=i/8-1
                for j in range(3):
                    q(p(t,j/3),p(t,(j+1)/3),p(t+.013,(j+1)/3),p(t+.013,j/3),0x777573)
    beam((-w/2-.4,y+rise+.122,0),(w/2+.4,y+rise+.122,0),.128,lead)
    if lively:
        for j in (-1,1):
            px=j*w*.5
            for k in (-1,1):
                # Stucco stepped gable and slate weather caps.
                for n,h in enumerate([rise+.58,rise+.12,.734]):
                    f=k*n*d/6;g=k*(n+1)*d/6
                    q((px,y-.1,f),(px,y-.1,g),(px,y+h,g),(px,y+h,f),0xe8dbbf)
                    box(px,y+h,(f+g)/2,.285,.142,d/6+.06,0x5e676d)
    else:
        for j in (-1,1):
            px=j*w/2
            tri((px,y,d/2),(px,y,-d/2),(px,y+rise,0),ivory)

def dwelling(x,z,w,d,stories=1,angle=0,store=False):
    space(x,z,angle)
    b=stories*2.768
    color=pick([0xd2c3a8,0xded1b6,0xbcae98,0xf4e8d2,0xebdcc6,0xe4d2ac])
    box(0,.01,0,w,b,d,color)
    roofline(b,w,d,store,un(1.1,1.52))
    p=d/2
    for i in range(stories):
        y=2.768*i
        panel(0,y+.115,p+.016,w,.182,umber)
        panel(0,y+2.38,p+.015,w,.223,wood)
        for j in range(4):
            a=w*(j/3-.5)
            panel(a,y,p+.017,.125,2.66,wood)
            if j==3:continue
            u=a+w/6
            level=(.695 if i else .24)
            panel(u,y+level,p+.054,w*.296,2.227-level,0x3e322d)
            if store:
                for j1 in range(5):
                    panel(u+w*(j1-2)*.052,y+level,p+.084,.062,2.245-level,0x996742)
                for dy in (1.4,2):
                    panel(u,y+dy,p+.088,w*.29,.07,0xb78d64)
    if store:
        for m in (-1,1):
            box(m*(w/2-.07),0,p+.16,.189,b,.187,wood)
            beam((m*w*.375,2.56,p+.52),(m*w*.375,1.98,p+.52),.038,wood)
            bulb(m*w*.375,1.9,p+.52,.237,.338,0xcb3921,6)
            beam((m*w*.375,1.62,p+.52),(m*w*.375,1.38,p+.52),.053,0xb14c1e)
        # Edge trim of the silk awning is visible under the deep upper eave.
        awning=pick([0x997451,0xbf9e65,0xae6240,0x496465,0xa78e74,0xaf9d77])
        q((-w*.49,2.66,p),(w*.49,2.66,p),(w*.493,2.38,p+1.21),(-w*.493,2.38,p+1.21),awning)
        panel(0,2.19,p+1.21,w*.986,.24,tint(awning,.783))
        box(0,2.195,p+1.285,w*.428,.622,.14,0x412a20)
        for j in (-1,0,1):
            xg=w*.106*j
            panel(xg,2.33,p+1.369,.261,.348,wheat)
            panel(xg,2.43,p+1.375,.162,.097,umber)
        if stories==2:
            box(0,2.737,p+.316,w,.153,.523,0x5a4035)
            for i in range(15):
                panel(w*(i/14-.5),2.832,p+.593,.065,.652,0x9d5837)
            box(0,3.464,p+.546,w,.086,.13,wood)
    space()

def ceremonial_gate(x,z,angle=0):
    space(x,z,angle)
    for u in (-6.94,-3.34,3.34,6.94):
        h=6.84 if abs(u)<5 else 4.84
        box(u,.01,0,1.17,.39,1.72,ash)
        box(u,.4,0,.75,.87,1.14,shell)
        beam((u,1.27,0),(u,h,0),.335,cinnabar,.293,8)
        for k in (-1,1):
            beam((u,.68,.834*k),(u,2.42,0),.197,0x99917f)
        box(u,h-.936,0,.92,.183,1.26,0x423627)
        box(u,h-.719,0,1.27,.208,1.54,wheat)
    for i in (-1,0,1):
        u=5.14*i
        w=3.62 if i else 6.7
        h=4.84 if i else 6.84
        box(u,h-1.58,0,w,.96,.43,0x365654)
        for dy in (-1.71,-.677):
            box(u,h+dy,0,w+.54,.221,.64,0x8a3e28)
            box(u,h+dy+.213,0,w+.537,.066,.668,wheat)
        for k in (-1,1):
            beam((u+k*w*.494,h-2.69,0),(u+k*(w*.5-1.46),h-1.55,0),.175,cinnabar)
            xg=u+w*.311*k
            beam((xg,h-1.6,0),(xg,h-2.22,0),.036,wood)
            bulb(xg,h-2.265,0,.331,.387,0xcb3921,8)
            panel(u,h-1.446,.24*k,w*.52,.615,0x351f17)
            for j in (-1,0,1):
                panel(u+j*.132*w,h-1.39,.25*k,w*.086,.5,wheat)
        space(x+u*cos(angle),z+u*sin(angle),angle)
        hip(h-.251,w*.54+.61,1.521,1.181)
        space(x,z,angle)
    space()

def barrow(x,z,a):
    space(x,z,a)
    for k in (-1,1):
        for j in range(12):
            def spoke(i):
                return (.57*cos(i*pi/6),.57+.57*sin(i*pi/6),k*.59)
            beam(spoke(j),spoke(j+1),.068,umber)
            if j%2==0:beam((0,.57,k*.59),spoke(j),.053,wood)
        beam((-.96,.72,k*.34),(2.44,1.06,k*.34),.067,wood)
    box(0,.67,0,1.59,.116,1.01,wood)
    for j in (0,1):
        box(j*.703-.353,.786,0,.67,.715,.857,0x9b6743)
        box(j*.703-.353,1.48,0,.694,.086,.88,clay)
    person(2.14,.035,0,1.01)
    space()

def porter(x,y,z):
    person(x,y,z,.92)
    beam((x-.91,y+1.06,z+.17),(x+.91,y+1.06,z+.17),.042,wood)
    for u in (x-.843,x+.843):
        for i in (-1,1):
            beam((u,y+1.06,z+.17),(u+i*.28,y+.453,z+.17),.022,wood)
        beam((u,y+.157,z+.17),(u,y+.524,z+.17),.206,0x8d5934,.326,7)
        bulb(u,y+.496,z+.17,.29,.125,wheat)

def umbrella(x,z):
    hue=pick([0xb47548,0x9e472f,0xc79748,0xd0b482,0x58736c,0xdbb178])
    beam((x,0,z),(x,2.77,z),.074,wood)
    for i in range(12):
        def at(j):
            return (x+1.39*cos(j*pi/6),2.16,z+1.39*sin(j*pi/6))
        tri((x,2.708,z),at(i),at(i+1),tint(hue,1+.085*(i%2)))
        beam((x,2.61,z),at(i),.031,0x815e47)
    bulb(x,2.75,z,.094,.116,wood)
    box(x,.054,z+.36,1.926,.608,.962,wood)
    box(x,.646,z+.36,2.11,.103,1.034,clay)
    for j in range(4):bulb(x+j*.429-.597,.873,z+.38,.228,.192,pick([0xa08b42,0xd4943e,0xcc5326]),5)

def ribbon(x,z,u,v,width,col=0xc8b28e):
    L=hypot(u-x,v-z)
    space((x+u)*.5,(z+v)*.5,atan2(v-z,u-x))
    slab(0,0,L,width,col,.021)
    for k in (-1,1):slab(0,k*width*.435,L,.117,0x9c886e,.029)
    space()

def passers(x,z,u,v,width,n,porters=False):
    # Stagger in several files, reserving the edge of the street for stall holders.
    a=atan2(v-z,u-x)
    for i in range(n):
        t=(i+.5)/n; d=(((i*7)%5)/5-.4)*width+un(-.27,.27)
        X=x+(u-x)*t-sin(a)*d
        Z=z+(v-z)*t+cos(a)*d
        space(X,Z,a+(pi if i%2 else 0))
        if porters and i%19==7:porter(0,.025,0)
        else:person(0,.025,0,un(.785,1.058))
    space()

def wind(x,z,h):
    beam((x,0,z),(x,h,z),.115,wood,.065)
    bulb(x,h+.14,z,.132,.186,wheat)
    c=pick([0xa53924,0x9a3524,0xc98937,0x992819])
    q((x,h-.02,z),(x,h-1.318,z),(x+1.54,h-1.17,z+.31),(x+1.54,h+.038,z+.31),c)
    tri((x+1.54,h-1.17,z+.31),(x+1.54,h+.038,z+.31),(x+3.02,h-.8,z-.21),c)
    for j in range(3):panel(x+.26,h-.4-j*.275,z+.062,.276,.17,wheat)

def defences():
    # A projecting enclosure carries a second great arch in line with the inner gate.
    chains=[
        [(320,-28),(380,-28)],
        [(396,-28),(486,-28),(486,7),(505,7),(542,-5),(596,-12),(636,-13.5),(640,-13.5)],
        [(365,-28),(365,-20),(376,-10),(380,-7)],
        [(396,-7),(405,-7),(412,-14),(412,-28)]]
    for path in chains:
        for ((x,z),(u,v)) in zip(path,path[1:]):rampart(x,z,u,v)
        for x,z in path[1:-1]:
            box(x,.02,z,3.72,6.178,3.72,ash)
    for z in (-7,-28):vault(388,z)
    watch(388,-28,6.23)
    # Broad stone forecourt in the open barbican.
    slab(388,-17.5,33.5,16.97,0xb8a389)
    ribbon(388,-2.5,388,-40,7.9,0xc8b8a1)
    for z in (-6.9,-28.01):
        for i in (-1,1):
            wind(388+i*8,z,11.55)
            for j in (3.65,4.76):
                bulb(388+i*j,4.79,z+2.42,.389,.528,0xc14028,8)
                beam((388+i*j,4.94,z+2.42),(388+i*j,6.2,z+2.42),.042,wood)
        box(388,5.49,z+2.144,2.33,.719,.194,0x45322a)
        for j in (-1,1):panel(388+j*.348,5.614,z+2.245,.46,.427,wheat)
    for x,z in [(369,-16.4),(409,-11),(415,-28),(456,-28),(486,6),(492,7),(537,-4),(587,-11)]:
        wind(x,z,11.125)
    for x,z in [(366,-23),(403,-28),(378,-7),(399,-7),(437,-28),(485,-12),(489,7),(494,7),(592,-11.6),(601,-12.1)]:
        person(x,6.23,z,1.008,0x7a3830)
    passers(388,-4.39,388,-36,4.035,52,True)
    passers(370,-18.2,408,-18.2,5.1,24)
    barrow(381,-13,0)
    for x,z in [(377,-21),(380,-23),(396,-15),(372,-23),(402,-22.5)]:umbrella(x,z)
    crossing(388,-2.8,376,25.6,16.24,4.355,3.62,52)
    crossing(468,12.4,441,46.42,23.62,5.77,2.53,25)
    crossing(602,-9,591,23.22,16.72,4.13,2.265,21)

def city():
    tower(403,-62,0,9,1.58)
    # Suburban pagoda garden and closed temple yards beyond the outer road.
    for x,z,angle in [(388,-61,-.14),(418,-63,.139),(358,-62,-.018),(556,-61.72,.081),(617,-57,-.135)]:
        space(x,z,angle)
        box(0,.008,0,13.68,.51,8.69,shell)
        box(0,.518,0,11.36,3.69,6.64,0x9d4b35)
        for j in range(-3,4):
            beam((j*1.85,.512,3.48),(j*1.85,4,3.48),.171,cinnabar)
            if j<3:
                panel((j+.5)*1.85,1.056,3.354,1.46,2.53,0x4e3530)
                for k in (-1,1):panel((j+.5)*1.85+k*.256,1.056,3.378,.065,2.53,wheat)
        hip(4.14,7.454,4.59,2.385)
        space()
        for j in (-1,1):tree(x+j*7.6,z+4,un(1.04,1.736))
    # In the painting an array of two-storey shops steps diagonally away from the gate.
    ribbon(328,-39,387,-39,10.235)
    ribbon(388,-39,493,-51,11.95)
    ribbon(493,-51,633,-36,10.45)
    for j in range(7):
        x=327+8.55*j
        dwelling(x,-48+un(-.42,.31),7.765,6.494,pick([1,2,2]),0,True)
    for j in range(11):
        x=393+8.66*j
        z=-39-(x-388)*.114
        dwelling(x,z-9.635,7.992,6.792,2,-.117,True)
        if j>4:
            dwelling(x,z+9.59,7.69,5.879,pick([1,2]),pi-.117)
    for j in range(15):
        x=498+9*j
        z=-51+(x-493)*.107
        if j not in (6,7,8,12,13):
            dwelling(x,z-9.666,8.32,6.54,pick([1,2,2]),.11,j%3!=0)
        if j not in (3,8):
            dwelling(x,z+9.754,7.863,6.532,pick([1,2,2]),pi+.11,j%4==2)
        if j<9:
            dwelling(x,z+18.751,7.86,6.484,pick([1,2,2]),.11)
    for x,z,a in [(517,-48,.11),(465,-47,pi-.08),(362,-40,.056),(602,-40,.19)]:
        barrow(x,z,a)
    for x,z,u,v,count in [(326,-39,383,-39,47),(391,-39,489,-50.5,105),(494,-51,634,-35.7,105)]:
        passers(x,z,u,v,7.43,count,True)
    for i in range(33):
        x=326+i*9.54
        dwelling(x,-72.6+un(-1.354,1.21),un(6.52,8.4),un(4.53,6.041),pick([1,1,2]),un(-.163,.163))
    for x in (327,332,340,372,379,397,409,428,449,471,549,561,576,587,601,630,633):
        tree(x,-64+un(-1.85,1.83),un(1.323,2))
    for x,z in [(351,-34),(415,-33),(428,-35),(481,-44),(509,-21),(524,-23),(579,-27),(605,-22),(610,-52),(630,-52)]:
        tree(x,z,un(1.1,1.56))
    # A second high lookout is set back behind the market.
    watch(551,-17,0,5.89)
    ceremonial_gate(570,-41.09,pi/2+.116)
    for x,z in [(578,-22),(587,-21),(596,-20),(605,-19),(614,-19),(624,-20),(634,-20)]:
        dwelling(x,z,8.13,5.22,pick([1,2,2]),un(-.13,.09))
    for x in (421,430,439,448,457,466,475):
        for z in (-17.86,-8.4):
            dwelling(x,z+un(-.6,.42),un(7.4,8.228),un(6.2,7.296),pick([1,2]),-.018)
    for i in range(5):
        x=420+8.89*i
        dwelling(x,2.46+1.38*i,8.237,6.135,2,.147,True)
    passers(416,7.23,457.8,14.514,3.334,42)
    for x,z in ((411,3.2),(435,13.17),(463,5.286),(479,1.44),(467,-2)):umbrella(x,z)
    for x,z in [(415,-2),(460,-1),(475,9),(481,-23),(505,1.6),(531,-10)]: tree(x,z,1.34)
    for x in (496,505,514,523,532):
        for z in [-3.99,-13.55]:
            if x>512 and z>-10:continue
            dwelling(x,z,8.13,6.286,pick([1,2,2]),-.148)

def quayside():
    # Craft moor in two loose files, leaving the spans of the bridges open.
    for k in (-1,1):
        for i,x in enumerate((328,341,354,365,397,410,423,435,472,486,499,511,524,537,550,563,576,612,625,634)):
            if x==634 and k==1:continue
            if x==435 and k==1:continue
            p=x+un(-.697,.691)+k*1.18
            z0,z1=banks(p)
            z=(z0+z1)*.5+(z1-z0)*k*.215+un(-.461,.461)
            a,b=banks(p-4);u,v=banks(p+4)
            angle=atan2(u+v-a-b,16)+un(-.134,.151)
            sail=(i in (1,5,9,13,17) and k<0) or (i in (2,6,11,15) and k>0)
            style=pick([0,3]) if sail else pick([0,0,1,2,2,3])
            l=un(9.2,11.65) if sail else un(6.155,9.715)
            if x in (625,634,354,365):l=min(l,7.633)
            boat(p,z,angle+pi*(k==1),l,sail,style)
    for x in (337,352,366,404,420,451,480,510,535,556,581,611,628):
        z=banks(x)[1]
        for t in range(4):
            box(x,-.208-.306*t,z-.523*t,3.77,.315,.652,0xb9a789)
        for k in (-1,1):
            beam((x+2.09*k,water-.073,z-1.81),(x+2.09*k,.523,z-1.81),.144,wood,n=6)
        for x0 in (-.948,.726):person(x+x0,.022,z+1.091,un(.843,1.041))
    for x in range(326,637,7):
        z=banks(x)[0]
        if 366<x<395 or 430<x<446 or 460<x<474 or 596<x<608:continue
        if x%3==0:
            tree(x,z-1.56,un(.854,1.307),True)
        else:
            person(x,.019,z-1.34,un(.846,1.041))
    for x in range(326,637,6):
        z=banks(x)[1]
        if 367<x<386 or 430<x<450 or 583<x<603:continue
        if x%5==0:tree(x,z+1.66,un(.839,1.33),True)
        else:
            person(x,.012,z+un(1.32,2.71),un(.85,1.04))

def commons():
    # Busy approach to the bridge, flanked by tea houses and street tables.
    ribbon(376,25.57,356,76.32,8.04)
    passers(376,26.47,356,75,6.44,62,True)
    for x,z in [(379,21),(364,55),(355,72)]:
        if z>24:barrow(x+1.81,z,1.94)
    for i in range(6):
        x=373.625-3.02*i;z=31.821+7.93*i
        for side in (-1,1):
            a=x+side*9.365;b=z+side*3.644
            if side>0 and i==5:continue
            dwelling(a,b,7.904,6.574,pick([1,2]),1.938 if side>0 else -1.204,True)
    for x in (326,334.8,343.55,352.33):
        for j in range(6):
            if x>349 and j>2:continue
            if x>342 and j>4:continue
            z=banks(x)[1]+9.25+j*10.24
            dwelling(x,z+un(-.685,.633),un(6.83,7.941),un(5.49,7.216),pick([1,2,2]),-.05 if j else pi-.091,j==0)
    for x in (393,402,411,420,429):
        for j in range(3):
            if x==429 and j==2:continue
            z=banks(x)[1]+10.91+j*9.742
            dwelling(x-4.239*j-(.87 if x==429 and j==1 else 0),z,7.979,6.181,pick([1,1,2]),.276+(pi if j==0 else 0),j==0)
    for x,z in [(357,32),(365,20),(397,32),(414,36),(423,42),(405,71),(331,31),(344,69)]:
        tree(x,z,un(1.12,1.58))
    for x in (329,349,362,394,408,417,430):
        umbrella(x,banks(x)[1]+4.718)
    ribbon(441,46.42,419,75.3,7.4)
    passers(440,47.464,419.5,75.3,4.126,33)
    # The market of the eastern quay is punctuated by banners and an ornate tripartite gateway.
    ribbon(448,51.12,518.31,40.32,7.81)
    ribbon(518.31,40.32,592,26.45,8.56)
    passers(448,51.12,518.31,40.32,5.82,61)
    passers(520,40.33,585,27.55,5.83,51)
    ceremonial_gate(518.31,40.32,pi/2-.17)
    for i in range(15):
        x=452+i*9.17
        z=49.44-(x-448)*.164+11.817+(2.032 if i in (7,8) else 0)
        dwelling(x,z,8.426,6.63,pick([1,2,2]),pi-.164,i%2==0)
        if i%3==0:umbrella(x,z-6.045)
    for i in range(16):
        x=435+9.12*i
        z=71.82-(x-448)*.142 if i else 72.91
        dwelling(x,z,8.147,6.81,pick([1,1,2]),un(-.266,-.094))
        if i>7:
            dwelling(x,73+un(-1.1,.862),8.06,5.99,pick([1,2]),un(-.13,.143))
    ribbon(591,23.22,580,73,6.931)
    passers(591,23.22,580.17,72,4.985,35)
    for i in range(5):
        x=601.36-i*1.85;z=29.54+i*9.19
        dwelling(x,z,8.241,6.24,pick([1,2,2]),pi/2+.2,True)
    for x in (611,620,629):
        for k in range(5):
            z=29.42+k*9.44
            if k==3 and x<623:continue
            dwelling(x,z+un(-.6,.57),8,6.509,pick([1,1,2]),un(-.077,.073)+(pi if k==0 else 0),not k)
    for x,z in [(451,43.71),(467,44.93),(488,42.695),(515,32.449),(544,29.358),(560,26.91),(578,24.24),(603,23.223),(620,22.648)]:
        wind(x,z,un(6.736,9.756))
    for x,z in [(453,66),(481,61.4),(501,58.6),(519,56.02),(538,52.15),(549,51.34),(568,48.24),(607,59),(616,55)]:
        tree(x,z,un(1.16,1.5))

def build():
    # Keep caller's random stream and coordinate transform isolated.
    saved=R.getstate()
    R.seed(1759388)
    space()
    try:
        defences()
        city()
        quayside()
        commons()
    finally:
        space()
        R.setstate(saved)
