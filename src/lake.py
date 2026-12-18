"""Pavilion gathering, pale limestone, fishing grounds and the long causeway."""
from watercity import *
from ground import banks

JASPER=0x375f55
INK=0x263d44
MADDER=0x9a301f
STRAW=0xd6ac5f
GRANITE=0xb3a891
MOSS=0x787d54
FAR=0x718675

def stone(x,y,z,r,h,c,depth=.76,n=9,fracture=.18):
    # Fluted limestone and outcroppings. Vary the strata independently of the facets.
    spokes=[un(1-fracture,1) for _ in range(n)]
    phase=un(0,1)
    for j,(v,s) in enumerate([(-.19,.97),(.41,1),(.84,.68),(1,.34)]):
        ring=[]
        for i in range(n):
            a=2*pi*i/n+phase+un(-.09,.09)
            b=r*s*spokes[i]*un(1-.5*fracture,1+.5*fracture)
            ring.append((x+b*cos(a)+r*.14*sin(5*v),max(-2.17,y+h*(v+un(-.09,.03))),z+b*depth*sin(a)))
        if j:
            for i in range(n):
                q(last[i-1],last[i],ring[i],ring[i-1],tint(c,un(.87,1.08)+.04*(j-2)),4)
        last=ring
    for i in range(n):tri(last[i],last[i-1],(x,y+1.03*h,z),tint(c,1.09),4)

def pine(x,z,s,y=0):
    lean=un(-1.4,1.4); col=pick([0x374f48,0x314747,0x405641,0x455b4b,0x576451])
    p=(x,y-.06,z)
    for j in range(4):
        u=(x+s*(.24*lean*(j+1)+.4*sin(j*2.7)),y+s*(j+1)*1.48,z+.24*s*sin(2*j))
        beam(p,u,s*(.245-j*.05),0x574335,s*(.199-j*.047),5)
        if j:
            for k in range(2 if j<3 else 1):
                a=j*1.74+k*3.4+x
                l=(3.6-j)*s*un(.86,1.28)
                t=(u[0]+cos(a)*l,u[1]+un(.4,1.1)*s,u[2]+sin(a)*l)
                beam(u,t,.11*s,0x543b2d,.047*s)
                for d in [-1,0,1]:
                    f=t[0]+cos(a+1.4)*d*.91*s
                    h=t[1]+(.56-.31*abs(d))*s
                    g=t[2]+sin(a+1.4)*d*.91*s
                    beam(t,(f,h,g),.057*s,wood,.023*s)
                    bulb(f,h,g,un(.97,1.58)*s,s*un(.39,.71),tint(col,un(.92,1.21)),6,4)
        p=u

def rice(x,z,w,d,angle):
    space(x,z,angle)
    c=pick([0x98a16d,0xb0ac6e,0xb3a967,0x899667,0x9f9d62,0x989354])
    q((-w,.048,-d),(-w,.048,d),(w,.048,d),(w,.048,-d),c,4)
    for j in range(int(d*2.1)):
        zz=-d+.31+j*.95
        c1=tint(c,un(.86,.95))
        q((-w,.052,zz),(w,.052,zz),(w,.058,zz+.42),(-w,.058,zz+.42),c1,4)
        for i in range(max(2,int(w*.75))):
            u=un(-w,w)
            for v in [-.094,.088]:
                tri((u-.075,.048,zz),(u+.066,.048,zz),(u+v,.36+un(-.14,.12),zz+.081),tint(c1,1.29),4)
    for j in [-1,1]:
        beam((-w,.03,d*j),(w,.03,d*j),.174,0x897857)
        beam((w*j,.03,-d),(w*j,.03,d),.16,0xb09c6c)
    space()

def banner(x,z,h,c):
    beam((x,0,z),(x,h,z),.071,wood,.041)
    beam((x-.27,h-.14,z),(x+1.1,h-.14,z),.059,gold)
    bulb(x,h+.02,z,.121,.22,STRAW,6)
    for i in range(8):
        def point(f,k):return (x+.1+.86*k+.034*f,h-.154-.34*f+.08*sin(f+2*k),z+.134*sin(.84*f+2*k))
        q(point(i,0),point(i,1),point(i+1,1),point(i+1,0),c)
        if i in [0,7]:beam(point(i,0),point(i,1),.036,STRAW)
        if i in [2,4,6]:
            a,b,d=point(i,.5)
            bulb(a,b,d,.183,.194,0xf0c269,5,0,.77)

