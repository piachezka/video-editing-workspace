from PIL import Image,ImageDraw,ImageFont
XB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
def mk(l1,l2,path):
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    f1=ImageFont.truetype(XB,60); f2=ImageFont.truetype(XB,50)
    w1=d.textlength(l1,font=f1); x1=(1080-w1)/2
    d.rounded_rectangle([x1-28,290,x1+w1+28,378],16,fill="white"); d.text((x1,300),l1,font=f1,fill="black")
    w2=d.textlength(l2,font=f2); x2=(1080-w2)/2
    d.rounded_rectangle([x2-22,388,x2+w2+22,458],12,fill=(222,32,42)); d.text((x2,396),l2,font=f2,fill="white")
    im.save(path)
mk("Before C-section vs 20 years after","Please watch this","ht2.png")
mk("25 vs 50 year old belly","Please listen to this","ht3.png")
