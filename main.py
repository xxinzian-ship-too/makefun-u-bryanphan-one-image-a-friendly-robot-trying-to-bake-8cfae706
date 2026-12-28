"""Tiny earnest kitchen robot proudly holding a lopsided sourdough loaf."""
import math, os
from pathlib import Path
from PIL import Image, ImageDraw
CANVAS=1024
def finish(image):
    out=Path(os.environ.get("MAKEFUN_OUTPUT_DIR","/output")); out.mkdir(parents=True,exist_ok=True)
    target=out/"entry.png"
    image.save(target,format="PNG",optimize=True)
    if image.size!=(CANVAS,CANVAS) or target.stat().st_size>1024*1024:
        raise ValueError("bad entry.png")
    print(f"wrote {target} 1024x1024 {target.stat().st_size} bytes")

def render():
    img=Image.new("RGB",(CANVAS,CANVAS),(248,228,196)); d=ImageDraw.Draw(img)
    d.rectangle([0,760,CANVAS,CANVAS],fill=(190,140,95))
    for x in range(0,1024,128): d.line([x,760,x,1024],fill=(165,118,78),width=3)
    d.rectangle([60,90,340,330],fill=(255,246,220),outline=(170,125,80),width=8)
    d.line([200,90,200,330],fill=(170,125,80),width=6); d.line([60,210,340,210],fill=(170,125,80),width=6)
    d.ellipse([105,125,175,195],fill=(252,214,110))
    # shelf with jars
    d.rectangle([640,240,980,262],fill=(150,100,60))
    for x,c in [(680,(220,120,90)),(770,(140,190,140)),(860,(240,200,110))]:
        d.rectangle([x,165,x+62,240],fill=c); d.rectangle([x+8,150,x+54,168],fill=(120,85,55))
    # flour dust puffs
    for cx,cy,r in [(300,700,55),(730,720,65),(512,300,40),(380,380,34),(660,370,38)]:
        d.ellipse([cx-r,cy-r//2,cx+r,cy+r//2],fill=(255,252,244))
    # robot body
    d.rounded_rectangle([372,470,652,790],radius=70,fill=(168,190,205),outline=(90,110,130),width=6)
    d.rounded_rectangle([432,560,592,700],radius=30,fill=(225,238,245),outline=(120,145,165),width=4)
    d.ellipse([488,600,536,648],fill=(245,170,80))  # warm oven heart light
    d.rounded_rectangle([402,250,622,480],radius=80,fill=(190,210,225),outline=(90,110,130),width=6)
    d.line([512,250,512,180],fill=(90,110,130),width=8); d.ellipse([488,140,536,188],fill=(235,90,80))
    # chef hat, flour-dusted
    d.ellipse([420,205,520,285],fill=(255,252,246)); d.ellipse([500,190,610,285],fill=(255,252,246))
    d.rectangle([430,255,600,300],fill=(255,252,246))
    # earnest eyes + proud smile + blush
    d.ellipse([452,350,492,405],fill=(35,45,60)); d.ellipse([532,350,572,405],fill=(35,45,60))
    d.ellipse([464,360,478,376],fill=(255,255,255)); d.ellipse([544,360,558,376],fill=(255,255,255))
    d.arc([472,395,552,455],15,165,fill=(35,45,60),width=7)
    d.ellipse([420,410,465,440],fill=(248,170,160)); d.ellipse([560,410,605,440],fill=(248,170,160))
    # arms raised holding tray
    d.line([390,600,270,545],fill=(120,145,165),width=42); d.line([634,600,760,545],fill=(120,145,165),width=42)
    d.ellipse([235,510,300,575],fill=(90,110,130)); d.ellipse([728,510,793,575],fill=(90,110,130))
    d.ellipse([215,500,815,570],fill=(150,105,65)); d.ellipse([240,493,790,553],fill=(185,140,90))
    # hilariously lopsided loaf
    d.polygon([(340,505),(445,420),(615,408),(710,465),(695,518),(365,525)],fill=(222,165,85))
    d.polygon([(445,420),(615,408),(650,448),(480,465)],fill=(240,190,110))
    for x,y in [(460,458),(545,445),(620,468)]:
        d.arc([x-38,y-16,x+38,y+26],200,340,fill=(180,120,60),width=8)
    d.ellipse([650,425,718,488],fill=(205,140,70))  # sagging extra bulge
    # flour on robot + floor spill + rolling pin
    for cx,cy,r in [(450,500,26),(580,520,20),(512,760,30)]:
        d.ellipse([cx-r,cy-r//2,cx+r,cy+r//2],fill=(255,252,244))
    d.ellipse([180,850,480,920],fill=(255,250,238))
    d.line([700,880,920,830],fill=(190,140,90),width=34)
    d.line([665,888,705,878],fill=(150,100,60),width=16); d.line([915,832,955,822],fill=(150,100,60),width=16)
    # little legs/feet
    d.rectangle([450,785,490,850],fill=(90,110,130)); d.rectangle([535,785,575,850],fill=(90,110,130))
    d.ellipse([415,840,515,880],fill=(70,85,105)); d.ellipse([510,840,610,880],fill=(70,85,105))
    return img
if __name__=="__main__": finish(render())
