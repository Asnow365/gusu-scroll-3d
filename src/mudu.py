"""木渎水镇。临河深宅、画舫、戏台与沿街市集。"""
from watercity import *
from ground import banks

WHITE=0xf1e7d3
INK=0x35444b
BARK=0x483932
PILLAR=0x94432f
JASPER=0x48675e
SAND=0xC9BBA2
GLAZE=0x495e68
PAPER=[0xfdedd4,0xe2d6bf,0xf4e5ce,0xcabda3,0xe1d6bf]
GREY=[0x50575d,0x4a5053,0x4c5c65,0x5a6261,0x53616d]
LEAF=[0x465d51,0x475744,0x597261,0x798646,0x6f7852,0x969449]

def lantern(x,h,z,n=1):
    beam((x,h,z),(x,h-.96*n,z),.035*n,wood)
    bulb(x,h-.55*n,z,n*.236,.307*n,0xcb3921,7)
    for y in (-.31,-.808):
        beam((x,h+y*n,z),(x,h+(y+.071)*n,z),.155*n,gold,.14*n,6)
    beam((x,h-.8*n,z),(x,h-1.14*n,z),.049*n,sienna,.083*n)

def crown(x,y,z,width,depth,rise,hue=GLAZE):
    # Hip roof with ceramic ridge beasts, upturned corners and copper finials.
    for sign in [-1,1]:
        def p(u,v,hip):
            h=rise*(1-v)**1.56+(abs(u)**5)*(.11*v+.63*v**3)
            w=width*.5;d=depth*.5;r=w-d*.76
            if not hip:return (x+u*(r+(w-r)*v),y+h,z+sign*d*v)
            return (x+sign*(r+(w-r)*v),y+h,z+u*d*v)
        for hip in [False,True]:
            for i in range(-6,6):
                u=i/6; v=(i+1)/6
                for k in range(4):
                    a=k*.25;b=a+.25
                    if hip and k==0:
                        tri(p(u,a,hip),p(v,b,hip),p(u,b,hip),tint(hue,1.12))
                    else:
                        q(p(u,a,hip),p(v,a,hip),p(v,b,hip),p(u,b,hip),tint(hue,1.12-.061*k))
                    if not hip or i%2==0:
                        beam(p(u,a,hip),p(u,b,hip),.046,tint(hue,1.28))
                beam(p(u,1,hip),p(v,1,hip),.128,INK)
            for end in (-1,1):
                if hip:continue
                for k in range(4):
                    beam(p(end,k*.25,hip),p(end,(k+1)*.25,hip),.114,0x878171)
                X,H,Z=p(end,1,False)
                beam((X,H,Z),(X+.288*end,H+.407,Z+.3*sign),.13,INK,.03)
                bulb(X,H-.24,Z,.109,.142,gold)
    r=width*.5-depth*.38
    beam((x-r,y+rise+.127,z),(x+r,y+rise+.127,z),.214,INK)
    for side in (-1,1):
        beam((x+r*side,y+rise,z),(x+(r+.41)*side,y+rise+.692,z),.237,INK,.067)
        bulb(x+(r+.41)*side,y+rise+.722,z,.11,.127,gold)

def grove(x,z,s,petal=False):
    # A sloping trunk and spreading crown with sparse spring blossoms.
    c=pick(LEAF) if not petal else pick([0xc39782,0xdab798,0xdea890,0xe8d0b2])
    a=un(-.81,.81)*s
    beam((x,0,z),(x+a,3.94*s,z),.224*s,BARK,.09*s,5)
    for j in range(5):
        l=un(.92,1.9)*s;h=(2.95+j*.516)*s
        X=x+a+l*cos(j*2.42);Z=z+l*sin(j*2.42)
        beam((x+a*.72,h*.54,z),(X,h,Z),.12*s,BARK,.04*s)
        bulb(X,h,Z,un(1.46,2.14)*s,un(.82,1.55)*s,tint(c,un(.73,1.13)),6,4,.91)
        if petal:
            for k in range(3):
                bulb(X+1.12*s*cos(2.1*k+j),h+.24*s,Z+1.34*s*sin(2.1*k+j),.52*s,.5*s,0xebd3b5,5,4)

