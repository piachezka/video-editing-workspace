from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=1080,1920
FB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
EMO="/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
def font(s): return ImageFont.truetype(FB,s)
def wrap(text,f,maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if f.getlength(t)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur)
    # balance 2 lines
    if len(lines)==2:
        best=None
        for i in range(1,len(words)):
            a=" ".join(words[:i]); b=" ".join(words[i:])
            m=max(f.getlength(a),f.getlength(b))
            if m<=maxw and (best is None or m<best[0]): best=(m,[a,b])
        if best: lines=best[1]
    return lines
def canvas(): return Image.new("RGBA",(W,H),(0,0,0,0))
def body_caption(text,yc,size=60):
    im=canvas(); f=font(size); lines=wrap(text,f,860); lh=int(size*1.18)
    y0=int(yc*H-len(lines)*lh/2)
    sh=canvas(); ds=ImageDraw.Draw(sh)
    for i,l in enumerate(lines):
        x=(W-f.getlength(l))/2; ds.text((x+3,y0+i*lh+4),l,font=f,fill=(0,0,0,200))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(6)))
    d=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        x=(W-f.getlength(l))/2; d.text((x,y0+i*lh),l,font=f,fill="white",stroke_width=3,stroke_fill=(20,20,20))
    return im
def box_text(lines_parts,f,yc,bg,fg_default,pad=(28,16),radius=24,emoji=None,size=58):
    # lines_parts: list of list of (text,color)
    lh=int(size*1.2)
    widths=[sum(f.getlength(t) for t,c in lp) for lp in lines_parts]
    emw=int(size*1.1) if emoji else 0
    widths[-1]+=emw+(10 if emoji else 0)
    bw=max(widths)+2*pad[0]; bh=len(lines_parts)*lh+2*pad[1]
    im=canvas(); d=ImageDraw.Draw(im)
    x0=(W-bw)/2; y0=yc*H-bh/2
    sh=canvas(); ImageDraw.Draw(sh).rounded_rectangle([x0+4,y0+8,x0+bw+4,y0+bh+8],radius,fill=(0,0,0,90))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(8))); d=ImageDraw.Draw(im)
    d.rounded_rectangle([x0,y0,x0+bw,y0+bh],radius,fill=bg)
    for i,lp in enumerate(lines_parts):
        x=(W-widths[i])/2; y=y0+pad[1]+i*lh
        for t,c in lp:
            d.text((x,y),t,font=f,fill=c or fg_default); x+=f.getlength(t)
        if emoji and i==len(lines_parts)-1:
            ef=ImageFont.truetype(EMO,109); e=Image.new("RGBA",(136,128),(0,0,0,0))
            ImageDraw.Draw(e).text((0,0),emoji,font=ef,embedded_color=True)
            e=e.resize((emw,int(emw*128/136)),Image.LANCZOS); im.alpha_composite(e,(int(x+10),int(y+size*0.05)))
    return im
def hook_caption(text,yc,size=58):
    f=font(size); lines=wrap(text,f,800)
    return box_text([[(l,None)] for l in lines],f,yc,(224,38,43,255),"white",size=size)
def title(parts,yc,size=54):
    # parts: list of lines, each list of (text,color)
    return box_text(parts,font(size),yc,(255,255,255,245),(20,20,20),emoji="😩",size=size)
def label(text,xc,yc,size=52,fg="white",bg=None,stroke=(20,20,20),sw=4):
    im=canvas(); d=ImageDraw.Draw(im); f=font(size); lines=text.split("\n"); lh=int(size*1.15)
    bw=max(f.getlength(l) for l in lines)
    x0=xc*W-bw/2; y0=yc*H-len(lines)*lh/2
    x0=max(20,min(W-20-bw,x0))
    if bg:
        d.rounded_rectangle([x0-22,y0-12,x0+bw+22,y0+len(lines)*lh+10],18,fill=bg)
    for i,l in enumerate(lines):
        x=x0+(bw-f.getlength(l))/2
        d.text((x,y0+i*lh),l,font=f,fill=fg,stroke_width=0 if bg else sw,stroke_fill=stroke)
    return im
def xmark(xc,yc,s=150):
    im=canvas(); d=ImageDraw.Draw(im); cx,cy=xc*W,yc*H; h=s/2
    for w,c in [(34,"white"),(22,(225,30,40))]:
        d.line([cx-h,cy-h,cx+h,cy+h],fill=c,width=w); d.line([cx-h,cy+h,cx+h,cy-h],fill=c,width=w)
    return im
