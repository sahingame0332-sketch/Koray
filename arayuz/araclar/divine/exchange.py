"""Divine Exchange penceresi (paket acilinca cikan odul izgarasi). Kaynak exchange.png (824x904 kirpinti; ust/sol/sag cerceve var, alt kesik).
Sprite: bronz cerceve + 20 yuva halkasi (gri dis halka + sari 3 px) + Exchange/Close dugmeleri (yazilariyla, opak orijinal piksel).
Govde: siyah, lineer gecirgenlik ~0.030 (alfa ~0.97) — TAHMIN: arkadaki NPC adlari #A6E3F9 varsayilarak (uc kanalda tutarli 0.029-0.032).
Calisma klasoru: exchange.png"""
import numpy as np, json
from PIL import Image, ImageDraw, ImageFont
LS='/usr/share/fonts/truetype/liberation/'
E=np.asarray(Image.open('exchange.png').convert('RGB'),float); H,W=E.shape[:2]
X=[140,255,370,485,600]; Y=[128,243,358,474]; S=106
T_GOVDE=0.030
a=np.zeros((H,W))
a[0:4,:]=1; a[:,0:6]=1; a[:,818:]=1                                   # cerceve (ust, sol, sag)
# yuva halkasi: 20 yuvanin medyani (icon farkli, halka ayni)
halka=np.zeros((S,S),bool); halka[:6]=halka[-6:]=True; halka[:,:6]=halka[:,-6:]=True
stack=np.stack([E[y:y+S,x:x+S] for y in Y for x in X]); med=np.median(stack,0)
C=E.copy()
for y in Y:
    for x in X: C[y:y+S,x:x+S][halka]=med[halka]; a[y:y+S,x:x+S][halka]=1
a[694:751,301:534]=1; a[750:806,302:534]=1                            # Exchange, Close
Image.fromarray(np.dstack([C,a*255]).clip(0,255).astype(np.uint8),'RGBA').save('divine_exchange_pencere.png')
json.dump(dict(boyut=[W,H],yuva_x=X,yuva_y=Y,yuva_boyut=S,ikon_ic=[6,6,94,94],adet_sag_alt=[100,99],
               exchange=[303,696,229,53],close=[304,752,228,52],kaynak_ikon=[366,808,104,96],govde_gecirgenlik_lineer=T_GOVDE,
               adet_font=dict(font='LiberationSans-Bold',punto=26,renk='#F9E5E3',kontur=1)),open('exchange_olcu.json','w'),indent=1)
# --- onizleme: govde orijinalden (arka plan ayni sahne), krom sprite'tan, ikonlar orijinalden, adet yazilari yeniden cizilir
ADET=[1,1,1,1,1, 1,1,1,1,30, 30,30,30,20,10, 10,10,10,500,500]
Yn=E.copy()
# adet yazilarini sil (ikon ici sag-alt): yuva icini orijinalden al, sonra sayilari ciz
F=ImageFont.truetype(LS+'LiberationSans-Bold.ttf',26)
im=Image.fromarray(Yn.astype(np.uint8)); d=ImageDraw.Draw(im)
sp=Image.open('divine_exchange_pencere.png'); im.paste(sp,(0,0),sp)
# ikon bolgelerine orijinal ikon (oyun verisi) — sayi alani haric yeniden boyamak icin: ikon icinde sayinin oldugu sag-alt koseyi yandaki ikon pikseliyle doldur
Yi=np.asarray(im).astype(float)
for k,(y,x) in enumerate([(y,x) for y in Y for x in X]):
    ic=E[y+6:y+100,x+6:x+100].copy()
    m=(ic.min(-1)>195); m[:60,:]=False; m[:,:40]=False                  # sag-alt sayi pikselleri
    from scipy import ndimage
    m=ndimage.binary_dilation(m,np.ones((5,5)))
    if m.any():
        _,(iy,ix)=ndimage.distance_transform_edt(m,return_indices=True); ic[m]=ic[iy[m],ix[m]]
    Yi[y+6:y+100,x+6:x+100]=ic
im=Image.fromarray(Yi.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
for k,(y,x) in enumerate([(y,x) for y in Y for x in X]):
    t=str(ADET[k]); bb=F.getbbox(t); tx=x+100-(bb[2]); ty=y+99-bb[3]
    d.text((tx,ty),t,font=F,fill=(249,229,227),stroke_width=1,stroke_fill=(30,20,20))
Yn=np.asarray(im).astype(float)
fark=np.abs(Yn-E).mean(-1); print('ortalama fark',fark.mean().round(2))
c=np.concatenate([E,np.zeros((H,16,3))+40,Yn,np.zeros((H,16,3))+40,np.dstack([np.clip(fark*4,0,255)]*3)],1)
P=Image.new('RGB',(c.shape[1],c.shape[0]+50),(20,20,20)); P.paste(Image.fromarray(c.clip(0,255).astype(np.uint8)),(0,50)); dr=ImageDraw.Draw(P); f2=ImageFont.truetype(LS+'LiberationSans-Bold.ttf',26)
dr.text((6,10),'ORIJINAL',font=f2,fill=(255,255,0)); dr.text((W+22,10),'YENI',font=f2,fill=(255,255,0)); dr.text((2*W+38,10),'FARK x4 (ort. %.1f/255)'%fark.mean(),font=f2,fill=(255,255,0))
P.save('onizleme_exchange.png')