def gate(x,z):
    # A traversable circular door in a continuous plaster screen.
    for i in range(40):
        def p(j,d,r):
            u=j*pi/20
            return (x+r*cos(u),1.68+r*sin(u),z+d)
        def edge(j,d):
            u=j*pi/20
            return p(j,d,1.68/max(abs(cos(u)),abs(sin(u))))
        for d in (-.25,.25):
            q(p(i,d,1.633),p(i+1,d,1.633),edge(i+1,d),edge(i,d),WHITE)
        q(p(i,-.25,1.54),p(i+1,-.25,1.54),p(i+1,.25,1.54),p(i,.25,1.54),INK)
        beam(p(i,.25,1.61),p(i+1,.25,1.61),.115,0x707069)
        beam(p(i,-.25,1.61),p(i+1,-.25,1.61),.111,0x71726d)
    box(x,3.36,z,3.36,.69,.5,WHITE)
    roof(x,4.04,z,6.23,2.29,.82,False)
    for s in (-1,1):
        box(x+s*2.1,0,z,.35,4,.65,INK)
        lantern(x+s*2.14,4,z+.87)

def hall(x,z,wid,dep,h):
    box(x,0,z,wid+.8,.6,dep+1.64,0xa69c8d)
    for k in range(3):
        box(x,.194*k,z+dep*.5+1.82-k*.359,5.52,.198,.4,0xb4aa98)
    box(x,.6,z-.59,wid-.45,h-.6,dep-1.88,WHITE)
    box(x,.62,z+dep*.5-1.46,wid-.69,h-1.17,.23,BARK)
    for u in range(-18,19):
        X=x+u*(wid-1.11)/36
        box(X,.78,z+dep*.5-1.34,.057,h-1.71,.009,0x987355)
    for side in [-1,1]:
        zz=z+side*(dep*.5+.17)
        for u in range(-3,4):
            X=x+u*(wid-.63)/6
            beam((X,.56,zz),(X,h,zz),.18,PILLAR,.17,6)
            box(X,h-.62,zz,.62,.28,.51,JASPER)
            box(X,h-.34,zz,1.2,.24,.64,0x985736)
            box(X,.6,zz,.487,.376,.487,0x6d6c6b)
            if side>0 and u in (-2,-1,1,2):
                lantern(X,h-.46,zz+.49,1.38)
        box(x,h-.21,zz,wid,.27,.38,BARK)
        box(x,h-.64,zz,wid-.18,.32,.229,JASPER)
        box(x,h-.41,zz,wid,.092,.413,gold)
    crown(x,h,z,wid+3.2,dep+3.26,2.64)

def court():
    space(1361,-34,-.038)
    for s in (-1,1):
        for a in [-1,1]:
            box(12.84*a,0,s*24,22.32,4.05,.5,WHITE)
            box(12.84*a,.035,s*24,22.32,.57,.61,0x7d7e78)
            box(12.84*a,4.04,s*24,22.32,.19,.81,INK)
        box(24*s,0,0,.51,4.05,48.5,WHITE)
        box(24*s,4.03,0,.814,.226,48.6,INK)
        box(24*s,.021,0,.613,.573,48.63,0x7b7c78)
        for i in [-3,-2,-1,1,2,3]:
            box(i*6.43,1.55,24.25,1.64,1.29,.05,INK)
            for k in range(-2,3):
                box(i*6.43+k*.286,1.55,24.29,.052,1.29,.04,clay)
                box(i*6.43,2.18+k*.239,24.29,1.64,.046,.04,clay)
        gate(0,24*s)
        # Covered gallery open to the gardens on both sides.
        for j in range(-6,7):
            for dx in (-1.35,1.35):
                beam((20.73*s+dx,0,3.14*j),(20.73*s+dx,3.77,3.14*j),.145,PILLAR)
            if j%2==0:lantern(20.73*s,3.71,j*3.14)
        box(20.73*s,.02,0,3.4,.26,38.2,SAND)
        for k in [-1,1]:
            zz=20.73*s
            q((zz,4.42,-19.49),(zz,4.42,19.49),(zz+k*1.99,3.61,19.49),(zz+k*1.99,3.61,-19.49),GLAZE)
            beam((zz+k*1.99,3.61,-19.5),(zz+k*1.99,3.61,19.51),.142,INK)
        for k in range(4):grove(s*un(15.16,17.3),-17.91+k*9.7,un(1.1,1.68),k==2)
        house(15.6*s,16,5.44,7.2,1,False)
    hall(0,-15.35,23.62,9.18,6.91)
    hall(0,-1.45,20.29,7.45,5.04)
    for i in range(22):
        box(0,.017,5.36+.855*i,3.57,.045,.826,pick([0xbfb297,0xc4b79e,0xb9ae98]))
    for j in range(28):
        a=j*pi/14;b=a+pi/14
        def pond(k):
            return (7.9+5.09*cos(k),.056,11.7+6.74*sin(k))
        tri((7.9,.056,11.7),pond(a),pond(b),0x779387)
        x,y,z=pond(a)
        bulb(x,.14,z,un(.41,.86),un(.32,.67),pick([0x939182,0x807f73,0x7e7c6e]),5)
    for i in range(17):
        x=un(5.45,10);z=un(8,16)
        bulb(x,.09,z,.362,.048,0x708053,7,4)
        if i%4==0:bulb(x,.165,z,.148,.121,0xe7b98d,6)
    for _ in range(20):
        bulb(un(-10.29,-5.03),.62,un(7.1,13.1),un(.84,1.66),un(1.2,3.95),pick([0x908a7b,0x777d76,0x8c8d7c]),5)
    crown(-7.73,3.8,17.49,7.1,6.35,2.47)
    for j in [-2.32,2.32]:
        for k in [-2.07,2.07]:
            beam((-7.73+j,.1,17.49+k),(-7.73+j,3.92,17.49+k),.184,PILLAR)
    box(-7.73,0,17.49,5.72,.43,5.16,SAND)
    pond_bridge()
    for j in range(13):person(un(-1.39,1.39),.07,un(6.52,22.96),un(.8,1.05))
    space()

