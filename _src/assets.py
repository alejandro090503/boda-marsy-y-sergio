from PIL import Image,ImageFilter,ImageDraw,ImageFont
import numpy as np,os,shutil
H='C:/Users/aleja/';O=H+'boda-marsy-y-sergio/';S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/'
os.makedirs(O+'assets',exist_ok=True);os.makedirs(O+'fotos',exist_ok=True)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def gmap(im,stops,norm=True):
    a=np.asarray(im.convert('RGBA')).astype(float);l=a[...,:3]@[.3,.59,.11]/255
    if norm:
        v=l[a[...,3]>60];lo,hi=np.percentile(v,2),np.percentile(v,98);l=np.clip((l-lo)/(hi-lo+1e-6),0,1)
    xs=[s[0] for s in stops];cs=np.array([hx(s[1]) for s in stops])
    out=np.stack([np.interp(l,xs,cs[:,k]) for k in range(3)]+[a[...,3]],-1);return Image.fromarray(out.astype('uint8'),'RGBA')
MOR=[(0,'#3A0240'),(.3,'#85189A'),(.65,'#D562C6'),(1,'#FBE4FD')]
LIL=[(0,'#85189A'),(.35,'#D562C6'),(.7,'#E89CF2'),(1,'#FDF3FF')]
# fotos
for i in range(1,10):
    im=Image.open(S+f'fotos/{i}.jpg').convert('RGB');im.save(O+f'fotos/f{i}.webp',quality=82,method=6)
    im.resize((760,506),Image.LANCZOS).save(O+f'fotos/f{i}-t.webp',quality=80,method=6)
# adornos (ya desenfocados) + magenta
A=H+'xv-amanda-diaz/assets/'
gmap(Image.open(A+'adorno-peonia-lila.webp'),LIL).save(O+'assets/adorno-1.webp',quality=70)
gmap(Image.open(A+'adorno-peonia-rosa.webp'),MOR).save(O+'assets/adorno-2.webp',quality=70)
f=Image.open(H+'xv-kiara-nieto/assets/flor-b.webp').convert('RGBA').crop((0,0,543,470));p=Image.new('RGBA',(640,570),(0,0,0,0));p.paste(f,(48,50))
p=gmap(p,MOR);m=p.split()[3].filter(ImageFilter.GaussianBlur(9));q=np.asarray(p).astype(float);al=q[...,3:]/255
pm=Image.fromarray((q[...,:3]*al).astype('uint8')).filter(ImageFilter.GaussianBlur(9));pa=np.maximum(np.asarray(m).astype(float)/255,1e-3)[...,None]
c=np.clip(np.asarray(pm)/pa,0,255);Image.fromarray(np.concatenate([c,np.asarray(m)[...,None]],-1).astype('uint8'),'RGBA').save(O+'assets/adorno-3.webp',quality=70)
# pétalos
P=H+'boda-andrea-giovana-gomez-sanchez-luis-uriel-licona-rojas/flores/petalo-1.webp'
for n,(src,st) in enumerate([(P,LIL),(H+'xv-kiara-nieto/assets/part-petalo.webp',MOR),(P,[(0,'#A93BB5'),(.5,'#E89CF2'),(1,'#FFFFFF')])],1):
    im=gmap(Image.open(src),st);im.thumbnail((120,120));im.save(O+f'assets/caida-{n}.webp',quality=85)
# tintas
I=H+'xv-kiara-nieto/ink/'
def ink(s,o,st): gmap(Image.open(I+s),st,False).convert('RGB').save(O+'assets/'+o,quality=74,method=6)
ink('ink-hero.webp','tinta-noche.webp',[(0,'#2B0231'),(.12,'#520458'),(.4,'#85189A'),(.75,'#D562C6'),(1,'#FBE4FD')])
L=[(0,'#FBF4FD'),(.08,'#F4DFF9'),(.25,'#E9BDF1'),(.6,'#D98BE0'),(1,'#FFFFFF')]
ink('ink-oval.webp','tinta-ovalo.webp',L);ink('ink-hero.webp','tinta-clara.webp',L);ink('ink-corner.webp','tinta-esquina.webp',L)
# fondo floral 2D: crema -> lila
im=Image.open(A+'bg/flores.webp').convert('RGB');a=np.asarray(im).astype(float);hsv=np.asarray(im.convert('HSV')).astype(float)
sat=hsv[...,1]/255;l=a@[.3,.59,.11]/255
g=np.stack([np.interp(l,[.35,.6,.82,1],[hx(c)[k] for c in('#85189A','#C76AD0','#EBC6F3','#FCF6FE')]) for k in range(3)],-1)
Image.fromarray(np.clip(g,0,255).astype('uint8')).resize((900,1613),Image.LANCZOS).save(O+'assets/fondo-flores.webp',quality=78)
# aguja + destellos
gmap(Image.open(H+'boda-karen-y-david/assets/aguja.webp'),[(0,'#5B1066'),(.45,'#B765C2'),(.8,'#F3D6F8'),(1,'#FFFFFF')]).save(O+'assets/aguja.webp',quality=88)
for x in('flare','flare-mini'): shutil.copy(H+f'xv-kiara-nieto/assets/{x}.webp',O+f'assets/{x}.webp')
# sobre provisional: lacre S&M
e=Image.open(H+'boda-roxana-y-omar/sobre.png').convert('RGB');e.crop((200,480,570,880)).save(S+'sello.png');
# hoja
L=[O+'assets/'+x for x in('adorno-1.webp','adorno-2.webp','adorno-3.webp','caida-1.webp','caida-2.webp','caida-3.webp','tinta-noche.webp','tinta-ovalo.webp','tinta-clara.webp','tinta-esquina.webp','fondo-flores.webp','aguja.webp')]+[S+'sello.png']+[H+'boda-fabiola-y-fernando/looks/'+x for x in('cab-1.png','cab-2.png','cab-3.png','dama-1.png','dama-2.png','dama-3.png')]+[H+'boda-celeste-hernandez-y-jose-silva/looks/dama-2.png',H+'boda-celeste-hernandez-y-jose-silva/looks/cab-2.png']
s=Image.new('RGB',(7*150,3*200),(225,215,230));d=ImageDraw.Draw(s)
for k,f in enumerate(L):
    im=Image.open(f).convert('RGBA');print(f.split('/')[-1],im.size,os.path.getsize(f)//1024);im.thumbnail((144,184));s.paste(im,(k%7*150+3,k//7*200+3),im);d.text((k%7*150+3,k//7*200+186),str(k),fill='black')
s.save(S+'as2.jpg',quality=82)
