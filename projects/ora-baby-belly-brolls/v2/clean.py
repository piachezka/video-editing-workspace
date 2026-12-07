import subprocess,numpy as np,json,cv2
m=json.load(open("map.json")); SB=np.load("sb.npy",mmap_mode="r")
Y0,Y1=1500,1700
src="/mnt/user-data/uploads/051c68f6-ef46-4c95-b74b-02b79abc1be9/1136.mp4"
p=subprocess.Popen(["ffmpeg","-v","error","-i",src,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
o=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","clean_v.mp4"],stdin=subprocess.PIPE)
N=1080*1920*3; k=np.ones((15,15),np.uint8); stats={"keep":0,"swap":0,"inpaint":0}
fe=np.linspace(0,1,12)[:,None,None]
i=0
while True:
    b=p.stdout.read(N)
    if len(b)<N: break
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy()
    band=f[Y0:Y1]
    white=(band.min(2)>205).astype(np.uint8); white[:30]=0; white[-40:]=0
    if white.sum()<80: stats["keep"]+=1
    else:
        mask=cv2.dilate(white,k)
        s=np.asarray(SB[m["best"][i]])
        err=np.abs(band.astype(int)-s.astype(int)).mean(2)[mask==0].mean()
        if err<14:
            nb=s.astype(np.float32).copy(); bb=band.astype(np.float32)
            nb[:12]=bb[:12]*(1-fe)+nb[:12]*fe; nb[-12:]=nb[-12:]*(1-fe[::-1])+bb[-12:]*fe[::-1]
            f[Y0:Y1]=nb.astype(np.uint8); stats["swap"]+=1
        else:
            f[Y0:Y1]=cv2.inpaint(np.ascontiguousarray(band),mask,9,cv2.INPAINT_TELEA); stats["inpaint"]+=1
    o.stdin.write(f.tobytes()); i+=1
o.stdin.close(); o.wait(); print(i,stats)