def stage():
    space(1563,-10,.04)
    box(0,0,0,16.64,1.39,9.48,0x888679)
    box(0,1.39,0,16.85,.25,9.56,wood)
    for side in (-1,1):
        for j in range(5):
            box(9.09*side,.328*j,2.3-j*.46,1.8,.33,.49,SAND)
        box(7.48*side,1.64,-.54,.29,5.19,7.51,PILLAR)
        for z in [-4,-1.4,1.2,3.82]:
            beam((7.47*side,1.6,z),(7.47*side,7.94,z),.208,wood)
        for y in [2.55,3.45,4.35]:
            lantern(7.49*side,y,4.19,1.08)
        beam((7.47*side,4.98,3.88),(5.01*side,6.42,3.88),.215,PILLAR)
        beam((7.47*side,6.33,3.88),(4.83*side,6.49,3.88),.129,gold)
    box(0,1.64,-4.08,15,5.52,.39,0x803527)
    for j in range(-8,9):
        box(j*.812,1.81,-3.83,.059,5.09,.09,0xb97c46)
    for j in range(-4,5):
        box(j*1.72,6.61,4.13,.88,.48,1.51,0x9e4b2f)
        box(j*1.72,7.06,4.13,1.43,.27,1.85,JASPER)
        if j in (-3,-2,2,3):lantern(j*1.72,6.53,4.7,1.6)
    for i in [-1,1]:
        box(0,6.39,4*i,15.4,.258,.4,wood)
        box(0,6.75,4*i,15.5,.285,.32,JASPER)
        box(0,7.24,4*i,16.68,.093,.93,gold)
    crown(0,7.38,0,19.4,12.5,2.96)
    box(0,8.88,0,11.73,2.62,6.97,0x804936)
    for i in range(-6,7):
        box(i*.88,9.56,3.54,.56,1.43,.1,INK)
        box(i*.88,9.56,3.64,.075,1.43,.044,0xa57847)
    crown(0,11.29,0,15.05,9.14,2.78,0x40565a)
    for j in range(-2,3):
        y=1.64;x=j*2.04;z=un(.28,1.99);h=un(.94,1.13)
        person(x,y,z,h,[0x405f67,0xcfa04a,0xb13621,0x3d6670,0xcd7643][j+2])
        bulb(x,y+1.59*h,z,.182,.183,0x222337)
        if j:
            beam((x+.24,y+.75,z+.14),(x+1.12,y+2.04,z+.24),.036,gold)
            bulb(x+1.12,y+2.04,z+.24,.26,.312,0xba4630,7,0,.16)
    for j in range(6):
        for i in range(-6,7):
            if R.random()>.88:continue
            person(i*1.17+un(-.25,.25),0,5.24+j*.94+un(-.134,.134),un(.75,1.14))
    space()