def roof_corners(y,w,d,h,low=False):
    # Swept, folded ridges with individual tile courses and gilt pottery endcaps.
    for side in range(4):
        def pos(t,f):
            a=w-f*(w-d*.5); b=d*(1-f)
            u,v=[(a*t,b),(a*t,-b),(a,b*t),(-a,b*t)][side]
            x,y0,z=u,y+h*f**1.81+.87*(1-f)**2*abs(t)**5,v
            return (x,y0,z)
        count=24 if side<2 else 14
        for j in range(count):
            t=2*j/count-1
            for i in range(4):
                s=i/4;u=2/count;v=.25
                c=(0xe1a456 if not low else 0x416854) if i else 0x346857
                a,b,e,f=pos(t,s),pos(t+u,s),pos(t+u,s+v),pos(t,s+v)
                if side>=2 and i==3:tri(a,b,e,tint(c,un(.92,1.09)))
                else:q(a,b,e,f,tint(c,un(.92,1.09)))
                if j%2==0:beam(a,f,.052,tint(c,1.27))
                if i==0:
                    beam(a,b,.129,INK)
                    bulb(a[0],a[1]-.007,a[2],.065,.072,gold,5)
            if j==0:
                for t in [-1,1]:
                    for k in range(4):
                        beam(pos(t,k/4),pos(t,(k+1)/4),.16,JASPER)
    beam((-d*.5-.16,y+h,0),(d*.5+.16,y+h,0),.233,JASPER)
    for k in (-1,1):
        beam((k*d*.42,y+h,0),(k*(d*.59+.21),y+h+.47,0),.182,JASPER,.041)
        for side in (-1,1):
            beam((k*w,y+.852,side*d),(k*(w+.36),y+1.21,side*(d+.29)),.137,INK,.034)
            beam((k*w,y+.81,side*d),(k*w,y+.03,side*d),.027,wood)
            bulb(k*w,y+.11,side*d,.155,.25,gold,6)

