"""Isim plakasi onizlemesi: orijinal plakalar silinir (renk maskesi + kontur, inpaint), olculen kurallarla yeniden cizilir.
Simgeler (klan simgesi, bayrak) oyun verisi: onizleme icin orijinalden kesilir. -> onizlemeler/isim_plakasi_onizleme.png"""
import numpy as np, cv2, json, os
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
LB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
P=30; ARALIK=1.0; ARA={'klan':1.5,'nick':1.0,'parti':0.5,'tezgah':0.0}; KONTUR=(18,10,10); KAL=2
RENK={'klan':(229,8,8),'nick':(166,227,249),'parti':(22,214,53),'tezgah':(242,165,25),'cizgi':(218,22,118)}
I=np.asarray(Image.open('p.jpg').convert('RGB'),float)
def maske(P_):
    R,G,B=P_[...,0],P_[...,1],P_[...,2]
    m=((R>170)&(G<80)&(B<80))|((B>200)&(G>170)&(R<215)&(R>90))|((G>160)&(R<120)&(B<120))|((R>200)&(G>130)&(G<210)&(B<90))|((R>180)&(G<80)&(B>90))
    return ndimage.binary_dilation(m,np.ones((7,7)))
def genislik(F,t,a=ARALIK): return sum(F.getlength(c) for c in t)+a*(len(t)-1)
def yaz(d,t,x,ust,renk,F,ARALIK=ARALIK):
    """x: sol kenar, ust: buyuk harf ust cizgisi (murekkep)"""
    oy=ust-F.getbbox('H')[1]; xx=x
    for c in t:
        for dx in range(-KAL,KAL+1):
            for dy in range(-KAL,KAL+1):
                if dx*dx+dy*dy<=KAL*KAL+1: d.text((xx+dx,oy+dy),c,font=F,fill=KONTUR)
        xx+=F.getlength(c)+ARALIK
    xx=x
    for c in t: d.text((xx,oy),c,font=F,fill=renk); xx+=F.getlength(c)+ARALIK
# plakalar: (kutu, satirlar). satir: (tur, metin) ; nick satiri: (nick, metin, [simge kutulari], cizgi)
PL=[dict(kutu=(262,598,452,676),orta=357,ust=609,satir=[('klan','IMPERIUM'),('nick','EK7',[(284,635,35,32),(325,634,35,29)],True)]),
    dict(kutu=(660,908,870,982),orta=765,ust=918,satir=[('klan','TheOFNighT'),('nick','Exelancia',[],False)]),
    dict(kutu=(1740,556,1900,598),orta=1819,ust=567,satir=[('klan','ARCHER')]),
    dict(kutu=(645,252,1090,322),orta=866,ust=262,satir=[('parti','Seeking Party : Level 41 ~ 83'),('nick','BOOOOOOOOOOOOO',[],False)]),
    dict(kutu=(1355,215,1665,258),orta=1508,ust=225,satir=[('tezgah','<Tiktok_BiaTp3336>')])]
F=ImageFont.truetype(LB,P)
Y=I.copy(); m=np.zeros(I.shape[:2],bool)
for p in PL:
    x0,y0,x1,y1=p['kutu']; mm=maske(I[y0:y1,x0:x1])
    for s in p['satir']:
        if s[0]=='nick':
            for (ix,iy,iw,ih) in s[2]: mm[iy-y0-2:iy-y0+ih+2,ix-x0-2:ix-x0+iw+2]=True
    m[y0:y1,x0:x1]|=mm
Y=cv2.inpaint(I.astype(np.uint8)[...,::-1].copy(),m.astype(np.uint8)*255,9,cv2.INPAINT_TELEA)[...,::-1].astype(float)
im=Image.fromarray(Y.astype(np.uint8)); d=ImageDraw.Draw(im)
for p in PL:
    ust=p['ust']
    for s in p['satir']:
        tur,t=s[0],s[1]; w=genislik(F,t,ARA[tur])
        if tur=='nick' and s[2]:
            simg=s[2]; tw=sum(b[2] for b in simg)+6*(len(simg)-1)+10+w; x=p['orta']-tw/2
            sol=x
            for (ix,iy,iw,ih) in simg:
                ic=I[iy:iy+ih,ix:ix+iw].astype(np.uint8); im.paste(Image.fromarray(ic),(int(round(x)),int(round(ust+14-ih/2+1))))
                x+=iw+6
            x+=4; yaz(d,t,x,ust,RENK['nick'],F,ARA['nick'])
            if s[3]: d.rectangle([sol,ust+29,x+w,ust+32],fill=RENK['cizgi'])
        else:
            yaz(d,t,p['orta']-w/2,ust,RENK[tur],F,ARA[tur])
        ust+=30
Y=np.asarray(im).astype(float)
os.makedirs('cikti',exist_ok=True); np.save('Y.npy',Y)
# panel: her plaka orijinal | yeni (3x)
rows=[]
for p in PL:
    x0,y0,x1,y1=p['kutu']; a=I[y0-6:y1+6,x0-10:x1+10]; b=Y[y0-6:y1+6,x0-10:x1+10]
    r=np.concatenate([a,np.zeros((a.shape[0],8,3))+40,b],1); rows.append(r)
W=max(r.shape[1] for r in rows)
rows=[np.pad(r,((0,6),(0,W-r.shape[1]),(0,0)),constant_values=20) for r in rows]
c=np.concatenate(rows,0); Image.fromarray(c.astype(np.uint8)).resize((c.shape[1]*2,c.shape[0]*2),Image.LANCZOS).save('cikti/yakin.png')
# tam sahne: sol orijinal, sag yeni (yalniz yeniden cizilen plakalar degisti)
full=np.concatenate([I,np.zeros((I.shape[0],20,3))+20,Y],1)
Image.fromarray(full.astype(np.uint8)).resize((full.shape[1]//2,full.shape[0]//2),Image.LANCZOS).save('cikti/sahne.png')
print('fark (plaka kutulari)',np.mean([np.abs(I[p['kutu'][1]:p['kutu'][3],p['kutu'][0]:p['kutu'][2]]-Y[p['kutu'][1]:p['kutu'][3],p['kutu'][0]:p['kutu'][2]]).mean() for p in PL]).round(2))