def painted_barge(x,z,az):
    """A long, roofed passenger boat, with a second deck and pennants."""
    start=len(allFaces)
    space(x,z,az)
    def deck(u,s):
        return (10.81*u,-.33+.668*abs(u)**5,s*(1.93-1.57*u**6))
    for i in range(-12,12):
        a,b=i/12,(i+1)/12
        q(deck(a,1),deck(b,1),deck(b,-1),deck(a,-1),0xc18b53)
        for s in [-1,1]:
            u,v=deck(a,s),deck(b,s)
            q(u,v,(v[0]*.95,-1.75,v[2]*.61),(u[0]*.95,-1.75,u[2]*.61),wood)
            beam(u,v,.106,BARK)
            beam((u[0],u[1]+.69,u[2]),(v[0],v[1]+.69,v[2]),.067,PILLAR)
            beam(u,(u[0],u[1]+.74,u[2]),.068,PILLAR)
    for side in (-1,1):
        for k in range(-3,4):
            X=k*1.93;Z=side*1.41
            beam((X,-.36,Z),(X,2.52,Z),.107,0x7f362b)
            if k<3:
                box(X+.96,.21,Z,1.84,1.74,.073,JASPER)
                for j in range(3):box(X+.45+j*.51,.54,Z+side*.05,.341,1.04,.08,0xdfb26d)
            if k%2:lantern(X,2.34,Z+.39*side,.82)
        beam((-6.52,2.24,side*1.5),(6.52,2.24,side*1.5),.144,wood)
        px=side*7.63
        beam((px,-.18,0),(px,5.95,0),.086,wood,.046)
        tri((px,5.73,.02),(px-1.9,5.55,.145),(px,5.106,.02),0xb64228)
        beam((px,5.1,0),(px,-.18,side*1.71),.018,wood)
        person(px-.42,-.16,-.88,.97)
    crown(0,2.4,0,13.98,4.5,1.014)
    box(.24,3,0,6.82,1.66,2.58,PILLAR)
    for i in range(8):
        box(-2.49+i*.758,3.63,1.33,.54,.78,.05,0x583528)
    crown(.24,4.64,0,8.18,3.67,.98,JASPER)
    vessels.append((start,len(allFaces),x,z,az))
    space()

def port():
    # Coordinates follow the two opposing runs of boat traffic, leaving the central
    # channel clear for the passenger boat. Pairs are (x, fraction across the river).
    painted_barge(1484,-1,-.08)
    for x,t,l in [(1289,.31,9),(1297,.73,10),(1312,.52,12),(1328,.72,9),
                  (1333,.23,7),(1346,.49,11),(1360,.78,12),(1370,.32,14),
                  (1382,.69,9),(1394,.32,11),(1409,.64,14),(1417,.26,11),
                  (1426,.82,8),(1437,.51,14),(1444,.19,13),(1451,.76,10),
                  (1462,.34,11),(1466,.63,9),(1477,.16,8),(1482,.79,12),
                  (1496,.19,11),(1502,.64,10),(1514,.277,9),(1520,.734,13),
                  (1533,.45,10),(1546,.697,8),(1552,.29,9),(1565,.52,12),
                  (1576,.72,8),(1588,.34,11)]:
        a,b=banks(x)
        f,g=banks(x+4);p,r=banks(x-4)
        az=atan2((1-t)*(f-p)+t*(g-r),8)+un(-.12,.12)
        if t<.48:az+=pi
        boat(x,a+t*(b-a),az,l,x in [1312,1370,1409,1437,1444,1482,1520,1565],pick([0,1,2,3]))
    for x in (1298,1337,1361,1387,1421,1441,1465,1510,1550,1582):
        side=0 if x in (1298,1361,1421,1465,1582) else 1
        az=atan2(banks(x+2)[side]-banks(x-2)[side],4)+pi*side
        space(x,banks(x)[side],az)
        for j in range(6):
            box(0,-.19*j-.058,j*.441,4.311,.192,.457,pick([0x9b927f,0xab9e88,0xb9ac98]))
        for k in (-1,1):beam((k*2.26,-1.65,2.18),(k*2.26,.62,2.18),.133,wood,.108,6)
        person(.65,-.413,1.31,1.02)
        space()

