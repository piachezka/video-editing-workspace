import json,re
TL=json.load(open('edit/timeline.json')); W=TL['words']
def ts(t): t=max(t,0); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
chunks=[];cur=[]
for k,(x,s,e) in enumerate(W):
    cur.append(k); txt=" ".join(W[j][0] for j in cur)
    gap=k+1<len(W) and W[k+1][1]-e>0.5
    if k+1==len(W) or gap or (re.search(r"[.,?!:;]$",x) and len(cur)>=3) or len(cur)>=7 or len(txt)>30: chunks.append(cur); cur=[]
ev=[]
for i,c in enumerate(chunks):
    a=W[c[0]][1]; e=W[c[-1]][2]; b=W[chunks[i+1][0]][1] if i+1<len(chunks) else e+.6
    b=min(b,e+.6)
    words=[W[j][0] for j in c]
    if len(" ".join(words))>22 and len(words)>2:
        k=min(range(1,len(words)),key=lambda x:abs(len(" ".join(words[:x]))-len(" ".join(words[x:]))))
        txt=" ".join(words[:k])+"\\N"+" ".join(words[k:])
    else: txt=" ".join(words)
    ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{txt}")
he=TL['segs'][0][3]
R="{\\c&H1E1ED8&}";K="{\\c&H000000&}"
hook=[f"Dialogue: 2,{ts(0)},{ts(he)},Hook,,0,0,0,,{{\\pos(540,1130)}}Your {R}JOINT PAIN{K}\\Nisn't from {R}AGE"]
hdr=open('../ora-beforeafter-stickers/edit/subs.ass').read().split('[Events]')[0]
open('edit/subs.ass','w').write(hdr+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+"\n".join(hook+ev)+"\n")
print(len(ev))
