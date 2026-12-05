from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageChops
import numpy as np
S=3; N=720*S; R=(26*S,26*S,694*S,694*S)
cut=Image.open('cut.png').convert('RGBA'); cut=cut.crop((0,120,cut.width,cut.height))
a=np.array(cut.split()[3]).astype(float)/255
a=np.clip((a-0.12)/0.76,0,1); al=Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6))
rgb=cut.convert('RGB')
rgb=ImageEnhance.Contrast(rgb).enhance(1.07); rgb=ImageEnhance.Brightness(rgb).enhance(1.06); rgb=ImageEnhance.Color(rgb).enhance(1.05); rgb=rgb.filter(ImageFilter.UnsharpMask(2,55,3))
cut=Image.merge('RGBA',(*rgb.split(),al))
yy,xx=np.mgrid[0:N,0:N]/N
c1=np.array([205,224,255]);c2=np.array([96,150,243])
t=(0.7*yy+0.3*xx)[...,None]; base=c1*(1-t)+c2*t
glow=np.exp(-(((xx-0.5)**2)/0.06+((yy-0.36)**2)/0.07))[...,None]; base=base*(1-0.28*glow)+np.array([255,255,255])*0.28*glow
bg=Image.fromarray(base.astype('uint8')).convert('RGBA')
mask=Image.new('L',(N,N),0); ImageDraw.Draw(mask).ellipse(R,fill=255)
cv=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(cv)
d.ellipse((6*S,6*S,714*S,714*S),fill=(37,99,235,255)); d.ellipse((16*S,16*S,704*S,704*S),fill=(255,255,255,255))
cv.paste(bg,(0,0),mask)
w=int(640*S); h=int(cut.height*w/cut.width); p=cut.resize((w,h),Image.LANCZOS)
person=Image.new('RGBA',(N,N),(0,0,0,0)); person.paste(p,((N-w)//2,694*S-h+10*S),p)
sh=person.split()[3].filter(ImageFilter.GaussianBlur(14*S)); sh=ImageChops.multiply(sh,Image.new('L',(N,N),80))
shadow=Image.new('RGBA',(N,N),(15,27,61,0)); shadow.putalpha(sh); sh2=Image.new('RGBA',(N,N),(0,0,0,0)); sh2.paste(shadow,(0,8*S)); sh2.putalpha(ImageChops.multiply(sh2.split()[3],mask)); cv=Image.alpha_composite(cv,sh2)
person.putalpha(ImageChops.multiply(person.split()[3],mask))
cv=Image.alpha_composite(cv,person).resize((560,560),Image.LANCZOS); cv.save('hero2.png')
