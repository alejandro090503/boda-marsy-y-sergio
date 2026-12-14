from PIL import Image,ImageFilter,ImageDraw,ImageFont,ImageChops
import numpy as np,cv2,qrcode,urllib.request,os
H='C:/Users/aleja/';O=H+'boda-marsy-y-sergio/';S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/'
im=Image.open(H+'boda-roxana-y-omar/sobre.png').convert('RGB');a=np.asarray(im).copy()
# centro del lacre: aro verde
hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV);g=((hsv[...,0]>30)&(hsv[...,0]<90)&(hsv[...,1]>90)).astype('uint8')
g[:480]=0;g[880:]=0;ys,xs=np.nonzero(g);cx,cy=np.percentile(xs,[2,98]).mean(),np.percentile(ys,[2,98]).mean()
rin=np.percentile(np.hypot(xs-cx,ys-cy),3);print('centro',cx,cy,rin)
Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]];R=np.hypot(X-cx,Y-cy);r=rin+6
gd=cv2.GaussianBlur(cv2.dilate(g,np.ones((5,5),'uint8')).astype('float32'),(0,0),1)
disc=R<r;bl=cv2.GaussianBlur(a,(0,0),14).astype(float)
# fondo liso del lacre: mediana por anillo + sombreado suave
med=np.median(a[disc&(a.sum(-1)<np.percentile(a[disc].sum(-1),55))],axis=0)
ny=(Y-cy)/r;nx=(X-cx)/r;sh=1-.13*(nx+ny)/1.4
rng=np.random.default_rng(3);n=cv2.GaussianBlur(rng.normal(0,1,a.shape[:2]).astype('float32'),(0,0),5);n/=n.std()
fill=np.clip(med[None,None]*(sh+.025*n)[...,None],0,255)
m=(np.clip((r-R)/7,0,1)*(1-np.clip(gd*1.3,0,1)))[...,None];b=(a*(1-m)+fill*m).astype('uint8')
base=Image.fromarray(b)
f=ImageFont.truetype('C:/Windows/Fonts/georgiai.ttf',int(r*.76));f2=ImageFont.truetype('C:/Windows/Fonts/georgiai.ttf',int(r*.46))
L=Image.new('L',base.size,0);d=ImageDraw.Draw(L);wS=d.textlength('S',f);wA=d.textlength('&',f2);wM=d.textlength('M',f);gp=r*.04
x=cx-(wS+wA+wM+2*gp)/2;by=cy+r*.29
for t,ff,w in(('S',f,wS),('&',f2,wA),('M',f,wM)): d.text((x,by),t,font=ff,fill=255,anchor='ls');x+=w+gp
off=lambda dx,dy,bl:ImageChops.offset(L,dx,dy).filter(ImageFilter.GaussianBlur(bl))
for mask,col,k in((off(3,4,2.5),(48,0,50),.75),(off(-2,-2,1),(255,215,250),.55)):
    base=Image.composite(Image.new('RGB',base.size,col),base,mask.point(lambda v:int(v*k)))
grad=np.clip(np.interp(ny,[-.6,.6],[0,1]),0,1)[...,None];let=(np.array([240,178,232])*(1-grad)+np.array([203,104,194])*grad).astype('uint8')
base=Image.composite(Image.fromarray(np.broadcast_to(let,a.shape).copy()),base,L.filter(ImageFilter.GaussianBlur(.7)))
base.save(O+'envelope.png',optimize=True)
base.crop((int(cx-190),int(cy-200),int(cx+190),int(cy+200))).save(S+'sello.png')
w=base.width;hh=int(w*630/1200);y0=int(cy-hh/2);base.crop((0,y0,w,y0+hh)).resize((1200,630),Image.LANCZOS).save(O+'og-image.jpg',quality=88)
# figuras
D=H+'boda-fabiola-y-fernando/looks/'
p=Image.open(D+'dama-1.png').convert('RGBA');q=np.asarray(p).astype(float);c=q[...,:3];l=c@[.3,.59,.11]/255
sat=(c.max(-1)-c.min(-1))/(c.max(-1)+1);yy=np.arange(q.shape[0])[:,None]/q.shape[0]
mk=((sat<.17)&(l>.28)&(yy>.14)&(yy<.87)).astype('float32');mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((5,5)));mk=cv2.GaussianBlur(mk,(0,0),1)[...,None]
st=[(0,(2,30,32)),(.45,(6,74,74)),(.8,(22,118,112)),(1,(96,178,168))];ll=np.clip((l-.35)/.6,0,1)
gg=np.stack([np.interp(ll,[s[0] for s in st],[s[1][k] for s in st]) for k in range(3)],-1)
q[...,:3]=c*(1-mk)+gg*mk;Image.fromarray(q.astype('uint8'),'RGBA').save(O+'assets/dama.webp',quality=88)
Image.open(D+'cab-3.png').convert('RGBA').save(O+'assets/caballero.webp',quality=88)
k=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=14,border=2);k.add_data('https://boda-marsy-y-sergio.vercel.app/album');k.make()
k.make_image(fill_color='#520458',back_color='#FFFFFF').convert('RGB').resize((600,600)).save(O+'qr-album.png',optimize=True)
s=Image.new('RGB',(1000,420),'#FBF4FD');z=Image.open(S+'sello.png');s.paste(z,(0,0));
for i,n in enumerate(('dama','caballero')):
    t=Image.open(O+f'assets/{n}.webp').convert('RGBA');t.thumbnail((200,410));s.paste(t,(400+i*150,5),t)
t=Image.open(O+'envelope.png');t.thumbnail((250,410));s.paste(t,(740,5));s.save(S+'a2.jpg',quality=85)
