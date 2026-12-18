"""Looping tracking shots for the project cover. No external assets."""
from show import *
def camera(i,u,t):
    a,b=math.sin(math.tau*u),math.cos(math.tau*u)
    if i==0:return [895+b*3.4,4.26,-6+a*1.2,85+6*b,-.697+.184*a,.306+.054*b,t+7,.117,-.51,.095,1.302]
    return [390+3*b,5.6,-6+1.7*a,82+6*b,-.293+.256*a,.167+.032*b,t+21,.823,-.019,.102,1.338]
def loops():
    draw=open_city(1280,544)
    for i,name in enumerate(['River','City']):
        count,fps,pre=75,15,9
        lead=[];frames=[]
        for j in range(-pre,count):
            cam=camera(i,(j%count)/count,j/fps)
            img=Image.fromarray(draw(cam)).resize((880,374),Image.Resampling.LANCZOS)
            if j<0:lead.append(img);continue
            if j>=count-pre:
                k=j-count+pre
                img=Image.blend(img,lead[k],.5-.5*math.cos(math.pi*(k+1)/pre))
            frames.append(img)
            if j%25==0:print(name,j,flush=True)
        dt=[round(1000*(j+1)/fps)-round(1000*j/fps) for j in range(count)]
        frames[0].save(OUT/(name+'.webp'),save_all=True,append_images=frames[1:],quality=80,kmin=1,kmax=1,duration=dt,method=4,loop=0)
if __name__=='__main__':loops()
