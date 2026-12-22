# Build ASS: inspo-style captions (script text, VO word timing) + hook text on line 1.
import json,re,difflib,sys
W=json.load(open('edit/vo_words.json')); lines=[l.strip() for l in open('FINAL/SCRIPT.txt') if l.strip()]
n=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
tok=[];own=[]
for i,l in enumerate(lines):
    for t in l.split(): tok.append(t); own.append(i)
sm=difflib.SequenceMatcher(None,[n(t) for t in tok],[n(w[0]) for w in W],autojunk=False)
m={}
for a,b,s in sm.get_matching_blocks():
    for k in range(s): m[a+k]=b+k
S=[W[m[k]][1] if k in m else None for k in range(len(tok))]; E=[W[m[k]][2] if k in m else None for k in range(len(tok))]
for k in range(len(tok)):  # fill gaps
    if S[k] is None: S[k]=E[k-1] if k else 0
for k in range(len(tok)-1,-1,-1):
    if E[k] is None: E[k]=S[k+1] if k+1<len(tok) else S[k]+.3
def ts(t): t=max(t,0); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
# chunks: break at punctuation or 7 words / 34 chars
chunks=[];cur=[]
for k,t in enumerate(tok):
    cur.append(k); txt=" ".join(tok[j] for j in cur)
    last=k+1==len(tok) or own[k+1]!=own[k]
    if last or re.search(r"[.,?!:;\"]$",t) and len(cur)>=3 or len(cur)>=7 or len(txt)>30: chunks.append(cur); cur=[]
ev=[]
for i,c in enumerate(chunks):
    a=S[c[0]]; b=S[chunks[i+1][0]] if i+1<len(chunks) else E[c[-1]]+.6
    if b-a>E[c[-1]]-a+.8: b=E[c[-1]]+.8
    words=[tok[j] for j in c]
    if len(" ".join(words))>22 and len(words)>2:  # 2 balanced lines
        best=min(range(1,len(words)),key=lambda x:abs(len(" ".join(words[:x]))-len(" ".join(words[x:]))))
        txt=" ".join(words[:best])+"\\N"+" ".join(words[best:])
    else: txt=" ".join(words)
    ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{txt}")
hook_end=json.load(open('edit/line_times.json'))['starts'][1]
R="{\\c&H1E1ED8&}";K="{\\c&H000000&}"
hook=[f"Dialogue: 2,{ts(0)},{ts(hook_end)},Hook,,0,0,0,,{{\\pos(540,440)}}My knees {R}BEFORE{K}\\Nvs {R}AFTER",
      f"Dialogue: 2,{ts(0)},{ts(hook_end)},HookS,,0,0,0,,{{\\pos(540,640)}}same chess table, 1 year apart"]
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter SemiBold,52,&H00FFFFFF,&H00FFFFFF,&H00141414,&H96000000,0,0,0,0,100,100,0,0,1,2.2,2.5,2,80,80,250,1
Style: Hook,Inter Black,80,&H00000000,&H00000000,&H00FFFFFF,&H00000000,0,0,0,0,100,100,0,0,1,7,0,8,40,40,0,1
Style: HookS,Inter ExtraBold,56,&H00000000,&H00000000,&H00FFFFFF,&H00000000,0,0,0,0,100,100,0,0,1,6,0,8,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open('edit/subs.ass','w').write(hdr+"\n".join(hook+ev)+"\n")
print(len(ev),"caption events")
