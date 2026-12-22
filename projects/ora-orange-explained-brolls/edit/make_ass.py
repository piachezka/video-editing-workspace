import json,re
TL=json.load(open('edit/timeline.json')); W=TL['words']; st=TL['starts']
KEY={'hesperidin','orange','peel','ora','joints','arthritis','gummy','cartilage','powerful','problem','gunk','pain','swelling','stiffness','nothing','science','vitamin'}
def ts(t): t=max(t,0); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def fmt(w):
    k=re.sub(r"[^a-z]","",w.lower())
    return "{\\fs64\\i1}"+w+"{\\fs52\\i0}" if k in KEY else w
chunks=[];cur=[]
for k,(x,s,e) in enumerate(W):
    cur.append(k); txt=" ".join(W[j][0] for j in cur)
    if k+1==len(W) or (re.search(r"[.,?!]$",x) and len(cur)>=2) or len(cur)>=5 or len(txt)>24: chunks.append(cur); cur=[]
ev=[]
for i,c in enumerate(chunks):
    a=W[c[0]][1]; e=W[c[-1]][2]; b=min(W[chunks[i+1][0]][1] if i+1<len(chunks) else e+.6,e+.6)
    words=[W[j][0] for j in c]
    if len(" ".join(words))>16 and len(words)>2:
        k=min(range(1,len(words)),key=lambda x:abs(len(" ".join(words[:x]))-len(" ".join(words[x:]))))
        txt=" ".join(map(fmt,words[:k]))+"\\N"+" ".join(map(fmt,words[k:]))
    else: txt=" ".join(map(fmt,words))
    mv="{\\an9\\pos(1050,930)\\fs44}" if st[1]<=a<st[2] else ""
    rows=[l.split('\t')[0] for l in open('edit/lines.tsv') if l.strip()]
    ci=max(j for j in range(len(st)) if st[j]<=a+0.01)
    if rows[ci].endswith('208.mp4'): mv="{\\an2\\pos(540,1700)}"
    if rows[ci].endswith('209.mp4'): mv="{\\an8\\pos(540,300)}"
    ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{mv}{txt}")
R="{\\c&H1E1ED8&}";K="{\\c&H000000&}"
hook=[f"Dialogue: 2,{ts(0)},{ts(st[1])},Hook,,0,0,0,,{{\\pos(540,470)}}What {R}ORANGE PEEL{K}\\Ndoes to {R}ARTHRITIS",
 f"Dialogue: 2,{ts(st[1])},{ts(st[2])},Hook,,0,0,0,,{{\\an9\\pos(1050,520)\\fs62}}Citrus peel\\Nfor {R}JOINT\\NPAIN{K}?",
 f"Dialogue: 2,{ts(st[2])},{ts(st[3])},Hook,,0,0,0,,{{\\pos(540,330)}}How {R}CITRUS PEEL{K}\\naffects {R}JOINT PAIN".replace("\\n","\\N")]
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter ExtraBold,52,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,0,0,1,3.5,2,2,80,80,560,1
Style: Hook,Inter Black,80,&H00000000,&H00000000,&H00FFFFFF,&H00000000,0,0,0,0,100,100,0,0,1,7,0,8,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open('edit/subs.ass','w').write(hdr+"\n".join(hook+ev)+"\n"); print(len(ev))
