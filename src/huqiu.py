"""The western end of the scroll. Tiger Hill, its procession and Shantang Street."""
from watercity import *
from ground import banks

stone=0xb8af99
brick=0x847969
lacquer=0x963e29
spruce=[0x425c4f,0x3b574e,0x47665b,0x596b4b,0x576851]
foliage=[0x81905d,0x5f8059,0x8a934a,0x49614a,0x58705c,0x798558,0xaa9051]
silk=[0xc25130,0xca8d52,0x864c43,0xa43021,0xdbba73,0x445d6d]


def grove(x,z,s=1,base=0,pine=False,pink=False):
    color=pick(spruce if pine else [0xdfa290,0xeebcb1,0xcf8870] if pink else foliage)
    dx,dz=un(-.7,.7)*s,un(-.4,.4)*s
    bark=pick([0x4b392d,0x4a3d36,0x604737])
    mid=(x+.49*dx,base+2.57*s,z+dz*.47)
    top=(x+dx,base+5.56*s,z+dz)
    beam((x,base-.14,z),mid,.221*s,bark,.174*s)
    beam(mid,top,.175*s,bark,.078*s)
    n=6 if pine else 4
    for i in range(n):
        a=i*2.4+dx
        rr=un(1.4,2.1)*s*(1-i/n)
        b=top[0]+rr*cos(a);c=top[2]+rr*sin(a);h=base+(3.1+2.45*i/n)*s
        beam(mid if i<n//2 else top,(b,h,c),.116*s,bark,.033*s,3)
        bulb(b,h,c,un(1.,1.73)*s,(.61 if pine else 1.54)*s,tint(color,un(.83,1.14)),5,4)
    bulb(top[0],top[1],top[2],1.2*s,(.62 if pine else 1.34)*s,tint(color,1.12),6,4)


def pagoda(x,z,y):
    # Seven octagonal floors. The masonry leans but the plinth remains level.
    def v(j,h,r):
        a=(j+.5)*pi/4
        return (x+r*cos(a)+.048*h,y+h,z+r*sin(a)-.015*h)
    def face(j,a,b,r,s,col):
        q(v(j,a,r),v(j+1,a,r),v(j+1,b,s),v(j,b,s),col)
    for j in range(8):
        face(j,-1,.19,5.51,5.51,brick)
        face(j,.19,.34,5.51,5.45,stone)
        face(j,.34,.44,5.45,4.25,0xd6c6ac)
    h=.44
    for k in range(7):
        r=4.32-.318*k
        ceiling=h+3.05-k*.127
        e=ceiling+1.35
        for j in range(8):
            face(j,h,ceiling,r,r-.084,tint(0xceb8a2,un(.84,1.02)))
            def at(t,lift,out=.1):
                a=v(j,h+lift,r+out-.024*lift)
                b=v(j+1,h+lift,r+out-.024*lift)
                return tuple(s+(d-s)*t for s,d in zip(a,b))
            top=(ceiling-h)*.755
            for u in (.05,.218,.782,.95):
                beam(at(u,0),at(u,ceiling-h),.103,lacquer,.083)
            for u,g in [(0.,.28),(.105,.26),(.196,.18),(.241,.018)]:
                outer=top*(.73+u)
                if u:
                    q(a,b,at(.5+g,outer),at(.5-g,outer),0x43332c)
                else:
                    q(at(.22,.14),at(.78,.14),at(.78,outer),at(.22,outer),0x43332c)
                a,b=at(.5-g,outer),at(.5+g,outer)
            beam(at(.12,top+.08),at(.88,top+.08),.091,wood)
            for t in [.35,.49,.63]:beam(at(t,.11,.12),at(t,top,.12),.05,0x986751)
            face(j,ceiling-.195,ceiling,r,r+.36,wood)
            face(j,ceiling,ceiling+.125,r+.36,r+.62,0xcc895d)
            for f in [.0,.5]:
                def roofpt(t,u):
                    rad=r+1.24-(1.68 if k<6 else 2.92)*u
                    height=ceiling+.29+.27*(2*t-1)**4*(1-u)+1.06*u*u
                    A=v(j,height,rad);B=v(j+1,height,rad)
                    return tuple(a+t*(b-a) for a,b in zip(A,B))
                for g in [0.,.5]:
                    q(roofpt(f,g),roofpt(f+.5,g),roofpt(f+.5,g+.5),roofpt(f,g+.5),tile if g==0 else 0x566170)
                    if f==0:beam(roofpt(f,g),roofpt(f,g+.5),.06,0x8a897b)
                beam(roofpt(f,0),roofpt(f+.5,0),.128,0x743524)
                beam(at(f+.18,ceiling-h),roofpt(f+.18,0),.09,0x815037)
            p=roofpt(0,0)
            bulb(p[0],p[1]-.14,p[2],.093,.17,0xad8345,5)
        h=e-.079
    beam(v(0,h-.25,0),v(0,h+2.12,0),.55,0x5f4734,.046,8)
    for j in range(6):
        bulb(*v(0,h+.25*j,0),.54-j*.066,.12,gold,8)


def hall(x,y,z,w,d,twin=False,open_hall=False):
    # Red lacquer framing and turned hips, used on both temple and theatre.
    box(x,y-.85,z,w+.76,1.31,d+.6,brick)
    box(x,y+.37,z,w+.89,.16,d+.8,stone)
    if not open_hall:box(x,y+.52,z,w-.36,3.75,d-.67,0xe4cdb1)
    for side in (-1,1):
        zz=z+side*d*.5
        box(x,y+3.92,zz,w+.37,.54,.31,wood)
        for j in range(6):
            u=x+w*(j/5-.5)
            beam((u,y+.41,zz),(u,y+4.37,zz),.197,lacquer,.179,6)
            box(u,y+3.71,zz,.66,.39,.42,0x873b26)
            if j<5 and not open_hall:
                u+=w*.1
                box(u,y+.53,zz,w*.173,2.93,.093,0x5a3528)
                for t in (-.05,0,.05):beam((u+w*t,y+1.47,zz+side*.07),(u+w*t,y+3.36,zz+side*.07),.054,0xbe9065)
        box(x,y+3.54,zz+.26*side,3.3,.883,.23,0x243538)
        for i in [-1,0,1]:
            box(x+.766*i,y+3.74,zz+.392*side,.399,.401,.038,gold)
        for t in [-.4,-.2,.2,.4]:
            beam((x+t*w,y+4.2,zz),(x+t*w,y+3.27,zz+.68*side),.043,wood)
            bulb(x+t*w,y+3.04,zz+.68*side,.336,.494,0xc33e21,7)
    roof(x,y+4.33,z,w+2.65,d+2.81,2.46,True)
    if twin:
        box(x,y+5.7,z,w*.74,1.49,d*.74,0xab5333)
        box(x,y+6.47,z,w*.75,.46,d*.77,wood)
        roof(x,y+7.15,z,w+.72,d+.96,2.65,True)
    for j in range(3):
        box(x,.164*j+y,z+d*.5+1.13-j*.305,w*.35,.174,.338,stone)


def summit():
    def height(x,z):
        rad=sqrt(((x-36)/31)**2+((z+49)/25)**2)
        wave=.82*sin(x*.44+.231*z)+.45*cos(z*.389)+.38*sin(.533*x-.36*z)
        return max(-.54,min(15.7,(1.024-rad)*23+wave))
    for x in range(2,70,2):
        for z in range(-76,-20,2):
            a,b,c,d=[(u,height(u,v),v) for u,v in [(x,z),(x+2,z),(x+2,z+2),(x,z+2)]]
            if max(p[1] for p in [a,b,c,d])<=0:continue
            col=pick([0x7b845b,0x817e5e,0x908969,0x838962,0x878561])
            q(a,b,c,d,col)
    pagoda(36,-49,15.72)
    for x,y,z,w,d in [(19,8.5,-46,10,5),(36,12.9,-39.2,14,5.4),(52,9.1,-51,11,6),(45,3.55,-29,10,4)]:
        box(x,0,z,w+.67,y,d+.6,0x90836f)
        hall(x,y,z,w,d)
    for i in range(160):
        x=un(6,69);z=un(-72,-24);y=max(0,height(x,z))
        if (x-36)**2+(z+49)**2<35 or (abs(x-36)<3.5 and z>-38):continue
        if any(abs(x-u)<a and abs(z-v)<b for u,v,a,b in [(19,-46,6,4),(36,-39,8,4),(52,-51,6,4),(45,-29,6,3.7)]):continue
        if i%3:
            grove(x-4 if (62<x<69 and -40<z<-25) else 17.13 if (19<x<31 and z>-30) else x,z,un(.67,1.32),y-.64,i%4!=0)
        else:
            bulb(x,y,z,un(.89,2.37),un(.84,3.7),pick([0x7a7561,0x9a927c,0xa7a495,0x69645b]),6)
    for i in range(48):
        # Stone flights running from the waterside gate to the main temple.
        z=-21.03-i*.313
        h=(i+1)*13.08/48
        box(36,0,z,4.16,h,.334,0xbdb59c)
        if i%4==0:
            for x in (34,38):
                box(x,h,z,.223,.86,.223,stone)
                beam((x,h+.85,z),(x,h+1.94,z-1.252),.112,stone)
            person(un(35,37),h,z,un(.84,1.02))


def moon_bridge(x,angle,rise,radius):
    # One central opening with a voussoir ring, lantern pillars and cutwater revetments.
    a,b=banks(x);d=(b-a)/2;half=(d+2.4)/cos(angle)
    space(x,(a+b)*.5,pi*.5+angle)
    hue=0xafa48f
    def level(t):
        return rise*(1-(abs(t)/half)**1.73)
    def arch(t,thick):
        return (radius+thick)*cos(t),-1.87+(rise+.91+thick)*sin(t)
    for i in range(36):
        t=i*pi/36;u=t+pi/36
        p,r=arch(t,0);v,s=arch(u,0)
        q((p,r,-2.15),(p,r,2.15),(v,s,2.15),(v,s,-2.15),0x73695c)
        for sign in (-1,1):
            z=sign*2.15
            P,R=arch(t,.52);V,S=arch(u,.52)
            q((p,r,z),(v,s,z),(V,S,z),(P,R,z),tint(0x8c8272,un(.92,1.16)))
            q((P,R,z),(V,S,z),(V,level(V),z),(P,level(P),z),hue)
    for s in (-1,1):
        for n in range(8):
            t=s*(radius+.52+(half-radius-.52)*n/8)
            u=t+s*(half-radius-.52)/8
            for sign in (-1,1):
                z=2.15*sign
                q((t,-1.87,z),(u,-1.87,z),(u,level(u),z),(t,level(t),z),hue)
        for j in range(24):
            u=s*half*j/24;v=u+s*half/24
            h=level(u);h2=level(v)
            q((u,h,-2.15),(u,h,2.15),(v,h,2.15),(v,h,-2.15),0xcfc7ac)
            for sign in (-1,1):
                z=sign*2.02
                q((u,h,z),(u,h+.54,z),(v,h2+.54,z),(v,h2,z),0xb9af9b)
                beam((u,h+.62,z),(v,h2+.62,z),.147,stone)
                if j%3==0 and (j or s==1):
                    box(u,h,z,.278,.994,.278,0xcfc2a9)
                    bulb(u,h+.99,z,.195,.188,0xd2c6b5,6)
            if j in [1,4,7,12,16,21]:
                person(u,h,un(-1.51,1.51),un(.81,1.04))
            if j in [8,18]:
                z=2.04*s
                beam((u,h,z),(u,h+3.65,z),.081,wood)
                beam((u,h+3.51,z),(u,h+3.51,z+s*.92),.071,wood)
                bulb(u,h+2.97,z+s*.79,.37,.53,0xc54a27,7)
    space()


def facade(x,z,w,d,floors,front=False,angle=0):
    # Full volumes with open dark bays and spandrels. The window frames use
    # narrow coloured faces in front of the wall to keep the polygon count low.
    space(x,z,angle)
    h=floors*2.94
    plaster=pick([0xf5e7cb,0xf0e2c8,0xe9dbc0,0xdfceb1,0xe6ded0])
    panel=pick([0x73422d,0x5e4031,0x593a27,0x753d25,0x70523d])
    shade=pick([0x4d5860,0x454f58,0x656762,0x555f68,0x5e6065])
    box(0,0,0,w,h,d,plaster)
    rise=un(1.,1.72)
    for side in [-1,1]:
        def pt(u,t):
            return (u*(w*.5+.28),h+rise*(1-t)**1.54+.24*abs(u)**5*(t+.62),side*(d*.5+.57)*t)
        for i in range(4):
            u=i*.5-1
            for j in range(3):
                t=j/3;v=(j+1)/3
                q(pt(u,t),pt(u+.5,t),pt(u+.5,v),pt(u,v),tint(shade,1.16-j*.07))
            beam(pt(u,1),pt(u+.5,1),.093,0x2b3539)
        if front:
            for i in range(1,14):
                u=i/7-1
                for j in range(3):
                    a,b=pt(u,j/3),pt(u,(j+1)/3)
                    q(a,b,(b[0]+.034,b[1]+.03,b[2]),(a[0]+.034,a[1]+.03,a[2]),0x85867d)
        xx=w*.5*side
        tri((xx,h,-d*.5),(xx,h,d*.5),(xx,h+rise,0),plaster)
        box(xx,.09,0,.119,.48,d-.05,0x918b7c)
        if floors>1:
            for zz in [-.22*d,.22*d]:
                box(xx,h-1.85,zz,.107,.71,.52,0x58443a)
        zz=side*(d*.5+.033)
        def rect(u,l,sx,sy,col,dep=0):
            v=zz+dep*side
            q((u-sx/2,l,v),(u+sx/2,l,v),(u+sx/2,l+sy,v),(u-sx/2,l+sy,v),col)
        for j in range(floors):
            y=j*2.94
            rect(0,y+.1,w,.28,panel)
            rect(0,y+2.51,w,.327,panel)
            for k in range(3):
                u=(k-1)*w/3
                rect(u,y+(.72 if j else .4),w*.274,(1.62 if j else 1.96),0x44372d)
                if j:
                    rect(u,y+.75,w*.239,1.48,0xa99170,.024)
                for v in [-.09,0,.09]:
                    rect(u+v*w,y+.42,.061,1.96,panel,.049)
                rect(u,y+2.07,w*.282,.093,panel,.051)
            for k in [-.49,-.166,.166,.49]:
                rect(k*w,y+.18,.16,2.34,panel,.059)
            if j and front:box(0,y-.155,zz+.192*side,w+.12,.215,.847,0x444846)
        if front:
            box(0,h-.869,zz+.25*side,w*.445,.7,.168,0x403226)
            for j in [-1,0,1]:rect(j*w*.136,h-.752,.346,.395,0xc6a263,.345)
            for u in [-.39*w,.39*w]:
                beam((u,h,zz+.362*side),(u,h-.659,zz+.362*side),.028,wood)
                bulb(u,h-.976,zz+.362*side,.257,.372,0xb23c22,6)
    beam((-w*.5-.44,h+rise+.076,0),(w*.5+.44,h+rise+.076,0),.113,tile)
    space()


def frontage(x,z,w,yaw=0):
    space(x,z,yaw)
    box(0,.015,0,w,2.48,.46,ivory)
    box(0,.012,0,w,.592,.55,0x857c6e)
    box(0,2.41,0,w+.3,.14,.797,tile)
    for s in [-1,1]:
        beam((-w*.5,2.58,s*.32),(w*.5,2.58,s*.32),.126,0x595d61)
    n=int(w/4)
    for j in range(n):
        x1=-w/2+w*(j+.5)/n
        bulb(x1,1.59,.234,.623,.619,0x58514b,8,0,.067)
        for d in (-.271,0,.271):beam((x1+d,1.144,.286),(x1+d,2.026,.286),.039,clay)
    space()


def lantern_path(x,z,u,v,drop=.76):
    for i in [0,1]:
        p=x+i*(u-x);r=z+i*(v-z)
        beam((p,0,r),(p,4.92,r),.109,wood,.065)
    for j in range(10):
        def get(a):return (x+a*(u-x),4.78-drop*sin(a*pi),z+a*(v-z))
        a=j/10;b=a+.1
        beam(get(a),get(b),.032,0x654030)
        if j%2:
            p,h,r=get(a)
            beam((p,h,r),(p,h-.88,r),.038,gold)
            bulb(p,h-.456,r,.279,.363,0xc4441d,7)
            bulb(p,h-.778,r,.119,.073,gold,5)


def processing_gate(x,z):
    space(x,z)
    for u in (-6.31,-3.0,3.0,6.31):
        h=6.66 if abs(u)==3 else 5.15
        box(u,0,0,.749,.94,.75,0x8f8371)
        beam((u,.73,0),(u,h,0),.299,0x8b3122,.241,7)
        for sign in [-1,1]:beam((u,1.6,0),(u,.12,sign*1.411),.17,stone)
    for i in [-1,0,1]:
        y=6.3 if i==0 else 4.89
        u=i*4.65
        span=6.12 if i==0 else 3.42
        for f in [0.,1.33]:box(u,y-f,0,span,.39,.463,lacquer)
        box(u,y-1.02,0,span*.795,.961,.335,0x385257)
        for j in [-1,0,1]:box(u+j*span*.216,y-.831,.181,.36,.54,.047,gold)
        roof(u,y+.37,0,span+1.17,2.6,.944,False)
        for side in (-1,1):
            bulb(u+side*span*.337,y-1.78,.57,.322,.47,0xc04528,6)
    space()


def slopes():
    # Clouds of evergreens around the ridge. Farm plots in the nearer flatland.
    for j in range(38):
        x=un(76,308);z=un(-73,-62)
        bulb(x,-.25,z,un(4.13,8.),un(2.,6.),pick([0x728257,0x6e7957,0x87885d]),8,4,.705)
    for j in range(62):
        x=un(74,312);z=un(-74,-65 if x>278 else -61)
        grove(x,z,un(.72,1.73),0,j%3!=1)
    for j in range(24):
        x=un(12,66);z=un(22,63)
        bulb(x,.056,z,un(.65,2.31),un(.415,1.12),pick(foliage),6,4)
        if j%4==1:grove(x,z,un(.73,1.34),0,True)
    for x in [34,84,138,207]:
        if x==34:continue
        for j in range(3):
            for i in range(3):
                x0=x+9.2*i-2.1*j;z0=51.5+j*7.7
                c=pick([0xa9a269,0x858855,0x859554,0xb79a5f,0x939754,0xbca766])
                q((x0,.045,z0),(x0+8.67,.045,z0),(x0+6.75,.045,z0+7.19),(x0-1.92,.045,z0+7.19),c)
                for k in range(8):
                    u=x0+.663+k*1.06
                    q((u,.081,z0+.17),(u+.42,.081,z0+.17),(u-1.5,.081,z0+7.1),(u-1.92,.081,z0+7.1),tint(c,.82))
        for j in range(9):
            grove(x+un(-4,23),un(73,75),un(.58,1.31))


def colony():
    # Gentle street bends impart the change of perspective seen in the handscroll.
    for x,z,yaw in [(76,-41,-.19),(169,-42,.091),(235,-43,-.15),(283,-48,.063),(303,-48,.046),
                    (105,36,-.139),(134,36,.21),(179,39,-.153),(218,37,.174)]:
        for j in [-1,1]:
            for i in [-1,0,1]:
                u=x+i*6.79+j*5*sin(yaw);v=z+j*5+i*6.79*sin(yaw)
                if R.random()<.782:
                    facade(u,v,un(5.71,6.34),un(4.14,6.19),pick([1,1,2]),False,yaw)
                else:grove(u,v,un(.71,1.66),0,False,R.random()<.33)
        frontage(x+cos(yaw)*.33,z+9.3,17.52,yaw)
    for x,z in [(103,-49),(124,-50),(196,-40),(261,-50),(69,39),(157,44),(192,34),(251,47)]:
        for i in range(11):
            a=un(0,pi*2);r=un(1.31,10.3)
            grove(x+cos(a)*r,z+sin(a)*r,un(.82,1.72),0,i%4==0,i%6==3)


def lantern_barge(x,z,a,show=False):
    # Broad covered cabin boat, with a second lantern roof on the procession boat.
    start=len(allFaces)
    space(x,z,a)
    u=14.9 if show else 13.41
    def pt(t,s):
        return (t*u*.5,water+1.04+.52*t**6,s*1.83*(1-.92*t**6))
    for j in range(12):
        t=j/6-1;t2=t+1/6
        q(pt(t,-1),pt(t,1),pt(t2,1),pt(t2,-1),0x936347)
        for k in (-1,1):
            A,B=pt(t,k),pt(t2,k)
            q(A,B,(B[0]*.88,water-.33,B[2]*.79),(A[0]*.88,water-.33,A[2]*.79),0x62351f)
            beam(A,B,.112,wood)
            beam((A[0],A[1]+.47,A[2]),(B[0],B[1]+.47,B[2]),.083,lacquer)
            beam(A,(A[0],A[1]+.47,A[2]),.058,wood)
    box(0,-.276,0,8.79,.19,3.26,wood)
    for k in [-1,1]:
        for i in range(-2,3):
            u1=i*2.04
            beam((u1,-.12,k*1.51),(u1,2.61,k*1.51),.088,lacquer)
            if i<2:
                box(u1+1.02,.1,k*1.51,1.95,.397,.056,0x9c6442)
                if show:bulb(u1+1.02,2.14,k*1.63,.243,.351,sienna,6)
                person(u1+1.02,-.09,.87*k,un(.73,.97),pick(silk))
        person(k*5.36,-.14,.38*k,.96)
        beam((k*4.92,1.03,k*.04),(k*5.96,-1.68,k*3.14),.069,wood)
    roof(0,2.5,0,10.,4.,1.36,False)
    if show:
        box(0,3.02,0,6.56,1.16,2.79,0x7c3926)
        roof(0,4.03,0,7.25,3.15,1.27,False)
        for k in [-1,1]:
            beam((5.54*k,-.24,0),(5.54*k,5.31,0),.061,wood)
            tri((5.54*k,5.17,0),(7.43*k,4.64,.073),(5.54*k,4.33,0),0xd24723)
    vessels.append((start,len(allFaces),x,z,a))
    space()


def river():
    for x,z,a,show in [(48,-9,.11,False),(85,3,.04,False),(141,-3,-.04,True),(254,-1,.04,True),(291,8,-.14,False)]:
        lantern_barge(x,z,a,show)
    for x,z,length,style in [(17,3,10,0),(23,-14,11,0),(39,3,7,2),(50,9,8,1),(78,-4,9,3),(94,-4,8,2),
          (102,5,11,3),(113,-3,9,2),(121,7,12,1),(138,7,9,0),(152,4,7,3),(165,-4,11,1),(167,7,12,3),
          (180,3,7,2),(190,-4,11,3),(198,7,9,1),(226,7,7,2),(235,-1,10,3),(242,10,11,0),
          (265,10,12,1),(273,-1,9,2),(289,-6,8,0),(305,2,11,3),(312,-6,7,2)]:
        sail=x in (17,102,167,305)
        boat(x,z,un(-.156,.16)+(pi if not sail and R.random()<.44 else 0),length,sail,style)
    for x in [29,53,95,110,153,184,233,260,294]:
        z=banks(x)[0]
        for j in range(5):
            box(x,-.35-.279*j,z+.516*j,4.21,.379,.556,0xbcb39f)
        for side in [-1,1]:
            u=x+2.25*side
            beam((u,water,z+1.76),(u,.5,z+1.76),.158,wood,.17,6)
            bulb(u,.57,z+1.76,.17,.107,stone,6)
    for x in [12,69,85,116,165,196,224,271,307]:
        z=banks(x)[0]
        for i in range(4):
            u=x+1.07*i
            box(u,-.21,z+.936,1.04,.2,3.5,0x88644e)
        for u in (x-.375,x+3.535):
            for v in (z+.48,z+2.43):beam((u,water-.2,v),(u,.31,v),.107,0x583d2a)
        person(x+.217,-.012,z+1.83,.926)
        for i in range(3):
            box(x+1.38+i*.643,0,z+1.67,.597,un(.59,.86),.894,pick([0xb39058,0x735637,0x674c39]))
    # The near bank becomes marsh and reed islets at the closing inscription.
    for x,z,r in [(9,13,5.1),(17,20,4.66),(25,17,3.6),(34,15,4.26),(44,19,4.5),(2.9,23,2.6)]:
        bulb(x,water-.196,z,r,1.32,0x758556,9,4,.645)
        for i in range(9):
            u=x+un(-.64,.64)*r;v=z+un(-.364,.364)*r
            bulb(u,water+.588,v,.93,un(.66,1.53),pick(spruce),6,4)
            for _ in range(3):
                u+=un(-.4,.4)
                tri((u,water,v),(u+.109,water,v),(u+un(-.64,.64),un(-.13,.86),v+.26),pick(foliage),4)


def procession():
    hall(136,0,-31.2,16.,8.,True,True)
    for x in (118,154):
        hall(x,0,-31.2,10.3,6.77)
        frontage(x,-23,9.72)
    for i in [-1,0,1]:
        person(136+i*2.42,.531,-28.81,1.113,[0xc1411d,0xd8ba70,0xb3412b][i])
    processing_gate(136,-15.)
    for s in [-1,1]:
        lantern_path(136+6.52*s,-24.1,136+15.21*s,-14.39)
        for j in range(4):
            u=136+s*(7.72+j*2.134);v=-22.61+j*2.341
            h=un(3.4,5.5)
            beam((u,0,v),(u,h,v),.089,wood)
            tri((u,h,v),(u,h-1.11,v),(u+1.84*s,h-.482,v+.413),pick(silk[:3]))
            person(u-.391*s,0,v+.17,.932,pick(silk))
    for i in range(10):
        for j in range(6):
            if R.random()<.26:continue
            person(129.7+i*1.441+un(-.34,.34),.025,-24.63+j*1.216+un(-.18,.181),un(.81,1.086))
    for i in [-1,1]:
        for j in range(3):
            x=136+i*(10.44+j*4.07)
            kiosk(x,-12.5,pick(silk))
    # Sedan beneath a silk canopy.
    box(136,.658,-21.1,1.65,.195,2.31,wood)
    for i in [-1,1]:
        beam((136+i*.71,.83,-23.22),(136+i*.71,.83,-19.01),.099,wood)
        for j in [-1,1]:
            beam((136+i*.71,.81,-21.1+j*1.025),(136+i*.71,2.77,-21.1+j*1.025),.06,lacquer)
    box(136,1.046,-21.1,1.36,1.56,1.964,0xab3825)
    bulb(136,2.77,-21.1,1.57,.633,0xd9aa40,8,0,1.09)
    bulb(136,3.35,-21.1,.17,.239,gold,6)


def streets():
    # Temple entrance and riverfront on the northern bank.
    for x,z,w in [(12,-25,14),(31.5,-24.,5),(48,-21,14)]:
        frontage(x,z,w)
    hall(24,1.58,-25.4,8.9,4.5,False,False)
    box(24,0,-25.4,9.45,1.61,5.02,brick)
    for j in range(7):box(24,.231*j,-20.17-.32*j,3.61,.236,.342,stone)
    for x in [12,16,30,41,62,67]:
        grove(x,banks(x)[0]-3.,un(.79,1.37),0,True)
    for a,b in [(69,110),(162,205),(225,317)]:
        x=a
        while x<b-5.3:
            w=un(5.4,8.28);c=x+w/2
            if c+w/2>b-.22:w=b-x-.26;c=x+w/2
            z=banks(c)[0]
            angle=atan2(banks(c+2)[0]-banks(c-2)[0],4)
            facade(c,z-un(7.93,8.57),w,un(5.38,6.27),pick([1,1,2,2]),True,angle)
            x+=w+un(.72,1.33)
            if R.random()<.21 and x<b-3:
                grove(x+1.28,z-6.72,un(.91,1.47))
                x+=3.62
    for x in [71,79,89,99,104,114,122,154,158,164,178,192,205,227,239,266,281,298,307]:
        tree(x,banks(x)[0]-1.06,un(.95,1.53),x%2==1)
    for a,b in [(43,58),(70,131),(143,205),(223,315)]:
        for i in range(int((b-a)*.365)):
            x=a+i*2.69
            p=un(1.48,3.73)
            if 115<x<155:p+=3.26
            if x<55:p=.83
            person(x,0,banks(x)[0]-p,un(.792,1.09))
    # Quieter, nearer courtyards alternating with riverside orchards.
    for a,b in [(86,125),(136,152),(164,188),(235,269)]:
        for x in range(a,b,8):
            z=banks(x)[1]
            if x%3==0:
                tree(x,z+1.82,un(1.02,1.58),True)
                continue
            facade(x,z+un(6.35,7.12),6.35,5.06,1,x%4==0,un(-.07,.065))
            for i in [-1,1]:person(x+i*.927,0,z+un(1.25,2.68),un(.74,1.055))
    for x in [51,58,68,75,81,108,111,127,152,156,159,189,199,203,220,222,247,266,313,314]:
        grove(x,banks(x)[1]+un(1.,3.22),un(1.11,1.61),0,x%4==0,x%6==3)
    # The right edge joins Changmen. A diagonal row of waterfront shops leads
    # down from the upper quay to the bottom edge of the paper.
    for side in [-1,1]:
        for j in range(7):
            z=23.51+j*7.63
            x=304.-.469*z
            if j==4 and side==-1:continue
            facade(x+side*11.12,z,7.49,6.66,pick([1,2,2]),True,2.01)
            if j%2==0:
                tree(x+side*5.984,z+1.3,un(.83,1.14))
            else:
                kiosk(x+side*5.62,z,pick(silk))
    for j in range(31):
        z=16.+j*1.91
        x=304.-.469*z
        for side in [-1,1]:
            person(x+side*un(.64,3.72),.02,z+un(-.4,.51),un(.84,1.11))
    for j in range(4):
        z=24+j*13.4
        x=304.-.469*z
        lantern_path(x-6.32,z-2.76,x+6.32,z+2.76)
    for j in range(5):
        x=311.41-j*.95;z=42+j*6.94
        facade(x,z,6.116,6.783,pick([1,2]),False,1.74)


def finishing():
    # A fine band of small courtyard houses seen under the distant trees.
    for i in range(30):
        x=73.6+i*8.16
        z=(-61.46 if x>278 else -56.76)-1.26*cos(i*.79)
        if 98<x<136 or 249<x<271:
            continue
        if i%5==0:
            grove(x,z,1.33,0,True)
        else:
            facade(x,z,un(6.17,7.38),5.4,pick([1,2]),False,un(-.08,.08))
    for u,v,x,z in [(84.7,4,.022,-25.55),(242,5,.024,-26.5),(284,4,-.03,-27.77)]:
        for i in range(v):
            facade(u+7.86*i,z+7.86*x*i,7.08,5.77,pick([1,1,2]),False,x)
    for x in [64,76,119,129,171,182,194,201,245,253]:
        facade(x,un(55,61),5.85,4.72,1,False,un(-.17,.18))
        for k in range(4):grove(x+un(-2.86,2.86),un(67,73),un(.72,1.24),0,k==1)
    # Sandstone flags on the two riverside promenades.
    for i in range(67,319,2):
        if abs(i-212)<5:continue
        a,b=banks(i);c,d=banks(i+2)
        for j in range(4):
            f=.54+.919*j
            for v,w_,s in [(a,c,-1),(b,d,1)]:
                if s==1 and i<82:continue
                y=.027
                q((i,y,v+f*s),(i+1.965,y,w_+f*s),(i+1.965,y,w_+(f+.888)*s),(i,y,v+(f+.888)*s),pick([0xc8bb9f,0xbfb294,0xc6b799,0xbcaf96]))
    # Shop banners, cut cloth fringe, and the strokes of 茶.
    for i,x in enumerate([74,88,101,169,187,199,234,248,264,279,299,310]):
        z=banks(x)[0]-3.74
        col=pick([0x963d29,0x32545b,0x9a522e])
        space(x,z,-.25+i%3*.28)
        beam((0,0,0),(0,5.11,0),.094,wood,.071)
        beam((-.14,4.82,0),(1.93,4.82,0),.062,wood)
        q((.209,4.76,0),(1.77,4.76,0),(1.77,2.47,0),(.209,2.47,0),col)
        for j in range(6):
            u=.21+j*.26
            tri((u,2.47,0),(u+.259,2.47,0),(u+.104,2.2,.079),col)
        for u,v,r,t in [(.41,4.22,1.58,4.22),(.73,4.44,.764,4.03),(1.247,4.44,1.206,4.03),(.997,4.04,.366,3.51),(.997,4.04,1.62,3.51),(.544,3.378,1.442,3.378),(.998,3.614,.998,2.766),(.813,3.215,.494,2.93),(1.144,3.215,1.492,2.93)]:
            beam((u,v,.034),(r,t,.034),.061,0xf1d5a0,.038)
        space()
    # Upright ceremonial parasols beside the folk theatre.
    for x,z in [(128.1,-18.41),(143.7,-18.57),(132.5,-12.91),(139.8,-12.8)]:
        beam((x,0,z),(x,3.03,z),.059,wood)
        color=pick([0xc4853b,0xbe4828,0xa4593d])
        for i in range(12):
            def pt(a,y):return x+cos(a*pi/6)*1.04,y,z+sin(a*pi/6)*1.04
            tri((x,2.953,z),pt(i,2.45),pt(i+1,2.45),color)
            beam((x,2.96,z),pt(i,2.458),.04,gold)
            q(pt(i,2.45),pt(i+1,2.45),pt(i+1,2.325),pt(i,2.325),gold)
        bulb(x,3,z,.125,.166,gold,6)


def build():
    state=R.getstate()
    R.seed(1759)
    space()
    summit()
    slopes()
    colony()
    moon_bridge(64,.148,4.15,7.12)
    moon_bridge(212,-.293,5.14,7.86)
    river()
    procession()
    streets()
    finishing()
    space()
    R.setstate(state)
