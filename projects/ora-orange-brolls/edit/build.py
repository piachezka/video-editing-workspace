# Orange brolls: H1,H2 back to back then body; each clip fit to its VO line. VO only (user adds music).
import json,subprocess,os,re,difflib
from concurrent.futures import ThreadPoolExecutor
P=sys_argv=None
rows=[l.rstrip('\n').split('\t') for l in open('edit/lines.tsv') if l.strip()]
LT=json.load(open('edit/line_times.json')); st=LT['starts']; st[0]=0.0
VW=json.load(open('edit/vo_words.json')); END=LT['ends'][-1]+0.6; N=len(rows)
os.makedirs('edit/segs',exist_ok=True)
def job(i):
    d=(st[i+1] if i+1<N else END)-st[i]; L=5.0; src=f'clips/{rows[i][0]}.mp4'
    if d<=L: vf="setpts=PTS-STARTPTS"
    else: s=max(L/d,0.75); vf=f"trim=0:{L},setpts=(PTS-STARTPTS)/{s:.4f},tpad=stop_mode=clone:stop_duration={max(0,d-L/s)+0.1:.3f}"
    vf+=f",scale=1080:1920,fps=30,trim=0:{d:.3f},setpts=PTS-STARTPTS"
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-vf',vf,'-an','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',f'edit/segs/{i:02d}.mp4'],check=True)
    return rows[i][0],round(d,2)
with ThreadPoolExecutor(3) as ex: print(list(ex.map(job,range(N))))
with open('edit/segs.txt','w') as f:
    for i in range(N): f.write(f"file '{os.path.abspath(f'edit/segs/{i:02d}.mp4')}'\n")
# caption words
n=lambda s:re.sub(r"[^a-z0-9]","",s.lower())
tok=[x for r in rows for x in r[1].split()]
sm=difflib.SequenceMatcher(None,[n(x) for x in tok],[n(w[0]) for w in VW],autojunk=False); mp={}
for a,b,s in sm.get_matching_blocks():
    for q in range(s): mp[a+q]=b+q
words=[];prev=0
for q,x in enumerate(tok):
    s,e=(VW[mp[q]][1],VW[mp[q]][2]) if q in mp else (prev,prev+.25); words.append((x,s,e)); prev=e
json.dump({'words':words,'starts':st,'END':END},open('edit/timeline.json','w'))
