"""Compose the entire scroll on one river bed in a single coordinate system."""
import importlib
import json
from ground import PROFILE,banks
from watercity import *
DT=np.dtype([('p','<f4',(3,3)),('color','u1',3),('id','u1'),('uv','<i2',6),('g','<f4')])
names='huqiu changmen harbour lake mudu lingyan'.split()
def substrate():
    for x in range(0,1920):
        a,b=banks(x);c,d=banks(x+1)
        # Shared edges at every bend. Split the canal into strips for local culling.
        for i in range(6):
            def p(k,i):
                u,v=(a,b) if k==0 else (c,d)
                return x+k,water,u+(v-u)*i/6
            q(p(0,i),p(0,i+1),p(1,i+1),p(1,i),0x638078,2)
        for side,u,v in [(-1,a,c),(1,b,d)]:
            q((x,0,u),(x+1,0,v),(x+1,-2.35,v),(x,-2.35,u),0x8b836e)
            natural=965<x<1295 or 1638<x or x<66
            soil=0xb3ac7e if natural else 0xc6b294
            for j in range(6):
                def loc(k,i):
                    z=v if k else u
                    return x+k,0,z+(side*84-z)*i/6
                q(loc(0,j),loc(0,j+1),loc(1,j+1),loc(1,j),soil,1)
            if natural:
                if R.random()<.69:
                    bulb(x+.32,-.56,u,.74,.75,pick([0x8f8969,0x8b9466,0x878073]),4)
                if R.random()<.65:
                    for k in range(4):
                        h=un(.19,.89);x1=x+k*.21
                        tri((x1,0,u+side*.16),(x1+.19,0,u+side*.16),(x1+.16,h,u+side*.09),pick([0x6c703f,0x7e844d,0xa0984e]),4)
            else:
                q((x,.036,u),(x+1,.036,v),(x+1,.036,v+side*.46),(x,.036,u+side*.46),pick([0xc6b696,0xb7af98,0xc8c2a8]))
                q((x,.036,u),(x+1,.036,v),(x+1,-1.39,v),(x,-1.39,u),pick([0xa49c87,0xaaa18b,0xb4ac94]))
                if x%6==0:beam((x,water,u-side*.116),(x,.39,u-side*.116),.14,wood)
    # Rear tree line and ground behind the last row of dwellings.
    for x in range(3,1919,3):
        if 1080<x<1190:continue
        for j in range(2):
            z=un(-76,-68)+5*j
            ht=un(3.12,8.13)+2.55*sin(.089*x)
            bulb(x,ht*.36,z,un(2.18,4.96),ht*.75,pick([0x50634a,0x607455,0x6d7850,0x587163,0x646a44]),7,4)

def make_fs(first):
    fs=np.zeros(len(allFaces),dtype=DT)
    fs['p']=np.array([f[:3] for f in allFaces],dtype='f4')
    keys=np.array([f[3] for f in allFaces],dtype='u4')
    fs['color']=((keys[:,None]>>[16,8,0])&255).astype('u1')
    fs['id']=[f[4] for f in allFaces];allFaces.clear()
    for i,(a,b,x,z,angle) in enumerate(vessels):
        fs['g'][a:b]=1
        fs['uv'][a:b,:4]=[i+first,round(10*x),round(100*z),round(1000*angle)]
    v=fs['p']
    mask=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)>1e-7
    assert np.isfinite(v).all()
    return fs[mask]
cache=Path('demo/cache')
def assemble(only=None):
    cache.mkdir(parents=True,exist_ok=True)
    (cache/'actors.bin').write_bytes(b'')
    count=0;first=0
    summary={}
    with (cache/'land.bin').open('wb') as f:
        for j,name in enumerate(['substrate']+names):
            if j and only and name not in only:continue
            R.seed(1759+307*j)
            vessels.clear();space()
            if j:importlib.import_module(name).build()
            else:substrate()
            fs=make_fs(first)
            fs.tofile(f)
            summary[name]=[len(fs),len(vessels)]
            count+=len(fs)
            first+=len(vessels)
            print(name,len(fs),len(vessels),flush=True)
    print('total',count,first,flush=True)
    (cache/'summary.json').write_text(json.dumps(summary))
def read():
    return np.memmap(cache/'land.bin',mode='r',dtype=DT)
if __name__=='__main__':assemble(sys.argv[1:])
