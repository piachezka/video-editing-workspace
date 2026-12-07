import json,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T=13.9
ed=json.load(open("ed_words.json")); hw=json.load(open("words.json"))
def fix(ws):
    out=[]; i=0
    while i<len(ws):
        t,a,b=ws[i]
        if t.lower()=="has" and i+2<len(ws) and ws[i+1][0]=="spared" and ws[i+2][0]=="in":
            out.append(("hesperidin",a,ws[i+2][2])); i+=3; continue
        if t.startswith("-") and out: out[-1]=(out[-1][0]+t,out[-1][1],b); i+=1; continue
        t=t.replace("waist","waste").replace("Waist","Waste").replace("sintella","centella").replace("aura","Ora")
        out.append((t,a,b)); i+=1
    return out
W=[]
W+= [(t,a,b) for t,a,b in fix(ed) if a<T]
k2=15.1/13.55
W+= [(t,T+a/k2,T+b/k2) for t,a,b in fix(hw["vo_h2.wav"]) if a<15.1]
k3=(9.85+4.4+0.35)/13.55
def m3(x): return x/k3 if x<10 else 9.85/k3+0.35+(x-14.55)/k3
W+= [(t,2*T+m3(a),2*T+m3(b)) for t,a,b in fix(hw["vo_h3.wav"]) if a<18.9 and not (a>9.85 and a<14.5)]
W+= [(t,a+2*T,b+2*T) for t,a,b in fix(ed) if a>=T]
ch=[];cur=[]
for w in W:
    cur.append(w)
    if len(cur)>=4 or w[0][-1] in ".?!:" or (w[0][-1]=="," and len(cur)>=2): ch.append(cur);cur=[]
if cur: ch.append(cur)
caps=[]
for i,c in enumerate(ch):
    s=c[0][1]; e=min(ch[i+1][0][1] if i+1<len(ch) else c[-1][2]+0.5, c[-1][2]+0.6)
    caps.append((" ".join(x[0] for x in c),s,e))
json.dump(caps,open("caps.json","w"),indent=0)
F=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",58)
Y=1250
imgs=[]
for txt,s,e in caps:
    im=Image.new("RGBA",(1080,140),(0,0,0,0)); d=ImageDraw.Draw(im)
    w=d.textlength(txt,font=F); x=(1080-w)/2
    sh=Image.new("RGBA",im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((x+3,25+5),txt,font=F,fill=(0,0,0,210),stroke_width=6,stroke_fill=(0,0,0,210))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(4)))
    ImageDraw.Draw(im).text((x,25),txt,font=F,fill="white",stroke_width=4,stroke_fill="black")
    a=np.asarray(im).astype(np.float32); imgs.append((a[...,:3],a[...,3:]/255,s,e,1500 if s>=93.4 else Y))
p=subprocess.Popen(["ffmpeg","-v","error","-i","base.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
o=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i","final_audio.wav","-map","0:v","-map","1:a","-c:v","libx264","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","Baby Belly - Animated Brolls (H1 H2 H3 + body).mp4"],stdin=subprocess.PIPE)
N=1080*1920*3; i=0
while True:
    b=p.stdout.read(N)
    if len(b)<N: break
    t=i/30; f=np.frombuffer(b,np.uint8).reshape(1920,1080,3)
    for rgb,al,s,e,yy in imgs:
        if s<=t<e:
            f=f.copy(); r=f[yy-25:yy+115].astype(np.float32); f[yy-25:yy+115]=(rgb*al+r*(1-al)).astype(np.uint8); break
    o.stdin.write(f.tobytes()); i+=1
o.stdin.close(); o.wait(); print(i,len(caps))
print(caps[:6]); print(caps[18:30])
