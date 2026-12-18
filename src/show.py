"""Gallery, movie and long orthographic plate all use the same world as the GLB."""
from angles import *
import math, time, subprocess
OUT=Path('media')
OUT.mkdir(exist_ok=True)
# Each lens is specified in picture heights.
TAKES=[
('Lingyan',[1724,14,-9,141,-.275,.279,6,.139,-.563,.067,1.31],.233,6.2,-.044),
('Mudu',[1562,3,1,59,-.448,.294,8,.112,-.18,.098,1.31],.213,3.2,-.032),
('Causeway',[1206,4,-2,93,-.759,.352,12,.047,-.41,.146,1.46],.221,-4.2,.048),
('Port',[895,5,-6,82,-.721,.258,15,.13,-.52,.087,1.32],.21,3.1,-.03),
('Changmen',[390,6.9,-9,93,-.182,.343,18,.223,-.452,.158,1.357],.279,3.2,.034),
('Shantang',[211,4,1,71,.869,.201,21,.419,.744,.068,1.38],-.234,3.8,-.046),
('Lanterns',[389,5,-6,78,-.292,.157,24,.829,.013,.118,1.34],.234,3.2,-.02),
('Huqiu',[56,14,-11,93,-.287,.154,27,.933,-.421,.119,1.247],.163,-3.08,.022)]
def frame_cam(shot,u,t):
    name,p,sw,track,tilt=shot
    v=p.copy();a=2*(u-.5)
    v[0]-=track*a;v[3]-=6*a;v[4]+=sw*a;v[5]+=tilt*a;v[6]+=t
    return v
def test():
    d=open_city(856,372)
    sheet=Image.new('RGB',(3*485,8*216))
    for j,shot in enumerate(TAKES):
        for i,u in enumerate([0,.5,1]):
            cam=frame_cam(shot,u,u*3)
            im=Image.fromarray(d(cam))
            sheet.paste(im.resize((481,209),Image.Resampling.LANCZOS),(485*i,216*j))
    sheet.save('checks/lens.jpg',quality=90)
def gallery():
    d=open_city(3328,1440)
    for name,p,*etc in TAKES:
        im=Image.fromarray(d(p))
        im.resize((2496,1080),Image.Resampling.LANCZOS).save(OUT/(name+'.jpg'),quality=94,subsampling=0)
        print('still',name,flush=True)
def panorama():
    # Margins keep the blur kernel continuous on either side of each crop.
    step,extra,h=2560,144,1920
    d=open_city(step+2*extra,h)
    plate=Image.new('RGB',(step*12,h))
    for j in range(12):
        v=[80+160*j,11.51,0,235,0,.602,9,.082,.13,.123,235*16/h,1]
        im=Image.fromarray(d(v))
        plate.paste(im.crop((extra,0,extra+step,h)),(step*j,0))
    plate.save(OUT/'Gusu-30K.jpg',quality=94,subsampling=0)
    print('scroll',plate.size,flush=True)
if __name__=='__main__':test()