def shop(x,z,angle,wi,dep,floors):
    space(x,z,angle)
    h=3*floors;g=dep*.5+.068
    box(0,0,0,wi,h,dep,pick(PAPER))
    box(0,.041,-.03,wi+.13,.422,dep+.15,0x746c61)
    roof(0,h,0,wi+.848,dep+1.38,un(1.24,1.95),False)
    for k in (-1,1):
        X=k*wi*.5
        tri((X,h,-dep*.5),(X,h,dep*.5),(X,h+1.38,0),WHITE)
        box(X,1.56,0,.06,.82,.99,INK)
        for j in [-1,0,1]:box(X,1.59,j*.29,.09,.782,.052,clay)
    for j in range(floors):
        y=j*3
        box(0,y+2.71,g,wi,.252,.24,BARK)
        box(0,y+.16,g,wi,.29,.23,BARK)
        for i in range(4):
            a=(i/3-.5)*wi
            box(a,y,g,.144,2.82,.163,wood)
            if i==3:continue
            X=a+wi/6
            box(X,y+.17,g,wi*.289,2.42,.156,0x413529)
            if i==1 and j==0:continue
            box(X,y+.74,g+.083,wi*.268,1.54,.04,pick([0x9a7850,0xad895b,0x755741]))
            for k in (-2,-1,0,1,2):
                box(X+k*wi*.047,y+.69,g+.115,.073,1.67,.041,0x503626)
            for d in (1.05,2.01):box(X,y+d,g+.157,wi*.296,.089,.056,wood)
    if floors>1:
        box(0,3.018,g+.51,wi,.197,1.3,wood)
        for i in range(13):box((i/12-.5)*wi,3.13,g+1.064,.079,.85,.088,wood)
        box(0,3.91,g+1.07,wi+.19,.121,.147,PILLAR)
    color=pick([0xb57049,0x928379,0xcbad78,0x537370,0x884436])
    for i in range(8):
        u=wi*(i/8-.5);v=u+wi/8
        col=tint(color,1.04 if i%2 else .96)
        q((u,2.85,g),(v,2.85,g),(v,2.54,g+1.47),(u,2.54,g+1.47),col)
        q((u,2.54,g+1.47),(v,2.54,g+1.47),(v,2.29,g+1.47),(u,2.29,g+1.47),col)
    for k in (-1,1):
        beam((k*wi*.455,0,g+1.34),(k*wi*.455,2.63,g+1.34),.097,wood)
        lantern(k*wi*.365,2.43,g+1.48,.978)
    box(0,1.77,g+1.52,2.51,.63,.15,BARK)
    for j in [-.76,0,.76]:
        for i in [-1,1]:
            box(j+.061*i,1.864,g+1.6,.046,.394,.016,gold)
            box(j,2.039+.116*i,g+1.6,.344,.04,.016,gold)
    for i in [-1,1]:
        box(i*wi*.297,.07,g+.567,wi*.199,.818,.71,wood)
        box(i*wi*.297,.843,g+.567,wi*.224,.068,.853,clay)
        for j in (-1,0,1):bulb(i*wi*.297+.41*j,1.08,g+.58,.184,.208,pick([0x946234,0xbe7542,0xb99e6a,0x877243]),5)
    space()

