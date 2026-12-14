import json,re
W=json.load(open("words.json"))
FIX={"come":"c*m","fuck":"f*ck","porn":"p*rn","penis":"p*nis","hesperdin":"hesperidin","ora":"ORA","johnson":"johnson"}
def fx(w):
    core=re.sub(r"[^\w']","",w).lower()
    if core in FIX: w=w.replace(re.sub(r"[^\w']","",w),FIX[core])
    return w
for x in W: x["w"]=fx(x["w"])
# chunks: max 4 words, break after punctuation
ch=[];cur=[]
for x in W:
    cur.append(x)
    if len(cur)>=4 or re.search(r"[.,!?]$",x["w"]):
        ch.append(cur);cur=[]
if cur: ch.append(cur)
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
ZONES=[(49.87,58.50,(360,560)),(58.50,60.37,(360,1050)),
(60.37,63.27,(360,560)),           # leggings: over torso
(75.70,82.13,(360,560)),           # kitchen after
(82.13,87.77,(360,1120)),          # stairs: his face is mid-right -> bottom
(87.77,97.53,(360,560)),           # couch / mirror after
(99.60,110.0,(505,720))]           # CTA: pouch is left -> caption right of it
def pos(t):
    for a,b,p in ZONES:
        if a<=t<b: return p
    return (360,945)
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1274
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Display,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,2.6,1.5,5,40,40,0,1
Style: Hook,Inter Display,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,3.6,2,8,30,30,22,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
for i,c in enumerate(ch):
    s=c[0]["s"]; e=c[-1]["e"]+0.25
    if i+1<len(ch): e=min(e if ch[i+1][0]["s"]-c[-1]["e"]>0.6 else ch[i+1][0]["s"], ch[i+1][0]["s"])
    txt=" ".join(x["w"] for x in c)
    if i==0 or re.search(r"[.!?]$",ch[i-1][-1]["w"]): txt=txt[0].upper()+txt[1:]
    txt=txt.rstrip(",")
    ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\an5\\pos({pos((s+e)/2)[0]},{pos((s+e)/2)[1]})}}{txt}")
H=[(0,6.65,"TOP 3 THINGS I DID\\NTO C*M FASTER"),(6.65,10.23,"3 THINGS I DID\\NTO F*CK MORE"),(10.23,16.64,"I'M 63 & GOT MY\\NWIFE BACK IN BED")]
for a,b,t in H: ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Hook,,0,0,0,,{t}")
open("caps.ass","w").write(hdr+"\n".join(ev)+"\n")
print(len(ch),"captions")
