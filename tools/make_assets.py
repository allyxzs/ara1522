#!/usr/bin/env python3
"""Generate print.png and demo.gif for ARA 1522 (PIL, offline, deterministic)."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","assets")
PAL="#fbbf24"; N=1522; TITLE="Condominium Rules Guide"; KIND=1522
def rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def font(sz,bold=False):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def hero(d,x,y,w,h,t=1.0):
    p=rgb(PAL)
    d.rounded_rectangle([x,y,x+w,y+h],24,fill=(22,24,32),outline=p,width=2)
    if KIND==1520:
        d.rounded_rectangle([x+24,y+24,x+w//2-10,y+h-24],14,fill=(42,33,19),outline=p)
        d.rounded_rectangle([x+w//2+10,y+24,x+w-24,y+h-24],14,fill=(34,27,16),outline=p)
        for i in range(5):
            yy=y+48+i*34; d.rounded_rectangle([x+44,yy,x+w//2-40-(i%2)*50,yy+12],6,fill=p if i==2 else (90,76,44))
            d.rounded_rectangle([x+w//2+34,yy,x+w-60-(i%3)*36,yy+12],6,fill=p if i==1 else (90,76,44))
    elif KIND==1521:
        d.rounded_rectangle([x+70,y+30,x+w-70,y+58],14,fill=(11,5,9),outline=p,width=3)
        for i in range(5):
            for j in range(4):
                xx=x+60+i*64+j*11; d.line([xx,y+92,xx-8,y+150],fill=p if i%2 else (255,255,255),width=6)
        d.rounded_rectangle([x+50,y+h-44,x+w-50,y+h-30],7,fill=p)
    elif KIND==1522:
        for r in range(3):
            for c in range(4):
                xx=x+36+c*((w-72)//4); yy=y+28+r*((h-56)//3)
                lit=(r*4+c)%3==0
                d.rounded_rectangle([xx,yy,xx+64,yy+52],10,fill=p if lit else (44,36,20),outline=p)
    elif KIND==1523:
        for i in range(9):
            xx=x+40+i*((w-100)//8); d.rounded_rectangle([xx,y+52,xx+26,y+h-36],12,fill=(20,83,45),outline=p,width=2)
        d.rounded_rectangle([x+30,y+18,x+150,y+52],17,fill=(255,255,255),outline=p)
        d.rounded_rectangle([x+w-170,y+h-58,x+w-40,y+h-24],17,fill=(255,255,255),outline=p)
        d.text((x+72,y+26),"...",fill=(20,60,35),font=font(20,True)); d.text((x+w-118,y+h-50),"...",fill=(20,60,35),font=font(20,True))
    else:
        cx,cy,r=x+w//2,y+h//2,86
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(52,32,44),outline=p,width=4)
        import math
        for i in range(6):
            ang=math.radians(i*60-90); sx,sy=cx+int((r+16)*math.cos(ang)),cy+int((r+16)*math.sin(ang))
            d.ellipse([sx-17,sy-17,sx+17,sy+17],fill=(255,255,255),outline=p,width=2)
        d.text((cx-12,cy-18),"\u2764",fill=p,font=font(34,True))
    if t<1.0:
        d.rounded_rectangle([x+24,y+h-16,x+24+int((w-48)*t),y+h-6],5,fill=p)
def frame(t=1.0):
    img=Image.new("RGB",(1200,760),(11,13,18)); d=ImageDraw.Draw(img); p=rgb(PAL)
    d.ellipse([-220,-260,520,240],fill=tuple(max(0,c//4) for c in p))
    d.rounded_rectangle([48,40,330,96],28,fill=(255,255,255),outline=(90,90,90))
    d.text((76,54),f"ARA {N}",fill=(20,18,10),font=font(30,True))
    for i,lab in enumerate(("EN","PT","ES")):
        xx=900+i*84; d.rounded_rectangle([xx,40,xx+72,96],28,fill=p if i==0 else (34,36,44))
        d.text((xx+16,56),lab,fill=(20,18,10) if i==0 else (230,225,210),font=font(24,True))
    d.text((48,126),TITLE,fill=(244,241,234),font=font(52,True))
    d.text((48,196),"Every window has a rule — know the warning, the fine and the appeal path.",fill=(207,200,184),font=font(25))
    hero(d,48,258,560,330,t)
    for i,(lab,val) in enumerate((("SCORE","/100"),("LOCAL","127.0.0.1"),("LANG","EN·PT·ES"))):
        xx=648; yy=258+i*116
        d.rounded_rectangle([xx,yy,1152,yy+100],22,fill=(26,28,36),outline=(70,70,80))
        d.text((xx+26,yy+16),lab,fill=(190,180,160),font=font(20,True))
        d.text((xx+26,yy+44),val,fill=p,font=font(36,True))
    d.rounded_rectangle([48,632,1152,712],22,fill=(26,28,36),outline=(70,70,80))
    d.rounded_rectangle([74,662,74+int(1050*t),684],11,fill=p)
    return img
def main():
    os.makedirs(ROOT,exist_ok=True)
    frame(1.0).save(os.path.join(ROOT,"print.png"))
    frames=[frame((i+1)/12) for i in range(12)]
    frames[0].save(os.path.join(ROOT,"demo.gif"),save_all=True,append_images=frames[1:],duration=140,loop=0)
    print("assets ok")
if __name__=="__main__": main()
