from PIL import Image
import glob,sys
S='C:/Users/aleja/AppData/Local/Temp/claude/s/566703939788/scratchpad/'
L=[S+'v_env.png']+sorted(glob.glob(S+'v_[0-9][0-9].png'));L=L[int(sys.argv[1]):int(sys.argv[2])]
s=Image.new('RGB',(305*4,615*((len(L)+3)//4)),'white')
for i,f in enumerate(L):s.paste(Image.open(f).convert('RGB').resize((300,608),Image.LANCZOS),(i%4*305,i//4*615))
s.save(S+'h.jpg',quality=85)
L=sorted(glob.glob(S+'w_0?.png'));s=Image.new('RGB',(1220,1230),'white')
for i,f in enumerate(L):
    t=Image.open(f).convert('RGB');t.thumbnail((300,608));s.paste(t,(i%4*305,i//4*615))
s.save(S+'h2.jpg',quality=85)
