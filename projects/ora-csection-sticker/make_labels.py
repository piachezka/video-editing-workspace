# Torn-paper tag labels (transparent PNG) matching inspo one-word sticker tags
import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F="labels/BowlbyOneSC-Regular.ttf"
L=[("B00","GENES?\nTRYING?"),("B02","ONE CUT"),("B04","THE PIPES"),("B07","LYMPH"),("B09","DRAINS\nCUT"),
("B11","TRASH"),("B13","THE SHELF"),("B14","NOT FAT.\nGUNK."),("B15","HESPERIDIN"),("B16","SEALED"),
("B19","WEEK 1"),("B24","IT'S\nTHE CUT"),("B26","WARNING #1"),("B28","WARNING #2"),("B31","WARNING #3"),
("B35","CRUNCHES?\nTEA? CARBS?"),("B39","NOT LAZY"),("B40","SEAL +\nDRAIN"),("B42","THE PEEL"),
("B44","BUTCHER'S\nBROOM"),("B45","PINE BARK"),("B46","CENTELLA"),("B47","PEE IT OUT"),("B49","1 A DAY"),
("B56","BUY 1\nGET 1 FREE"),("B57","60-DAY\nMONEY BACK"),("B60","TAP BELOW")]
def tag(text,seed):
    random.seed(seed); fs=110
    f=ImageFont.truetype(F,fs); d0=ImageDraw.Draw(Image.new("L",(1,1)))
    bb=d0.multiline_textbbox((0,0),text,font=f,align="center",spacing=6)
    tw,th=int(bb[2]-bb[0]),int(bb[3]-bb[1])
    pad_l,pad_r,pad_y=150,70,55
    w,h=tw+pad_l+pad_r,th+2*pad_y
    M=40; W,H=w+2*M,h+2*M
    # jagged polygon
    pts=[]
    def edge(x0,y0,x1,y1,amp,n):
        for i in range(n):
            t=i/n; pts.append((x0+(x1-x0)*t+random.uniform(-amp,amp)*(y1!=y0), y0+(y1-y0)*t+random.uniform(-amp,amp)*(x1!=x0)))
    x0,y0,x1,y1=M,M,M+w,M+h; c=60
    # tag shape: left side has clipped corners
    pts.append((x0+c,y0)); edge(x0+c,y0,x1,y0,4,40); edge(x1,y0,x1,y1,5,14); edge(x1,y1,x0+c,y1,4,40)
    pts+= [(x0,y1-c),(x0,y0+c)]
    mask=Image.new("L",(W,H),0); ImageDraw.Draw(mask).polygon(pts,fill=255)
    paper=Image.new("RGBA",(W,H),(241,232,214,255))
    noise=Image.effect_noise((W,H),18).convert("L")
    paper=Image.composite(Image.new("RGBA",(W,H),(225,214,192,255)),paper,noise.point(lambda v:90 if v>140 else 0))
    paper.putalpha(mask)
    d=ImageDraw.Draw(paper)
    # eyelet
    ex,ey=x0+70,(y0+y1)//2
    d.ellipse([ex-34,ey-34,ex+34,ey+34],fill=(150,62,52,255)); d.ellipse([ex-17,ey-17,ex+17,ey+17],fill=(0,0,0,0))
    d.multiline_text((x0+pad_l-bb[0],y0+pad_y-bb[1]),text,font=f,fill=(43,39,34,255),align="center",spacing=6)
    # shadow
    sh=Image.new("RGBA",(W+30,H+30),(0,0,0,0)); sm=Image.new("L",(W+30,H+30),0); sm.paste(mask,(12,16))
    sh.putalpha(sm.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.35)))
    out=Image.new("RGBA",(W+30,H+30),(0,0,0,0)); out.alpha_composite(sh); out.alpha_composite(paper,(0,0))
    return out.rotate(random.uniform(-4,4),resample=Image.BICUBIC,expand=True)
for i,(k,t) in enumerate(L):
    tag(t,i).save(f"labels/LABEL_{k}_{t.replace(chr(10),'_').replace(' ','_').replace('?','').replace('#','').replace(chr(39),'').replace('.','').replace('+','and')}.png")
print(len(L))
