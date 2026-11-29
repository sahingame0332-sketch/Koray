"""Divine paket icerik penceresi: yazilarin font + punto + harf araligi (murekkep IoU), renk. Calisma klasoru: detay.jpg"""
import numpy as np, json, sys
from PIL import Image, ImageFont, ImageDraw
LS='/usr/share/fonts/truetype/liberation/'; FD='/home/user/Koray/arayuz/kaynak/char_info/fonts/'
F={'LiberationSans-Bold':LS+'LiberationSans-Bold.ttf','LiberationSans-Regular':LS+'LiberationSans-Regular.ttf','Roboto-Bold':FD+'Roboto-Bold.ttf','Roboto-Regular':FD+'Roboto-Regular.ttf'}
SAT={'baslik':('Full Package Bundle [NOTRADE]',(950,205,1500,245),'beyaz'),
     'store':('Store Item',(950,245,1110,280),'sari'),
     'saat':('Item Hour(s):8640',(840,330,1110,375),'kirmizi'),
     'satir1':('Switch Premium Voucher',(1000,415,1340,450),'beyaz'),
     'satir_uzun':('1x2000HP/400Ac/Attack Scroll / NP Scroll / 1xSpeed',(845,700,1510,738),'beyaz'),
     'info':('info : Normal Price of the Package is 9550 Cash.',(870,855,1480,893),'beyaz'),
     'not':('You can exchange it by pressing the Exchange button.',(840,980,1510,1018),'beyaz'),
     'close':('Close',(885,1070,960,1100),'kirmizi')}
def kosul(P,k):
    R,G,B=P[...,0],P[...,1],P[...,2]
    if k=='kirmizi': return (R>150)&(G<90)&(B<90)
    if k=='sari': return (R>190)&(G>170)&(B<110)
    return P.min(-1)>170
def murek(m):
    ys,xs=np.nonzero(m); return m[ys.min():ys.max()+1,xs.min():xs.max()+1]
def ciz(fn,t,p,s):
    f=ImageFont.truetype(F[fn],p); im=Image.new('L',(1600,150),0); d=ImageDraw.Draw(im); x=20.0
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
I=np.asarray(Image.open('detay.jpg').convert('RGB'),float); out={}
for ad,(t,(x0,y0,x1,y1),k) in SAT.items():
    if len(sys.argv)>1 and ad not in sys.argv[1:]: continue
    P=I[y0:y1,x0:x1]; m=kosul(P,k); ys,xs=np.nonzero(m); h=murek(m)
    col=np.median(P[m],0)
    r=sorted(((iou(h,ciz(fn,t,p,s)),fn,p,float(s)) for fn in F for p in range(int(h.shape[0]*1.0),int(h.shape[0]*1.6)+2) for s in (0,0.5,1)),reverse=True)[:3]
    out[ad]=dict(metin=t,kutu=[int(x0+xs.min()),int(y0+ys.min()),int(np.ptp(xs)+1),int(np.ptp(ys)+1)],
                 merkez=[float(x0+(xs.min()+xs.max()+1)/2),float(y0+(ys.min()+ys.max()+1)/2)],renk='#%02X%02X%02X'%tuple(int(v) for v in col),
                 en_iyi=[(round(v,3),fn,p,s) for v,fn,p,s in r])
    print(ad,out[ad],flush=True)
json.dump(out,open('punto.json','w'),indent=1)