def pavilion():
    space(1040,40.3,-.112)
    for j,c in enumerate([0x807263,0xa3947a,0xd2c0a2]):
        box(0,j*.29,0,17.6-j*.37,.29,13.4-j*.36,c)
    for j in range(5):box(0,.174*j,8-j*.35,6.25,.174,.38,0xb9ad96)
    for a in [-1,1]:
        for x in (-6,-2,2,6):
            z=a*4.36
            box(x,.87,z,.826,.32,.826,GRANITE)
            beam((x,1.17,z),(x,6,z),.277,MADDER,.214,8)
            for h in (1.25,4.62,5.37):beam((x,h,z),(x,h+.12,z),.294,gold,.294,8)
            for i in range(3):
                box(x,4.93+i*.298,z,1+.41*i,.194,.27,MADDER if i==0 else JASPER)
                box(x,5.05+i*.298,z,.31,.18,1+.39*i,gold if i else MADDER)
            for k in (-1,1):beam((x,4.28,z),(x+1.27*k,5.41,z),.128,MADDER)
            if abs(x)==6:
                beam((x,5.43,z*1.19),(x,4.82,z*1.19),.039,wood)
                bulb(x,4.48,z*1.19,.391,.51,0xcf3c24,8)
                bulb(x,3.91,z*1.19,.091,.21,gold)
        box(0,5.44,a*4.36,14.9,.43,.49,JASPER)
        box(0,5.78,a*4.36,14.99,.117,.512,gold)
        box(6*a,5.44,0,.47,.46,10.97,MADDER)
        for j in range(9):
            box(6*a,1.067,-4+j,.126,.814,.126,MADDER)
        box(6*a,1.74,0,.145,.153,8.7,MADDER)
        for k in range(8):
            box(a*(6.16+k*.22),.881,4.37,.099,.71,.091,MADDER)
    box(0,.878,-3.88,12.18,4.61,.194,MADDER)
    for x in range(-5,6):
        box(x,1.85,-3.73,.912,2.91,.14,0xf4d69f)
        for k in [-.29,0,.29]:box(x+k,1.85,-3.63,.053,2.91,.041,wood)
    for j in range(6):box(0,2.16+j*.45,-3.62,11.8,.058,.046,wood)
    roof_corners(5.9,8.38,6.4,3.38)
    # Three musicians performing on the raised floor.
    for k in [-1,0,1]:person(k*2.3,.87,-1.1,1.09,0x8d3430 if k==0 else 0x354977)
    box(0,1.03,.19,3,.75,.78,MADDER);box(0,1.79,.19,3.32,.085,.94,STRAW)
    for side in (-1,1):
        x=side*3.6
        for k in (-1,1):beam((x+.43*k,.87,0),(x+.57*k,1.55,0),.075,wood)
        beam((x,1.73,-.33),(x,1.73,.33),.61,0x853625,n=10)
        bulb(x,1.73,.34,.534,.526,ivory,10,0,.033)
        person(side*4.81,.87,0,1.03,0x546652)
    # The crowd keeps the stone stairs and a diagonal processional lane clear.
    for j in range(8):
        for i in range(13):
            if i==6 or un(0,1)<.18:continue
            x=(i-6)*1.12+un(-.21,.21)+j*.24
            z=9.18+j*1.12+un(-.16,.16)
            col=pick([0x3d568c,0x404466,0x765668,0x903f43,0x32546b,0x2f5159,0x9f835f,0xb95336])
            person(x,.004,z,un(.82,1.1),col)
    for j in range(4):
        for side in [-1,1]:
            banner(side*(9.8+j*.63),4.1+j*4.27,un(4.59,6.13),pick([MADDER,0xb0742c,0x385a82]))
    for x in (-12.45,12.45):
        for j in range(10):person(x+un(-.6,.6),0,j*1.26+.51,un(.89,1.11))
    space()
    for j in range(6):
        x=1056+j*2.06;z=55.6-j*.81
        person(x,0,z,1.04,0x384363)
        if j in (1,4):
            beam((x+.34,.69,z),(x+.34,3.37,z),.046,wood)
            bulb(x+.34,3.23,z,1.062,.394,STRAW if j==1 else MADDER,10)
            bulb(x+.34,3.71,z,.086,.18,gold)

def gathering():
    pavilion()
    for x,z,c in [(1024,48,0x947a52),(1018,48,0x7b654a),(1012,48,0xa57057),(1057,46,0x9f6152)]:
        kiosk(x,z,c);person(x,0,z+1.79,.97)
    for x in range(1001,1077,4):
        z=banks(x)[1]+2
        if not 1022<x<1057:tree(x,z,un(.76,1.12),x%3==0)
        if 1020<x<1058:
            beam((x,0,z),(x,1.04,z),.13,GRANITE)
            beam((x,.86,z),(x+4,.86,banks(x+4)[1]+2),.114,GRANITE)
            if x%3==0:person(x,.013,z+.67,.945)
    for x,z in [(1023,39),(1017,38),(1022,59),(1031,68),(1054,66),(1061,42),(1054,39),(1075,66)]:
        pine(x,z,un(1.12,1.91))
    for x,z in [(1024,65),(1020,57),(1056,67),(1059,64),(1070,47)]:
        for _ in range(6):
            stone(x+un(-2,2),0,z+un(-3,3),un(1.3,3.61),un(.73,3.8),pick([MOSS,0x747965,0x908e73]))

