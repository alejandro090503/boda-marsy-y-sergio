# flores de fondo: mismas peonías y tamaños, difuminado RAD (antes 9-11)
from PIL import Image
import cv2
import numpy as np
K='C:/Users/aleja/xv-kiara-nieto/assets/';O='C:/Users/aleja/boda-marsy-y-sergio/assets/';RAD=5
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
MOR=[(0,'#3A0240'),(.3,'#85189A'),(.65,'#D562C6'),(1,'#FBE4FD')]
LIL=[(0,'#85189A'),(.35,'#D562C6'),(.7,'#E89CF2'),(1,'#FDF3FF')]
def gmap(im,st):
    a=np.asarray(im).astype(float);l=a[...,:3]@[.3,.59,.11]/255;v=l[a[...,3]>60];lo,hi=np.percentile(v,2),np.percentile(v,98);l=np.clip((l-lo)/(hi-lo),0,1)
    return np.stack([np.interp(l,[s[0] for s in st],[hx(s[1])[k] for s in st]) for k in range(3)]+[a[...,3]],-1)
def flor(src,lienzo,w,pos,st,n,flip=False,alto=1,caja=None):
    im=Image.open(K+src).convert('RGBA');im=im.crop(caja or im.getchannel('A').getbbox());im=im.crop((0,0,im.width,int(im.height*alto)))
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    if w: im=im.resize((w,int(w*im.height/im.width)),Image.LANCZOS)
    p=Image.new('RGBA',lienzo,(0,0,0,0));p.paste(im,pos);a=gmap(p,st);al=a[...,3:]/255
    f=lambda x:cv2.GaussianBlur(x.astype('float32'),(0,0),RAD)
    A=f(a[...,3]);C=np.stack([f(a[...,k]*al[...,0]) for k in range(3)],-1)/np.maximum(A/255,.004)[...,None]
    Image.fromarray(np.dstack([np.clip(C,0,255),A]).astype('uint8'),'RGBA').save(O+n,quality=80,method=6);print(n,lienzo,im.size)
flor('flor-d.webp',(706,618),640,(33,33),LIL,'adorno-1.webp',flip=True)
flor('flor-a.webp',(680,546),620,(30,30),MOR,'adorno-2.webp',alto=.64)
flor('flor-b.webp',(640,570),0,(48,50),MOR,'adorno-3.webp',caja=(0,0,543,470))
