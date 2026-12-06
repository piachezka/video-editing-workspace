import json,subprocess,os
from ovl import *
segs=json.load(open("segs.json")); lines=json.load(open("lines.json"))
CL="/home/user/video-editing-workspace/projects/ora-grandma-belly/clips"
MOM="/home/user/video-editing-workspace/projects/ora-grandma-belly/fix/mom_take1.mp4"
MOMWIN=[s['t0'] for s in segs if s['clip']=='H1-7']
# fix Am I next timing to mom speech
k=0
for l in lines:
    if l['text']=="Am I next?": l['start']=MOMWIN[k]+0.3; l['end']=MOMWIN[k]+1.8; k+=1
# caption windows
for i,l in enumerate(lines):
    nxt=lines[i+1]['start'] if i+1<len(lines) else 1e9
    l['show_end']=min(nxt, l['end']+0.5)
TITLES=[(0.0,4.73,[[("Why Grandma's ",None),("belly",(224,38,43))],[("won't go away",None)]],0.915),
        (23.6,28.97,[[("Grandma's ",None),("jeans",(224,38,43))],[("stopped fitting",None)]],0.915),
        (46.93,51.57,[[("Sit-ups didn't fix",None)],[("Grandma's ",None),("belly",(224,38,43))]],0.075)]
ovs=[]  # (png, t0, t1)
n=0
def add(im,a,b):
    global n; p=f"ov/{n:03d}.png"; im.save(p); ovs.append((p,a,b)); n+=1
for a,b,parts,y in TITLES: add(title(parts,y),a,b)
def in_bottom_title(t): return any(a<=t<b and y>0.5 for a,b,_,y in TITLES)
for l in lines:
    if l['text']=="Link below.": continue
    y=0.785 if in_bottom_title(l['start']) else 0.82
    im=hook_caption(l['text'],y) if l['kind']=="H" else body_caption(l['text'],y)
    add(im,l['start'],l['show_end'])
# body overlays: (seg index, builder, rel start word or None)
def segt(i): return segs[i]['t0'],segs[i]['t1']
def wordtime(txt,after):
    return next(l['start'] for l in lines if l['text']==txt and l['start']>=after-0.3)
O=[]
a,b=segt(37); O.append((label("50",0.16,0.2,110,fg=(30,30,30),bg=(255,214,10)),a,b))
for si,word in [(41,"No."),(42,"No."),(43,"Nope.")]:
    a,b=segt(si); w=wordtime(word,a); pos={41:(0.18,0.2),42:(0.25,0.1),43:(0.8,0.6)}[si]
    O.append((xmark(*pos),w,b))
a,b=segt(44); w=wordtime("No.",a); O.append((xmark(0.8,0.62),w,b))
a,b=segt(45); O.append((label("ALMOST",0.75,0.6,56,fg=(20,20,20),bg=(255,214,10)),wordtime("Almost.",a),b))
a,b=segt(50); O.append((label("1 — Wake up the pipes",0.5,0.72,52,fg=(20,20,20),bg=(255,255,255,240)),a,b))
a,b=segt(51); O.append((label("2 — Close the holes",0.5,0.72,52,fg=(20,20,20),bg=(255,255,255,240)),a,b))
a,b=segt(52); O.append((label("BUTCHER'S\nBROOM",0.22,0.31,40,fg=(20,20,20),bg=(255,255,255,235)),a,b)); O.append((label("PINE\nBARK",0.72,0.31,40,fg=(20,20,20),bg=(255,255,255,235)),a,b))
a,b=segt(53); O.append((label("HESPERIDIN",0.5,0.47,50,fg=(20,20,20),bg=(255,214,10)),a,b))
a,b=segt(54); O.append((label("CENTELLA",0.22,0.4,44,fg=(20,20,20),bg=(255,255,255,235)),a,b))
a,b=segt(59); O.append((label("100 oranges a day!",0.33,0.1,56,fg=(255,214,10)),a,b))
a,b=segt(60); O.append((label("Yuck!",0.78,0.12,110,fg=(255,214,10)),a,b))
a,b=segt(61); O.append((label("100mg hesperidin",0.74,0.5,42,fg=(20,20,20),bg=(255,255,255,235)),a,b))
a,b=segt(62); O.append((xmark(0.86,0.4,110),a,b)); O.append((label("NO HESPERIDIN",0.74,0.5,44,fg="white",bg=(224,38,43,255)),a,b))
a,b=segt(67); O.append((label("CRAZY SALE!",0.32,0.1,90,fg=(224,38,43),stroke="white",sw=6),a,b))
a,b=segt(68); O.append((label("60-DAY\nMONEY BACK",0.72,0.1,52,fg=(20,20,20),bg=(255,214,10)),a,b))
a,b=segt(70); O.append((label("LINK BELOW ↓",0.5,0.82,96,fg="white",stroke=(20,20,20),sw=6),a,b))
for im,a,b in O: add(im,a,b)
json.dump(ovs,open("ovs.json","w"))
# render segments
os.makedirs("seg",exist_ok=True)
for i,s in enumerate(segs):
    dur=s['t1']-s['t0']
    if s['clip']=='H1-7': src,ss=MOM,0.7
    else: src,ss=f"{CL}/{s['clip']}.mp4",s['src']
    cd=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
    ss=max(0,min(ss,cd-dur-0.05))
    mine=[(p,max(a,s['t0'])-s['t0'],min(b,s['t1'])-s['t0']) for p,a,b in ovs if a<s['t1'] and b>s['t0']]
    args=["ffmpeg","-nostdin","-loglevel","error","-y","-ss",f"{ss:.3f}","-t",f"{dur:.3f}","-i",src]
    for p,_,_ in mine: args+=["-i",p]
    fc=f"[0:v]scale=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=1,trim=duration={dur:.3f}[v0];"
    last="v0"
    for j,(p,a,b) in enumerate(mine):
        fc+=f"[{last}][{j+1}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{j+1}];"; last=f"v{j+1}"
    fc=fc.rstrip(";")
    args+=["-filter_complex",fc,"-map",f"[{last}]","-an","-c:v","libx264","-preset","fast","-crf","18","-pix_fmt","yuv420p","-r","30",f"seg/{i:02d}.mp4"]
    subprocess.run(args,check=True)
open("concat.txt","w").write("".join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(segs))))
print("segments done",len(segs),"overlays",len(ovs))