def causeway():
    # Raised stone carriageway, pierced for both navigation and seasonal floodwater.
    space(1205,-6,atan2(2,1))
    def road(t):return .012+5.62*max(0,1-(abs(t)/44)**1.61)**1.68
    wh=.5*4.62
    def flank(x0,x1):
        for z in [-wh,wh]:
            q((x0,-1.62,z),(x0,road(x0),z),(x1,road(x1),z),(x1,-1.62,z),GRANITE)
    last=-44
    for i in range(-3,4):
        c=i*11.9
        r=[5.46,4.83,4.09,3.07][abs(i)]
        h=[5.9,4.79,3.02,1.53][abs(i)]
        flank(last,c-r)
        last=c+r
        for j in range(16):
            a=pi*j/16;b=pi*(j+1)/16
            def arch(t,delta=0):return c+cos(t)*(r+delta),-1.47+sin(t)*(h+delta)
            x,y=arch(a);u,v=arch(b)
            q((x,y,-wh),(u,v,-wh),(u,v,wh),(x,y,wh),0x796d5b)
            for k in [-1,1]:
                z=k*wh
                q((x,y,z),(x,road(x),z),(u,road(u),z),(u,v,z),GRANITE)
                e,f=arch(a,.48);g,h0=arch(b,.48)
                z=k*(wh+.048)
                q((x,y,z),(u,v,z),(g,h0,z),(e,f,z),tint(0x8e8775,un(.87,1.23)))
    flank(last,44)
    for i in range(88):
        x=i-44;h=road(x);y=road(x+1)
        q((x,h,wh),(x+1,y,wh),(x+1,y,-wh),(x,h,-wh),tint(0xc9bca4,un(.925,1.04)))
        for s in [-1,1]:
            z=(wh-.19)*s
            beam((x,h-.05,z),(x+1,y-.05,z),.22,0x978977)
            for k in [.28,.838]:beam((x,h+k,z),(x+1,y+k,z),.134,0xcabda5)
            if i%2==0:
                box(x,h,z,.277,1.14,.292,0xc3af8d)
                bulb(x,h+1.15,z,.183,.194,ivory,5)
        if i%3==0 and un(0,1)<.63:person(x,h,un(-1.41,1.41),un(.86,1.07))
    space()

def village(x,z,a,n):
    # Stagger roof lines across gable walls, well courts and planted alleys.
    for j in range(n):
        dx=j*8.51
        u=x+dx*cos(a);v=z+dx*sin(a)
        space(u,v,a)
        w=un(5.28,7.19);d=un(4.35,5.57)
        k=2 if j%4==2 else 1
        house(0,0,w,d,k,j%3==1)
        for side in [-1,1]:
            wall=w*.5*side
            box(wall,.11,0,.104,.42,d+.14,0x756f62)
            for i in range(3):
                b=k*2.85+i*.428
                box(wall,b-.02,0,.21,.487,(d+.44)*(1-.35*i),ivory)
                box(wall,b+.389,0,.353,.15,(d+.63)*(1-.35*i),tile)
        box(0,-.07,d*.5+.31,w*.52,.16,.512,GRANITE)
        for i in (-1,1):
            if un(0,1)<.66:
                bulb(w*i*.34,.38,d*.5+.51,.35,.411,pick([0x886546,0x655b44]),6)
                bulb(w*i*.34,.71,d*.5+.51,.23,.044,0x392925)
        if j%2:person(.7,.005,d*.5+1.08,.99)
        space()
        if j and j%2==0:pine(u-4.13*cos(a),v-4.13*sin(a),un(.81,1.31))

def western_terraces():
    # Weathered limestone crown behind the ceremonial pavilions.
    for x,z,r,h in [(981,-62,18.1,13.9),(993,-52,16.5,11.2),(975,-39,12,7.2),
                     (1003,-55,11,9.9),(1014,-48,12.8,8.8),(1009,-42,14.1,6.5)]:
        stone(x,0,z,r,h,pick([0x938e5f,0x8f9762,0x737c55]),.79,14,.24)
    for dx,dz,r,h in [(-6,-1,5.6,12),(-3,3,4.4,16.8),(0,-2,6.6,19.3),(3,2,4.3,15.5),
                      (6,-4,3.81,12),(5,6,4.4,10.8),(11,6,4,7.3),(2,9,5.2,8.1)]:
        stone(1014+dx,3, -46+dz,r,h,pick([0xc4c0af,0xaaa79c,0xbdb5a4]),.9,11,.39)
    for i in range(41):
        x=un(979,1029);z=un(-36,-22)
        stone(x,.012,z,un(1.3,5.16),un(1.1,5.92),pick([0xaaa68e,0x828563,0x88925d,0x9f9a71]),.7,7,.36)
    for i in range(27):
        x=un(967,1028);z=un(-32,-19)
        pine(x,z,un(1,1.82))
    for i in range(11):
        x=1042+i*8.5
        z=banks(x)[0]
        if x<=1113:
            rice(x,z-12,3.84,7,-.267)
            rice(x,z-25,3.84,5.1,-.267)
        if x<=1094:rice(x,z-38,3.84,6.78,-.267)
        if i%2:pine(x,z-3,un(.75,1.1))
    for x,z in [(1039,-60),(1054,-66),(1076,-70),(1094,-68)]:
        stone(x,0,z,un(7,13),un(3.3,7),FAR,.7,12)
    village(967,-20,.217,4)
    village(967,31,.09,6)
    village(969,45,.12,4)
    village(989,60,-.06,3)
    for i in range(21):
        x=un(967,1008)
        z=un(50,73)
        if abs(z-60)>5.36 and z>53:tree(x,z,un(1.05,1.8),i%7==0)
    for x in range(965,997,5):
        person(x,0,banks(x)[1]+2.35,un(.91,1.06));person(x+1.16,0,banks(x)[0]-1.51,.89)
    for i in range(7):
        x=1022+i*8.4
        rice(x,71,3.86,4.63,-.013)