def frontage():
    for sid,centres in enumerate([
        [1298,1309,1325,1396,1406,1417,1457,1467,1477,1487,1497,1507,1520,1532,1542,1582,1593],
        [1289,1312,1323,1334,1345,1356,1367,1381,1393,1403,1433,1463,1475,1518,1530,1541,1578,1590]]):
        sign=1-2*sid
        for x in centres:
            az=atan2(banks(x+3)[sid]-banks(x-3)[sid],6)
            z=banks(x)[sid]
            shop(x,z-sign*10.56,az+pi*sid,un(7.43,8.41),un(5.46,6.8),pick([1,1,2,2]))
            space(x,z,az+pi*sid)
            for i in range(5):
                person((i-2)*1.56+un(-.427,.427),.04,un(-4.73,-1.22),un(.86,1.09))
            if R.random()<.41:
                beam((-3.62,0,-.51),(-3.62,5.23,-.51),.084,BARK,.049)
                beam((-3.74,5.13,-.51),(-2.66,5.13,-.51),.054,wood)
                box(-3.172,2.1,-.51,.8,2.966,.037,pick([PILLAR,JASPER,0xbf985b]))
                for i in range(3):
                    box(-3.172,2.531+i*.795,-.51,.31,.355,.048,ivory)
            space()
    for side,coords in enumerate([(1286,1317,1336,1351,1372,1386,1426,1437,1450,1513,1550,1575),
                                   (1302,1340,1351,1362,1375,1412,1424,1446,1470,1482,1493,1510,1548,1560,1571)]):
        for x in coords:
            z=banks(x)[side]+(2*side-1)*.85
            tree(x,z,un(.88,1.53),x%3==0)
    for x in [1336,1342,1348,1354,1368,1374,1380,1434,1442,1450,1549,1576]:
        z=banks(x)[0]
        kiosk(x,z-5.78,pick([0x9c6753,0xc9a36f,0x475963,0x987f59]))
        for i in range(5):person(x+i*.91-1.82,.025,z-un(2.01,4.39),un(.79,1.13))

def lane(x,z,az):
    space(x,z,az)
    w=un(6.47,8.82); d=un(4.79,6.87); h=pick([3.21,3.45,5.79])
    c=pick(PAPER);tc=pick(GREY)
    box(0,0,0,w,h,d,c)
    for k in [-1,1]:
        tri((k*w*.5,h,-d*.5),(k*w*.5,h,d*.5),(k*w*.5,h+1.39,0),c)
        X=w*.5+.44
        for i in range(4):
            u=(i-2)*X*.5;v=u+X*.5
            def r(a,b):
                return (a,h+1.57*(1-b)**1.45+.32*abs(a/X)**5*b,k*b*(d*.5+.598))
            for t in (0,.5):q(r(u,t),r(v,t),r(v,t+.5),r(u,t+.5),tint(tc,1.11-t*.2))
            beam(r(u,1),r(v,1),.12,INK)
        for i in (-1,0,1):
            box(i*w*.305,.38,k*d*.5,w*.232,1.98,.149,BARK)
            if h>5:box(i*w*.305,3.53,k*d*.5,w*.22,1.531,.142,wood)
        box(0,h-.12,k*d*.5,w,.16,.232,wood)
    beam((-X,h+1.6,0),(X,h+1.6,0),.14,INK)
    space()

def hinterland():
    for side in [0,1]:
        for j in range(5):
            x=1288+un(0,4)
            while x<1593:
                z=banks(x)[side]+(2*side-1)*(22.86+j*10.8+un(-.94,1.07))
                if abs(z)<73.3 and not (not side and 1329<x<1393 and z>-65):
                    if R.random()<( .71 if j<3 else .39):lane(x,z,un(-.2,.2)+(.34 if 1496<x<1558 else 0))
                    else:grove(x,z,un(1,1.93),R.random()<.13)
                x+=un(10.9,14.23)
    for x in range(1289,1593,5):
        grove(x,un(-71,-69),un(1.08,1.97))
    for x in (1287,1316,1417,1429,1442,1486,1496,1507,1552,1562,1570):
        z=banks(x)[1]+11
        grove(x,z,un(1.23,1.57),x%2==0)

def pond_bridge():
    # Slender garden footbridge over the lotus pool.
    def path(i):
        return (1.87+i*.595, .11+1.36*sin(pi*i/20),11.7)
    for i in range(20):
        x,h,z=path(i)
        u,v,z=path(i+1)
        q((x,h,z-.92),(x,h,z+.92),(u,v,z+.92),(u,v,z-.92),SAND)
        for k in (-1,1):
            Z=z+k*.887
            q((x,h,Z),(x,h-.264,Z),(u,v-.264,Z),(u,v,Z),0x8a7b69)
            if i%2==0:
                box(x,h,Z,.118,.878,.12,WHITE)
                bulb(x,h+.89,Z,.107,.108,0xd4bd97,5)
            for dy in (.15,.72):
                beam((x,h+dy,Z),(u,v+dy,Z),.078,0xbfad91)
    for i in (5,11,13,17):
        person(*path(i),.86)

