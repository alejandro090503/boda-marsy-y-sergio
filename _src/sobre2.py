from PIL import Image,ImageFilter
import numpy as np
S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/';O='C:/Users/aleja/boda-marsy-y-sergio/'
im=Image.open(S+'sobre_src.png').convert('RGB');im.save(O+'envelope.jpg',quality=90,progressive=True)
h=403;y=688-h//2
im.crop((0,y,768,y+h)).resize((1200,630),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2)).save(O+'og-image.jpg',quality=88)
# tinta del pie: mosaico vertical sin costura
a=np.asarray(Image.open(O+'assets/tinta-noche.webp').convert('RGB')).astype(float);H=a.shape[0];B=360
w=(0.5-0.5*np.cos(np.linspace(0,np.pi,B)))[:,None,None]
t=a[:H-B].copy();t[:B]=np.maximum(t[:B]*w+a[H-B:]*(1-w),0);t=np.clip(t*1.15,0,255)
Image.fromarray(t.astype('uint8')).save(O+'assets/tinta-pie.webp',quality=80,method=6);print(t.shape)