def eastern_shore():
    village(1206,-34.5,.564,5)
    village(1223,-44,.44,6)
    village(1243,-14,.025,4)
    village(1240,34,-.085,5)
    village(1222,48,-.142,7)
    village(1086,60,.158,4)
    for i in range(6):
        z=-69+un(-.93,.94)
        x=1206+i*12.66
        rice(x,z,5.8,6.14,.117)
        rice(x,z+13.16,5.83,5.92,.097)
        rice(x,65,5.57,7.62,-.11)
    for i in range(8):
        x=1121+i*10.14;z=un(65,67)
        rice(x,z,4.58,7.62,-.13)
    for x,z in [(1222,-32),(1201,-39),(1249,-35),(1256,-29),(1240,43),(1218,53),
                (1193,-49),(1081,61),(1107,55),(1118,68),(1208,45),(1204,54),(1273,51)]:
        pine(x,z,un(1.08,1.82))
    for x in range(1236,1277,6):
        z=banks(x)[1]+1.65
        if x%4==0:tree(x,z,un(1.12,1.55),True)
        else:person(x,0,z,un(.9,1.03))
        person(x-1.47,0,z+1.23,.936)
    for x in (1216,1228,1256,1271):
        z=banks(x)[0]
        for i in range(4):
            box(x,-.21-.31*i,z-.49+.73*i,4,.277,.77,GRANITE)
        person(x+1.13,.004,z-2.1,1.04)
    # Bankside fishing platforms with bamboo lift nets and a winch.
    for x,z in [(1254,27),(1110,53),(1172,51)]:
        space(x,z,.044)
        for i in range(16):box(0,-.11,-.48*i,3.36,.191,.466,pick([0x916643,0xb49469,0xa67844]))
        for side in [-1,1]:
            for j in range(3):beam((side*1.48,-1.922,-3.12*j),(side*1.48,.26,-3.12*j),.167,wood)
        person(-.76,.086,-5.55,1.04)
        for j in [-1,1]:
            beam((.6,.05,-5.68+j*.69),(.6,2.07,-5.68),.17,wood)
            beam((.2,.08,-5.7+j*.43),(.2,1.26,-5.7),.112,wood)
        beam((.6,1.07,-2.08),(.6,3.74,-12.72),.112,0xa38b4d,.076)
        beam((.6,3.74,-12.72),(.6,2.81,-12.72),.037,wood)
        def net(i,j):
            a=i/5;b=j/5
            return (.6+2.5*a,-1.06+.495*(a*a+b*b),-12.72+2.5*b)
        for i in range(-5,6):
            for j in range(-5,5):
                beam(net(i,j),net(i,j+1),.014,0x69563c,n=3)
                beam(net(j,i),net(j+1,i),.014,0x69563c,n=3)
        for a in [-5,5]:
            for b in [-5,5]:
                m=(.6+.36*a,2.19,-12.72+.36*b)
                beam((.6,2.81,-12.72),m,.051,0xb39255)
                beam(m,net(a,b),.046,0x8a7348,.026)
        space()

