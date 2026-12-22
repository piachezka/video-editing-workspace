# Forget: Doc B 101-110 (own audio) -> Linda sticker clips 01-27 over user VO -> Doc B 111-112. No music.
import json,subprocess,os,re,difflib
from concurrent.futures import ThreadPoolExecutor
TH=json.load(open('th_words.json')); VW=json.load(open('edit/vo_words.json'))
LT=json.load(open('edit/line_times.json')); LL=[l.strip() for l in open('edit/linda_lines.txt') if l.strip()]
ON={'103':1.15,'107':0.6,'108':0.12,'111':0.12,'112':1.72}
VOD=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','FINAL/AUDIO/VO_LINDA_user.mp3'],capture_output=True,text=True).stdout)
os.makedirs('edit/segs',exist_ok=True)
segs=[]; words=[]; t=0.0   # words: (text,start,end) global
def th(k):
    global t
    a=max(ON.get(k,0)-0.08,0); w=TH[k]; b=w[-1][2]+0.3
    segs.append(('th',k,a,b-a))
    for x,s,e in w:
        if e<=a: continue
        words.append((x,t+max(s,a+0.08)-a,t+e-a))
    t+=b-a
for k in map(str,range(101,111)): th(k)
T0=t; st=LT['starts']; st[0]=0.0
for i in range(27):
    d=(st[i+1] if i+1<27 else VOD+0.2)-st[i]; segs.append(('st',f'{i+1:02d}',st[i],d))
# Linda caption words: script tokens timed by VO words
n=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
tok=[x for l in LL for x in l.split()]
sm=difflib.SequenceMatcher(None,[n(x) for x in tok],[n(w[0]) for w in VW],autojunk=False); mp={}
for a,b,s in sm.get_matching_blocks():
    for q in range(s): mp[a+q]=b+q
prev=0
for q,x in enumerate(tok):
    if q in mp: s,e=VW[mp[q]][1],VW[mp[q]][2]
    else: s,e=prev,prev+0.25
    words.append((x,T0+s,T0+e)); prev=e
t=T0+VOD+0.2
for k in ('111','112'): th(k)
TOTAL=t
def render(i_seg):
    i,(kind,k,a,d)=i_seg; out=f'edit/segs/{i:02d}.mp4'
    if kind=='th':
        cmd=['ffmpeg','-nostdin','-v','error','-y','-ss',f'{a:.3f}','-i',f'clips/{k}.mp4','-t',f'{d:.3f}','-vf','scale=1080:1920,fps=30','-af','aresample=48000','-ac','2']
    else:
        L=5.0
        if d<=L: s=min(L/d,1.6); vf=f"trim={L-d*s:.3f}:{L},setpts=(PTS-STARTPTS)/{s:.4f}"
        else: s=max(L/d,0.8); vf=f"trim=0:{L},setpts=(PTS-STARTPTS)/{s:.4f},tpad=start_mode=clone:start_duration={max(0,d-L/s):.3f}"
        vf+=f",scale=1080:1920,fps=30,trim=0:{d:.3f},setpts=PTS-STARTPTS"
        cmd=['ffmpeg','-nostdin','-v','error','-y','-i',f'clips/{k}.mp4','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-vf',vf,'-t',f'{d:.3f}','-map','0:v','-map','1:a']
    subprocess.run(cmd+['-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(render,enumerate(segs)))
with open('edit/segs.txt','w') as f:
    for i in range(len(segs)): f.write(f"file '{os.path.abspath(f'edit/segs/{i:02d}.mp4')}'\n")
json.dump({'T0':T0,'TOTAL':TOTAL,'words':words,'segs':segs},open('edit/timeline.json','w'))
print('T0',round(T0,2),'TOTAL',round(TOTAL,2),'segs',len(segs))
