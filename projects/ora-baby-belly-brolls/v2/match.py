# map each editor frame to closest source frame (ignoring caption band), save mapping + source bands
import subprocess,numpy as np,json,glob
Y0,Y1=1500,1700
def frames(path,w,h,vf=""):
    cmd=["ffmpeg","-v","error","-i",path,"-vf",(vf+"," if vf else "")+f"scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"]
    p=subprocess.Popen(cmd,stdout=subprocess.PIPE); n=w*h*3
    while True:
        b=p.stdout.read(n)
        if len(b)<n: break
        yield np.frombuffer(b,np.uint8).reshape(h,w,3)
def feat(f): # f low-res 108x192
    g=f.astype(np.float32).mean(2); g=np.delete(g,np.s_[int(Y0/10)-2:int(Y1/10)+2],0); return g.ravel()
src=sorted(glob.glob("../deliver/clips/HOOK1*.mp4"))+sorted(glob.glob("../deliver/clips/BODY*.mp4"))
SF=[];SB=[];SI=[]
for s in src:
    for i,f in enumerate(frames(s,1080,1920)):
        SB.append(f[Y0:Y1].copy()); SI.append((s,i))
        SF.append(feat(f[::10,::10]))
SF=np.array(SF); SB=np.array(SB); np.save("sb.npy",SB)
EF=[feat(f) for f in frames("/mnt/user-data/uploads/051c68f6-ef46-4c95-b74b-02b79abc1be9/1136.mp4",108,192)]
EF=np.array(EF)
# distances chunked
best=[];dist=[]
for i in range(0,len(EF),200):
    A=EF[i:i+200]; d=((A**2).sum(1)[:,None]+(SF**2).sum(1)[None]-2*A@SF.T)/SF.shape[1]
    best+=list(d.argmin(1)); dist+=list(d.min(1))
json.dump({"best":[int(x) for x in best],"dist":[float(x) for x in dist],"si":SI},open("map.json","w"))
dist=np.array(dist); print(len(EF),len(SF),np.percentile(dist,[50,90,99,100]))
