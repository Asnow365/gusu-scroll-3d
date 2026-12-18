"""Outer walls, the crowded boat basin and a three-span stone bridge."""
from watercity import *
from ground import banks

def wall(x,z,u,v):
    h=6.2
    count=int(math.ceil(math.hypot(u-x,v-z)/3.4))
    w=math.hypot(u-x,v-z)/count
    space(x,z,atan2(v-z,u-x))
    for k in range(count):
        s=(k+.5)*w
        box(s,-.05,0,w,h,4,pick([0x989489,0x9c9687,0x908978]))
        for j in [-1,1]:
            box(s,6.15,1.87*j,w,.49,.38,0xbdb193)
            box(s,6.63,1.87*j,w,.106,.415,0x606369)
            for l in [-1,1]:
                box(s+w*l*.25,6.73,1.87*j,w*.298,.445,.35,0x988e79)
                box(s+w*l*.25,7.16,1.87*j,w*.32,.12,.395,0x666462)
            if j==1:
                for i in range(7):
                    box(s,.47+i*.775,2.01,w,.026,.026,0x797668)
    space()

def plaque(x,z,y,width):
    for k in [-1,1]:
        for j in [-1,1]:
            beam((x+width*k,0,z+.5*j),(x+width*k,y,z+.5*j),.181,sienna,.149,6)
            box(x+width*k,0,z+.5*j,.58,.61,.5,0xb2a085)
    for i in range(3):box(x,y-.22-i*.33,z,width*2+.9-i*.15,.26,1.08,wood if i%2==0 else sienna)
    roof(x,y+.08,z,width*2+1.89,2.63,.68,True)
    box(x,y-.724,z+.57,2.1,.721,.08,0x342924)
    for j in [-1,0,1]:box(x+j*.57,y-.63,z+.62,.36,.44,.05,gold)
    for j in [-1,1]:bulb(x+j*(width-.4),y-1.38,z,.31,.48,0xcb3921,7)

def gate():
    space(791,-31)
    for k in [-1,1]:
        box(5.12*k,0,0,3.77,6.43,8.2,0x938977)
        for l in [-1,1]:box(5.15*k,0,4.12*l,3.706,.45,.15,0x696251)
    for i in range(24):
        a=i*pi/24;b=a+pi/24
        def arc(t,r):return r*cos(t),1.36+r*sin(t)
        x,y=arc(a,3.25);u,v=arc(b,3.25)
        q((x,y,-4.1),(x,y,4.1),(u,v,4.1),(u,v,-4.1),0x544d41)
        for k in [-1,1]:
            z=k*4.1
            q((x,y,z),(u,v,z),(u,6.43,z),(x,6.43,z),0x968f82)
            j,h=arc(a,3.69);f,g=arc(b,3.69)
            z+=.025*k
            q((x,y,z),(u,v,z),(f,g,z),(j,h,z),pick([0xafa58e,0xb5ab91]))
    box(0,6.43,0,14.87,.4,8.61,0x665548)
    house(0,0,10.82,5.87,1,True,6.83)
    roof(0,9.48,0,14.3,8.09,1.62,True)
    house(0,0,8.76,4.45,1,True,10.58)
    roof(0,13.47,0,11.94,7.82,1.89,True)
    space()
    for i in range(19):person(791+un(-2.4,2.4),0,un(-37,-19))
    for j in [-1,1]:
        for k in range(3):
            x=791+j*4.03;z=-25.2+3.11*k
            beam((x,0,z),(x,5.73,z),.073,wood)
            tri((x,4,z),(x,5.54,z),(x+j*2.7,5.16,z-.47),sienna if k!=1 else 0xcba455)

def docks(x,near):
    side=1 if near else -1
    z=banks(x)[int(near)]
    delta=banks(x+.5)[int(near)]-banks(x-.5)[int(near)]
    space(x,z,atan2(delta,1))
    for i in range(7):
        box(i*.768-2.304,-.077,-1.75*side,.749,.235,4.95,0x845b3e if i%2 else 0x916c50)
    for k in [-1,1]:
        for m in (1,3.86):
            beam((k*2.21,water-.1,-side*m),(k*2.21,.58,-side*m),.20,wood,.16,6)
            for h in (.27,.41):box(k*2.21,h,-side*m,.36,.077,.36,clay)
        person(k*1.38,.158,-1.96*side)
    for j in [-1,0,1]:
        box(.57*j,.156,-1.86*side,.55,.47,1.12,0x9f713b)
        for k in [-1,1]:box(.57*j,.16,-1.86*side+.31*k,.58,.50,.062,wood)
    space()

