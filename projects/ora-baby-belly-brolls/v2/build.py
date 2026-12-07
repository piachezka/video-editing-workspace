import json,subprocess,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T=13.9; SR=44100
XB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p]))
# ---------- audio ----------
voc,_=sf.read("stems/htdemucs/ed_full/vocals.wav"); mus,_=sf.read("stems/htdemucs/ed_full/no_vocals.wav")
full,_=sf.read("ed_full.wav")
def load(p,segs,tempo):
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-af",(",".join([f"atrim={a}:{b},asetpts=N/SR/TB" for a,b in segs][:1]) if len(segs)==1 else "anull"),"-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout
    return raw
def vo(p,segs,tempo):
    parts=[]
    for a,b in segs:
        r=subprocess.run(["ffmpeg","-v","error","-i",p,"-af",f"atrim={a}:{b},atempo={tempo}","-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout
        parts.append(np.frombuffer(r,np.float32).reshape(-1,2)); parts.append(np.zeros((int(0.35*SR),2),np.float32))
    return np.concatenate(parts[:-1])
v2=vo("vo_h2.wav",[(0,15.1)],15.1/13.55); v3=vo("vo_h3.wav",[(0,9.85),(14.55,18.95)],1.0)
v3=vo("vo_h3.wav",[(0,9.85),(14.55,18.95)],(9.85+4.4+0.35)/13.55)
ref=np.sqrt((voc[int(0.2*SR):int(13.5*SR)]**2).mean())
def lev(x): return x*ref/np.sqrt((x[np.abs(x).max(1)>0.01]**2).mean())*1.0
v2=lev(v2); v3=lev(v3)
n=int(T*SR)
def seg(x):
    y=np.zeros((n,2),np.float32); y[:min(n,len(x))]=x[:n]; return y
h1=full[:n]
h2=seg(v2)+mus[:n]; h3=seg(v3)+mus[:n]
body=full[n:]
audio=np.concatenate([h1,h2,h3,body]).astype(np.float32)
sf.write("final_audio.wav",np.clip(audio,-1,1),SR)
print("audio",len(audio)/SR, len(v2)/SR, len(v3)/SR)