def wetlands():
    # Reed margins wrap the interpolated shore, with bare quays at landings.
    for side in [0,1]:
        for x0 in range(962,1279,3):
            x=min(1276,x0+un(-.5,.5));sign=1 if side==1 else -1
            if (x<1000 or (1198<x and x<1241) or 1020<x<1066 and side==1):continue
            z=banks(x)[side]
            if un(0,1)<.55:
                stone(x,-1.85,z,un(1.7,3.66),un(1.86,2.98),pick([0x93885d,MOSS,0x918675,0x938e70]),un(.48,.91),6)
            if un(0,1)<.25:
                tree(x,z+sign*1.8,un(.78,1.34),True)
            if un(0,1)<.5:
                for _ in range(25):
                    u=x+un(-1.65,1.65);v=banks(u)[side]-sign*un(.2,2.56)
                    h=un(.77,2.07)
                    tri((u-.057,water-.12,v),(u+.085,water-.12,v+.13),
                        (u+un(.02,.58),water+h,v+un(-.14,.52)),pick([0x788249,0x9d9a56,0x597442]),4)
    # Low islets leave an open interval between pavilions and the raised causeway.
    for x,z,r in [(1064,14,8.86),(1073,12,7.63),(1096,-21,7.51),(1102,-25,4.74),(1137,48,6.18),
                  (1159,-52,8.9),(1167,-49,5.34),(1189,33,5.82)]:
        stone(x,-1.87,z,r,2.21,MOSS,.496,12)
        for j in range(4):
            a=x+un(-r*.61,r*.61);b=z+un(-1.07,1.07)
            stone(a,-1.71,b,un(1.34,2.45),un(1.87,2.74),pick([0x96856a,0x827b62,0x85824f]),.78,6)
            if j==0:pine(a,b,un(.62,1.02),-.93)
            else:bulb(a,.48,b,un(.58,1.66),un(.56,1.16),pick([MOSS,0x5d6d4a,0x6d7351]),6,4)
    for x,z,a,l,sail,style in [
        (969,6,.32,9.2,False,0),(978,-4,.18,7,False,1),(988,15,3.04,7.7,False,2),
        (1003,6,-.43,11.48,False,0),(1012,17,.18,6.8,False,2),(1021,1,.35,9.41,True,0),
        (1038,17,-.49,8.6,False,3),(1056,23,.12,6.78,False,1),(1078,-1,.32,7.54,False,2),
        (1081,28,-.05,7.24,False,0),(1107,-12,-.18,8.51,False,2),(1126,26,.46,7.89,False,2),
        (1144,-30,.19,9.61,True,0),(1159,-33,.37,7.12,False,2),(1178,15,2.71,6.63,False,3),
        (1196,28,-.16,6.06,False,2),(1211,-14,.43,8.62,False,3),(1230,8,-.08,7.84,False,0),
        (1247,3,.16,7.82,False,2),(1263,9,-.2,9.21,True,3),(1273,1,2.95,6.3,False,2)]:
        boat(x,z,a,l,sail,style)
    # Egrets above the empty sweep of lake.
    for j in range(13):
        x=1116+1.83*j;y=4.8+un(-1.1,1.4);z=1.1*abs(j-6)+un(-.71,.71)
        bulb(x,y,z,.13,.093,ivory,5,0,2.52)
        beam((x,y,z+.19),(x+.04,y+.13,z+.43),.052,ivory)
        beam((x+.04,y+.13,z+.43),(x+.04,y+.13,z+.62),.033,gold,.009)
        h=un(-.31,.53)
        for k in (-1,1):
            a=(x+k*.41,y+.19,z+.11);b=(x+k*.5,y+.18,z-.21)
            q((x,y,z+.16),(x,y,z-.11),b,a,ivory)
            tri(a,b,(x+k*.899,y+h,z-.13),0xd9d5bc)

def build():
    prev=R.getstate()
    try:
        R.seed(173059)
        space()
        for scene in [gathering,causeway,western_terraces,eastern_shore,wetlands]:
            scene()
    finally:
        space()
        R.setstate(prev)
