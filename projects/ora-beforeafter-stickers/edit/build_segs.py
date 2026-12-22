# Fit each 5s chained clip to its VO line duration (line i start -> line i+1 start).
import json,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
T=json.load(open('edit/line_times.json')); st=T['starts']; st[0]=0.0
END=T['ends'][-1]+1.2; N=len(st)
os.makedirs('edit/segs',exist_ok=True)
def job(i):
    d=(st[i+1] if i+1<N else END)-st[i]
    src=f'clips/{i+1:02d}.mp4'; out=f'edit/segs/{i+1:02d}.mp4'; L=5.0
    if d<=L:
        s=min(L/d,1.6); need=d*s; a=L-need
        vf=f"trim={a:.3f}:{L},setpts=(PTS-STARTPTS)/{s:.4f}"
    else:
        s=max(L/d,0.8); pad=max(0,d-L/s)
        vf=f"trim=0:{L},setpts=(PTS-STARTPTS)/{s:.4f},tpad=start_mode=clone:start_duration={pad:.3f}"
    vf+=f",scale=1080:1920,fps=30,trim=0:{d:.3f},setpts=PTS-STARTPTS"
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-vf',vf,'-an','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p',out],check=True)
    return i+1,round(d,2),round(s,2)
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(job,range(N)): print(*r,end='; ',flush=True)
with open('edit/segs.txt','w') as f:
    for i in range(N): f.write(f"file '{os.path.abspath(f'edit/segs/{i+1:02d}.mp4')}'\n")
