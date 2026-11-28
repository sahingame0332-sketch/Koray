"""Isim plakasi yazilari: font + punto + harf araligi (murekkep IoU), renk, kontur. Calisma klasoru: p.jpg"""
import numpy as np, json
from PIL import Image, ImageFont, ImageDraw
LS='/usr/share/fonts/truetype/liberation/'; DJ='/usr/share/fonts/truetype/dejavu/'; FD='/home/user/Koray/arayuz/kaynak/char_info/fonts/'
F={'LiberationSans-Bold':LS+'LiberationSans-Bold.ttf','DejaVuSans-Bold':DJ+'DejaVuSans-Bold.ttf','Roboto-Bold':FD+'Roboto-Bold.ttf'}
SAT={'klan_imperium':('IMPERIUM',(268,602,446,633),'kirmizi'),
     'klan_theofnight':('TheOFNighT',(666,910,864,947),'kirmizi'),
     'klan_archer':('ARCHER',(1752,560,1893,594),'kirmizi'),
     'nick_exelancia':('Exelancia',(682,943,846,980),'mavi'),
     'nick_ek7':('EK7',(364,632,436,667),'mavi'),
     'parti':('Seeking Party : Level 41 ~ 83',(652,255,1084,292),'yesil'),
     'nick_boooo':('B0000000000000',(700,278,1030,320),'mavi'),
     'tezgah':('<Tiktok_BiaTp3336>',(1360,219,1656,253),'turuncu')}
def kosul(P,k):
    R,G,B=P[...,0],P[...,1],P[...,2]
    if k=='kirmizi': return (R>170)&(G<80)&(B<80)
    if k=='mavi': return (B>200)&(G>170)&(R<215)&(R>90)
    if k=='yesil': return (G>160)&(R<120)&(B<120)
    return (R>200)&(G>130)&(G<210)&(B<90)
def murek(m):
    ys,xs=np.nonzero(m); return m[ys.min():ys.max()+1,xs.min():xs.max()+1]
def ciz(fn,t,p,s):
    f=ImageFont.truetype(F[fn],p); im=Image.new('L',(1500,140),0); d=ImageDraw.Draw(im); x=20.0
    for ch in t: d.text((x,30),ch,font=f,fill=255); x+=f.getlength(ch)+s
    return murek(np.asarray(im)>110)
def iou(a,b):
    h=max(a.shape[0],b.shape[0])+4; w=max(a.shape[1],b.shape[1])+4; best=0
    for dy in range(-2,3):
        for dx in range(-3,4):
            A=np.zeros((h+8,w+8),bool); B=np.zeros((h+8,w+8),bool)
            A[4:4+a.shape[0],4:4+a.shape[1]]=a; B[4+dy:4+dy+b.shape[0],4+dx:4+dx+b.shape[1]]=b
            best=max(best,(A&B).sum()/(A|B).sum())
    return best
I=np.asarray(Image.open('p.jpg').convert('RGB'),float); out={}
for ad,(t,(x0,y0,x1,y1),k) in SAT.items():
    P=I[y0:y1,x0:x1]; m=kosul(P,k); ys,xs=np.nonzero(m); h=murek(m)
    col=np.median(P[m],0)
    # kontur: murekkebin hemen disindaki 1 px halkanin rengi
    from scipy import ndimage
    halka=ndimage.binary_dilation(m,np.ones((3,3)))&~m; kon=np.percentile(P[halka].mean(-1),20)
    r=sorted(((iou(h,ciz(fn,t,p,s)),fn,p,float(s)) for fn in F for p in range(int(h.shape[0]*0.9),int(h.shape[0]*1.7)+2) for s in (0,0.5,1,1.5)),reverse=True)[:3]
    out[ad]=dict(metin=t,kutu=[int(x0+xs.min()),int(y0+ys.min()),int(np.ptp(xs)+1),int(np.ptp(ys)+1)],renk='#%02X%02X%02X'%tuple(int(v) for v in col),
                 kontur_parlaklik=round(float(kon),1),en_iyi=[(round(v,3),fn,p,s) for v,fn,p,s in r])
    print(ad,out[ad],flush=True)
json.dump(out,open('punto.json','w'),indent=1)
