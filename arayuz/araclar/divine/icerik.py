"""Divine paket icerik penceresi: sprite (ayirici cizgi + Close dugmesi, opak orijinal piksel; govde ayri siyah Image) + onizleme.
Govde: duz siyah, lineer gecirgenlik 0.017 (alfa 0.983, olculdu: kart yazisi altinda O=0.019*B, govde O=0.0173*B).
Calisma klasoru: detay.jpg, paket_sayfa.jpg ; ../store (powerup araclari icin)."""
import numpy as np, json, sys, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/home/user/Koray/arayuz/araclar/powerup'); os.chdir('../store'); import kur as K, ortak as O; os.chdir('../divine')
LS='/usr/share/fonts/truetype/liberation/'
FONT={'LB':LS+'LiberationSans-Bold.ttf','LR':LS+'LiberationSans-Regular.ttf'}
X0,Y0,X1,Y1=833,196,1514,1120; W,H=X1-X0,Y1-Y0
T_GOVDE=0.017
A=np.asarray(Image.open('detay.jpg').convert('RGB'),float)
# sprite: cizgi + Close dugmesi opak
a=np.zeros((H,W)); C=A[Y0:Y1,X0:X1].copy()
a[1041-Y0:1045-Y0,845-X0:1500-X0]=1
a[1053-Y0:1117-Y0,844-X0:1001-X0]=1
O.kaydet('divine_icerik_pencere.png',C,a)
def yaz(alt,t,f,p,renk,cx,ust,hiza='orta',kal=1,sahte=0,kontur=(20,16,16)):
    """kal: koyu kontur (px), sahte: yapay kalinlik (px, ayni renk kontur) — olculdu: icerik Regular 27 + sahte 1 + kontur 1"""
    F=ImageFont.truetype(FONT[f],p); w=F.getlength(t); oy=ust-F.getbbox('H')[1]; x=cx-w/2 if hiza=='orta' else cx
    im=Image.fromarray(np.clip(alt,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    if kal: d.text((x,oy),t,font=F,fill=kontur,stroke_width=sahte+kal,stroke_fill=kontur)
    d.text((x,oy),t,font=F,fill=renk,stroke_width=sahte,stroke_fill=renk); alt[:]=np.asarray(im).astype(float)
hx=lambda h:tuple(int(h[i:i+2],16) for i in (1,3,5))
ICERIK=['Switch Premium Voucher','Valkrie Armor Voucher','Alsaydes [Fairy] Voucher','Star Aura Voucher','Solar Tattoo Voucher',
        "2x Patho's Magic Glove Voucher",'Vip Bag Voucher','Magic Bag Voucher','500x HP/MP Potion',
        '1x2000HP/400Ac/Attack Scroll / NP Scroll / 1xSpeed','Scroll','1xGenie Spirit (24h) / 1xHyper Noah(10h) / Exp','Scroll(10h)']
NOTLAR=[('info : Normal Price of the Package is 9550 Cash.',859),('Once the items are exchanged, the 30-day period will',922),('begin.',953),
        ('You can exchange it by pressing the Exchange button.',984)]
def pencere(Z,baslik):
    """Z: tam ekran sRGB (arka plan). Pencereyi lineer karisimla ustune koyar."""
    sp=np.asarray(Image.open('divine_icerik_pencere.png')).astype(float)
    sl=np.s_[Y0:Y1,X0:X1]
    Z[sl]=O.srgb(O.lin(Z[sl])*T_GOVDE)                                  # siyah govde
    O.ustune(Z,sp[...,:3],sp[...,3]/255,X0,Y0)
    Z[199:302,836:940]=A[199:302,836:940]                                # ikon (oyun verisi)
    yaz(Z,baslik,'LB',34,hx('#FCE6E6'),950,208,hiza='sol',kal=2)
    yaz(Z,'Store Item','LB',25,hx('#F5D01A'),950,248,hiza='sol',kal=2)
    yaz(Z,'Item Hour(s):8640','LR',32,hx('#E01809'),847,335,hiza='sol',kal=1,sahte=1)
    for i,t in enumerate(ICERIK): yaz(Z,t,'LR',27,hx('#F1DDDD'),1174,423+i*31.17,sahte=1)
    for t,u in NOTLAR: yaz(Z,t,'LR',27,hx('#F1DDDD'),1174,u,sahte=1)
    return Z
if __name__=='__main__':
    os.chdir('../store')
    Zb=K.magaza('Package',[('Full Package Bundle [NO TRADE]',5000)],K.KAT,8)
    Zd=K.magaza('Package',[('Full Package Divine [NO TRADE]',5000)],K.KAT,8)
    os.chdir('../divine')
    Ob=np.asarray(Image.open('detay.jpg').convert('RGB'),float)
    Yb=pencere(Zb.copy(),'Full Package Bundle [NOTRADE]')                 # birebir karsilastirma (orijinal metin)
    Yd=pencere(Zd.copy(),'Full Package Divine [NOTRADE]')                 # istenen: Divine
    sl=np.s_[:,272:2409]; d=np.abs(Ob-Yb).mean(-1)
    print('fark (Bundle metniyle, magaza bolgesi)',d[sl].mean().round(2),'pencere ici',d[Y0:Y1,X0:X1].mean().round(2))
    np.save('Yd.npy',Yd); np.save('Yb.npy',Yb)
    f2=ImageFont.truetype(FONT['LB'],30); w=2409-272; Hh=1220
    P=Image.new('RGB',(w*3+40,Hh+50),(20,20,20)); dr=ImageDraw.Draw(P)
    for k,(img,ad) in enumerate([(Ob,'ORIJINAL'),(Yb,'YENI (ayni metin: Bundle)'),(Yd,'YENI - DIVINE')]):
        P.paste(Image.fromarray(np.clip(img[sl],0,255).astype(np.uint8)),(k*(w+20),50)); dr.text((k*(w+20)+6,8),ad,font=f2,fill=(255,255,0))
    P.resize((P.width//2,P.height//2)).save('onizleme_icerik.png')
    c=np.concatenate([Ob[Y0-10:Y1+10,X0-10:X1+10],np.zeros((H+20,10,3))+40,Yd[Y0-10:Y1+10,X0-10:X1+10]],1)
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save('onizleme_icerik_yakin.png')