def build():
    space()
    pts=[(640,-13.5),(712,-32),(784,-31),(798,-31),(859,-31),(914,-44),(919,-68)]
    for k,(a,b) in enumerate(zip(pts,pts[1:])):
        if k!=2:wall(*a,*b)
    for x,z in [(681,-24.1),(854,-31),(913,-44)]:
        house(x,z,7.78,4.61,1,True,6.2)
        roof(x,9.12,z,10.16,7.4,1.61,True)
    gate()
    tower(898,-50,0,7,1.62)
    tower(752,-58,0,5,.941)
    for k in range(2):
        x=643
        while x<957:
            x+=un(7.12,9.01)
            z=-50-11*k+un(-1.3,1.3)
            if min(abs(x-791),abs(x-899),abs(x-752),abs(x-919))<6:continue
            if R.random()<.84:house(x,z,un(6,7.3),un(5.,6.62),pick([1,2,2]))
            else:tree(x,z,un(1.1,1.78))
    for x in range(644,958,8):
        if 784<x<799 or 889<x<925 or 744<x<759:continue
        if x>703:house(x,-39,6.92,5.4,pick([1,1,2]),False)
        else:tree(x,-35,1.1)
    for x in range(696,891,7):
        if 783<x<805 or R.random()<.3:continue
        a,b=banks(x)
        house(x,a-6.43,6.32,4.32,pick([1,1,2]),True)
    for i in range(2):
        for x in range(645,960,8):
            if 923<x<938 or 783<x<799:continue
            z=banks(x)[1]+9.3+9*i
            if R.random()<.86:house(x,z,7.48,5.84,pick([1,1,2]),not i)
            else:tree(x,z,un(1.1,1.53))
    for x in range(645,955,6):
        z=banks(x)[1]+29
        if R.random()<.57:house(x,z,5.47,5.12,1)
        else:tree(x,z,1.21)
    for x in [655,677,702,712,741,753,775,817,852,871,886,904,920,949]:
        tree(x,banks(x)[0]-2,un(.73,1.3),True)
    for x in [653,666,681,707,739,756,786,809,823,861,897,913,939,955]:
        tree(x,banks(x)[1]+2.16,un(.84,1.32),True)
    for x in [659,710,748,787,827,834,841,874,903,916,942]:
        kiosk(x,banks(x)[1]+4.22,pick([0xad684e,0x70807d,0xb8a287,0xceac79]))
    for x in [675,726,791,806,823,856,897,910]:
        docks(x,False)
    for x in [693,714,771,791,848,887,915,949]:
        docks(x,True)
    plaque(791,23.8,5.52,3.88)
    plaque(743,-21,4.7,2.43)
    for j in range(146):
        x=un(642,958)
        if 926<x<934:continue
        a,b=banks(x)
        z=un(a-3.19,a-.8) if j%2 else un(b+.77,b+2.78)
        person(x,0,z,un(.88,1.067))
    # Three bridge openings, extended stone landings on the wider bank.
    x=934; a,b=banks(x);c=(a+b)/2
    space(x,c,pi/2)
    bridge()
    for j in [-1,1]:
        box(j*22.28,-1.74,0,7.91,1.76,5.59,0xb8aa92)
        for i in range(7):
            box(j*(18.9+i*1.037),0,0,.981,.12,5.55,0xccc0a7)
            for k in [-1,1]:box(j*(18.9+i*1.037),.11,k*2.67,1.014,.58,.19,0xada085)
    space()
    for x in (648,673,699,716,729,760,781,807,845,861,883,927,950):
        a,b=banks(x)
        for k in range(4):
            tree(x+un(-2,2),un(-65,-57),un(1.09,1.85))
        for k in range(3):
            tree(x+un(-2,2),b+un(32,37),un(1.08,1.46))
    # Porters, pennants and mooring bollards break up the quay frontage.
    for x in (676,695,724,749,781,802,832,857,878,890,907,919,947):
        a,b=banks(x)
        z=a-1.15;h=un(4.2,7.1)
        beam((x,0,z),(x,h,z),.092,wood,.058)
        tri((x,h-.8,z),(x,h-.05,z),(x-2.26,h-.44,z-.23),0xa24833)
        for j in [-1,1]:
            box(x+2,.05,z+.38*j,.93,.66,.71,0x9b6e46)
            box(x+2,.71,z+.38*j,.98,.057,.75,0x63402b)
            person(x+3.3,.004,z+j*.48,un(.79,.97))
    for i in range(4):
        x=643+1.7*i
        while x<953:
            x+=un(12.96,17.4)
            if abs(x-934)<11 or x>954:continue
            a,b=banks(x)
            z=a+6.4+(b-a-12.8)*i/3+un(-.61,.61)
            length=un(6.7,11.61)
            angle=atan2(banks(x+1)[0]-a,1)*.75+un(-.204,.225)
            sail=R.random()<.19
            boat(x,z,angle+(pi if i%2 and not sail else 0),length if not sail else max(length,10.38),sail,pick([0,0,3]) if sail else pick([0,0,1,2,3]))
    for x in (882,895,908,920):
        boat(x,-.32,un(-.31,-.19),un(6.76,9.15),False,2)
    space()
