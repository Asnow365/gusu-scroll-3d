from views import *
from math import *
from pathlib import Path
LOOKS = [
 ('Lingyan',[1714,13,-2,146,.458,.303,5,.11,.68,.088,1.32]),
 ('Shanqiao',[1607,3,4,70,.746,.24,5,.103,.54,.126,1.31]),
 ('Mudu',[1562,3,1,62,-.366,.356,6,.15,-.18,.15,1.35]),
 ('Garden',[1361,4,-20,93,.384,.53,7,.05,.62,.22,1.39]),
 ('Causeway',[1206,2,-2,86,-.66,.478,8,.116,-.41,.137,1.46]),
 ('Pavilion',[1040,4,30,62,-.29,.416,9,.196,-.093,.14,1.376]),
 ('Port',[899,3,-8,84,-.65,.28,8,.127,-.31,.11,1.33]),
 ('Wall',[790,3,-6,71,.57,.36,7,.812,.36,.139,1.464]),
 ('Changmen',[388,5,-9,95,-.453,.373,8,.052,-.292,.196,1.41]),
 ('Gate',[388,4.1,-7,80,-.364,.196,8,.755,-.141,.129,1.36]),
 ('Shantang',[211,3,2,76,.841,.237,9,.422,.756,.087,1.41]),
 ('Huqiu',[66,8,-9,115,-.41,.236,8,.152,-.23,.084,1.369]),
 ('Moon',[48,7,-13,93,-.44,.18,9,.994,-.252,.158,1.27])]
def overview():
    draw=open_city(1080,496)
    out=Path('checks');out.mkdir(exist_ok=True)
    from PIL import ImageDraw
    tiles=Image.new('RGB',(3*554,5*282),(242,237,218))
    for i,(label,p) in enumerate(LOOKS):
        im=Image.fromarray(draw(p))
        im.save(out/(label+'.jpg'),quality=90)
        x,y=(i%3)*554,i//3*282
        tiles.paste(im.resize((550,253),Image.Resampling.LANCZOS),(x,y))
        ImageDraw.Draw(tiles).text((x+6,y+258),label,fill=(45,35,28))
    tiles.save(out/'angles.jpg',quality=91)
    draw=open_city(1320,394)
    im=Image.new('RGB',(1320,6*394))
    for i in range(6):
        shot=[160+320*i,5.74,0,235,0,.606,7,.072,.3,.17,235/(320*394/1320),1]
        im.paste(Image.fromarray(draw(shot)),(0,i*394))
    im.save(out/'trace.jpg',quality=92)
if __name__=='__main__':overview()