def parasol(x,z,h,c):
    def edge(i,r):
        a=i*pi/8
        return (x+r*cos(a),h-.46*r,z+r*sin(a))
    beam((x,0,z),(x,h+.24,z),.064,BARK,.046)
    bulb(x,h+.116,z,.102,.099,gold)
    for j in range(16):
        tri((x,h,z),edge(j,1.23),edge(j+1,1.23),tint(c,.92+(j%2)*.11))
        beam((x,h,z),edge(j,1.28),.029,clay)

def silk_market():
    # Display hanging silk lengths beside the tea houses.
    for index,x in enumerate([1419,1424,1440,1453,1490,1501,1509,1559]):
        space(x,banks(x)[1]+6.46,atan2(banks(x+3)[1]-banks(x-3)[1],6))
        for k in (-1,1):
            box(1.716*k,0,0,.35,.238,.84,INK)
            beam((1.716*k,0,0),(1.716*k,3.26,0),.075,wood)
        beam((-1.89,3.07,0),(1.89,3.07,0),.138,BARK)
        for i,c in enumerate([0xbc6d4c,0x829696,0xc69660,0x804749,0x576775]):
            a=1.411-i*.688
            c=tint(c,un(.77,1.26))
            for j in range(4):
                u=a+j*.145-.292; v=u+.145
                m=(-1)**j*.069
                q((u,3.03,0),(v,3.03,0),(v,.82,-m-.221),(u,.82,m-.221),tint(c,1.04-.092*(j%2)))
                q((u,.82,m-.221),(v,.82,-m-.221),(v,.18,-.132),(u,.18,-.132),c)
                q((u,.78,m-.224),(v,.78,-m-.224),(v,.683,-m-.224),(u,.683,m-.224),gold)
        for j in range(4):person(-1.23+j*.789,.02,un(-1.66,-.79),un(.81,1.01))
        space()
    for x in (1296,1306,1373,1414,1458,1483,1497,1549,1554,1564,1571):
        z=banks(x)[1]+3.15
        parasol(x,z,2.68,pick([0xc5804f,0xb4784b,0xb19065,0xac5038,0xd7bc8f]))
        for i in (-1,1):
            person(x+.69*i,.03,z-.51,un(.82,1.12))
            bulb(x+.49*i,.263,z+.58,.51,.35,0x98734d)
            for j in range(4):
                bulb(x+.49*i+.17*sin(j*1.57),.52,z+.58+.17*cos(j*1.57),.133,.142,pick([0xdd9157,0x758749]),5)
    # Canal paving follows both banks. Small stone slabs end at the same
    # cut line, keeping adjacent segments flush along the bends.
    for side in (0,1):
        sign=2*side-1
        for j in range(160):
            x=1280+j*2
            a=banks(x)[side];b=banks(x+2)[side]
            for k in range(5):
                u=sign*(.05+k*.855);v=u+.854*sign
                q((x,.027,a+u),(x+2,.027,b+u),(x+2,.027,b+v),(x,.027,a+v),
                  pick([0xc1b89f,0xc4baa1,0xc0b399,0xc7b79e]))
            if j%9==2:
                beam((x,-1.65,a-.275*sign),(x,.53,a-.275*sign),.146,wood,.142,6)
    # High banners and strings of silk lanterns beside the opera house.
    for x in (1551,1575):
        beam((x,.022,-2.54),(x,8.92,-2.54),.132,wood,.074)
        for j in range(2):
            beam((x,8.18-j,-2.54),(x+1.23,8.18-j,-2.54),.063,wood)
        tri((x,8.86,-2.54),(x,8.28,-2.54),(x-2.82,8.52,-2.94),PILLAR)
        box(x+.65,3.165,-2.54,.99,5,.055,0xab432f)
        for k in range(5):
            box(x+.65,3.706+.857*k,-2.54,.45,.453,.076,0xe5b161)
    for x1,x2 in [(1551,1555.25),(1570.79,1575)]:
        def link(u):return (x1+(x2-x1)*u,6.44-1.55*sin(pi*u),-4)
        for j in range(8):
            beam(link(j/8),link((j+1)/8),.038,wood)
            if j%2:lantern(*link(j/8),1.23)

def build():
    state=R.getstate()
    R.seed(175905)
    space()
    court()
    stage()
    port()
    frontage()
    hinterland()
    silk_market()
    space()
    R.setstate(state)
