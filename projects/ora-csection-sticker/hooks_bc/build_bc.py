import json,subprocess,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
T=1.10  # tempo
SRC="/mnt/user-data/uploads/e304a9f5-341c-452b-9063-cc08d81f225e/1133.mp4"
CAPF=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",58)
HKF=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",62)
W=json.load(open("words.json"))
def cap_png(text,path):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    w=d.textlength(text,font=CAPF); x=(1080-w)/2; y=1462
    sh=Image.new("RGBA",im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh); ds.text((x+3,y+5),text,font=CAPF,fill=(0,0,0,200),stroke_width=6,stroke_fill=(0,0,0,200))
    sh=sh.filter(ImageFilter.GaussianBlur(4)); im=Image.alpha_composite(im,sh)
    ImageDraw.Draw(im).text((x,y),text,font=CAPF,fill="white",stroke_width=4,stroke_fill="black"); im.save(path)
def hook_png(lines,path):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im); y=290
    for segs in lines:
        w=sum(d.textlength(t,font=HKF) for t,_ in segs); x=(1080-w)/2
        d.rectangle([x-16,y-6,x+w+16,y+74],fill="white")
        for t,red in segs:
            d.text((x,y),t,font=HKF,fill=(215,30,45) if red else "black"); x+=d.textlength(t,font=HKF)
        y+=82
    im.save(path)
def chunks(words):
    out=[];cur=[]
    ws=[]
    for t,s,e in words:
        if t.startswith("-") and ws: ws[-1]=(ws[-1][0]+t,ws[-1][1],e)
        else: ws.append((t,s,e))
    for t,s,e in ws:
        cur.append((t,s,e))
        if len(cur)>=4 or t[-1] in ".?!" or (t[-1]=="," and len(cur)>=2):
            out.append(cur);cur=[]
    if cur: out.append(cur)
    txt=[]
    for c in out:
        s=" ".join(x[0] for x in c)
        txt.append((s,c[0][1]/T,c[-1][2]/T))
    return txt
def build(tag,vo,hookclip,lines,outname):
    words=W[vo]
    vdur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",vo]))/T
    voice_end=words[-1][2]/T
    hdur=voice_end+0.25
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",vo,"-af",f"atempo={T},volume=4dB,apad","-t",f"{hdur:.3f}","-ar","44100","-ac","2",f"{tag}_a.wav"],check=True)
    cl=chunks(words); ov=[];fil="";inputs=["-i",hookclip]
    hook_png(lines,f"{tag}_hook.png"); inputs+=["-i",f"{tag}_hook.png"]
    for i,(s,a,b) in enumerate(cl):
        p=f"{tag}_cap{i}.png"; cap_png(s,p); inputs+=["-i",p]
    srcdur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",hookclip]))
    k=hdur/srcdur
    fil=f"[0:v]setpts={k:.5f}*PTS,fps=30,scale=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=0.17[b0];[b0][1:v]overlay=enable='lt(t,{hdur:.2f})'[b1];"
    last="b1"
    for i,(s,a,b) in enumerate(cl):
        nb=cl[i+1][1] if i+1<len(cl) else hdur
        fil+=f"[{last}][{i+2}:v]overlay=enable='between(t,{a:.2f},{nb:.2f})'[c{i}];"; last=f"c{i}"
    fil=fil.rstrip(";")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y",*inputs,"-filter_complex",fil,"-map",f"[{last}]","-t",f"{hdur+0.17:.3f}","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-r","30","-video_track_timescale","15360","-an",f"{tag}_v.mp4"],check=True)
    # body: video from 8.45, audio from 8.28 ; hook audio padded by 0.17 so body audio starts right at hook visual end
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss","8.45","-i",SRC,"-c:v","libx264","-crf","16","-pix_fmt","yuv420p","-an",f"body_v.mp4"],check=True) if not os.path.exists("body_v.mp4") else None
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-ss","8.28","-i",SRC,"-vn","-ar","44100","-ac","2","body_a.wav"],check=True) if not os.path.exists("body_a.wav") else None
    open(f"{tag}_list.txt","w").write(f"file '{tag}_v.mp4'\nfile 'body_v.mp4'\n")
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-f","concat","-safe","0","-i",f"{tag}_list.txt","-i",f"{tag}_a.wav","-i","body_a.wav","-filter_complex","[1:a][2:a]concat=n=2:v=0:a=1[a]","-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-shortest",outname],check=True)
    print(tag,"hook",round(hdur,2),cl)
build("H2","vo_h2.wav","../deliver/clips/HOOK2_H2-0_to_B00.mp4",[[("What a ",0),("C-section",1),(" does",0)],[("to your body",0)]],"Here's what a C-section does - Animated Stickers B.mp4")
build("H3","vo_h3.wav","../deliver/clips/HOOK3_H3-0_to_B00.mp4",[[("Two new moms.",0)],[("Only one lost the ",0),("belly fat.",1)]],"Here's what a C-section does - Animated Stickers C.mp4")
