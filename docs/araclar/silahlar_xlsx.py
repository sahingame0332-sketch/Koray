import json, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
L=json.load(open('silah_liste.json')); LT=json.load(open('liste.json')); M=json.load(open('silah_metin.json')); K=json.load(open('silah_oran.json'))
TUR={'Axe':'Axe (tek el balta)','Bow':'Bow (yay)','Club':'Club (tek el topuz)','Crossbow':'Crossbow (arbalet)','Dagger':'Dagger (hançer)','Jamadar':'Jamadar','Long_Spear':'Long Spear (uzun mızrak)',
     'One-handed_Sword':'One-handed Sword (tek el kılıç)','Priest_Weapon':'Priest Weapon','Shield':'Shield (kalkan)','Spear':'Spear (mızrak)','Staff':'Staff (asa)','Two-handed_Axe':'Two-handed Axe (çift el balta)',
     'Two-handed_Club':'Two-handed Club (çift el topuz)','Two-handed_Sword':'Two-handed Sword (çift el kılıç)'}
URL=lambda t:'https://wiki.korehberi.com'+(L.get(t) or LT.get(t))[1]
F=Font(name='Arial',size=10); FB=Font(name='Arial',size=10,bold=True,color='FFFFFF'); FT=Font(name='Arial',size=14,bold=True)
BAS=PatternFill('solid',fgColor='1F3864'); ALT=PatternFill('solid',fgColor='EEF2F8'); ince=Side(style='thin',color='BFBFBF'); KEN=Border(left=ince,right=ince,top=ince,bottom=ince)
KAYNAK='Kaynak: wiki.korehberi.com (KOWiki), 28 Kasım 2026 itibarıyla. Resmî Knight Online verisidir; özel sunucularda farklı olabilir.'
wb=Workbook()
def sayfa(ad,baslik,bas,sat,gen,ortala=()):
    ws=wb.create_sheet(ad); ws['A1']=baslik; ws['A1'].font=FT; ws['A2']=KAYNAK; ws['A2'].font=Font(name='Arial',size=9,italic=True,color='595959')
    for j,h in enumerate(bas,1):
        c=ws.cell(4,j,h); c.font=FB; c.fill=BAS; c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=KEN
    for i,r in enumerate(sat):
        for j,v in enumerate(r,1):
            c=ws.cell(5+i,j,v); c.font=F; c.border=KEN; c.alignment=Alignment(vertical='top',wrap_text=True,horizontal='center' if j in ortala else None)
            if i%2: c.fill=ALT
            if isinstance(v,(int,float)) and not isinstance(v,bool): c.number_format='#,##0'
            if isinstance(v,str) and v.startswith('https://'): c.hyperlink=v; c.font=Font(name='Arial',size=10,color='0563C1',underline='single')
    for j,w in enumerate(gen,1): ws.column_dimensions[get_column_letter(j)].width=w
    ws.freeze_panes='A5'; ws.auto_filter.ref='A4:%s%d'%(get_column_letter(len(bas)),4+max(1,len(sat))); return ws
def yuzde_blok(ws,n,ilk_sut,son_sut,basliklar):
    yr=5+n+2; ws.cell(yr,1,'Olasılık (%) = 1 / N').font=Font(name='Arial',size=10,bold=True)
    c=ws.cell(yr+1,1,'Silah'); c.font=FB; c.fill=BAS
    for j,h in enumerate(basliklar): c=ws.cell(yr+1,ilk_sut+j,h); c.font=FB; c.fill=BAS; c.alignment=Alignment(horizontal='center',wrap_text=True)
    for i in range(n):
        r=5+i; rr=yr+2+i; ws.cell(rr,1,'=A%d'%r).font=F
        for c_ in range(ilk_sut,son_sut+1):
            col=get_column_letter(c_); x=ws.cell(rr,c_,'=IF(%s%d="","",1/%s%d)'%(col,r,col,r)); x.number_format='0.000%'; x.font=F; x.alignment=Alignment(horizontal='center')
# --- bosslar (wiki metninden)
BOSS=[('Samma',['Giantic Axe (One-handed)','Giantic Axe (Two-handed)','Javana Axe (One-handed)','Javana Axe (Two-handed)']),
      ('Shaula',['Chitin Bow','Scorpion Shield']),('Lesath',['Scorpion Bow']),('Antares',['Scorpion Scythe']),
      ('Hyde',['Sword of the Dead']),('Bone Collector',['Skull hammer']),("Moradon field bossları",['Old War Hammer'])]
def cumle(t,kel):
    tx=M[t][1]; c=[s for s in re.split(r'(?<=[.!?])\s+',tx) if re.search(kel,s)]; return ' '.join(c)[:300]
sat=[[b,t,TUR[L[t][0]],cumle(t,r"düş|görev|Gem|fragment|Chest|Box|Trophy"),URL(t)] for b,ts in BOSS for t in ts]
sayfa('Boss Dropları','Bosslardan düşen silahlar',['Boss','Silah','Tür','Wiki açıklaması (kaynak cümlesi)','Wiki sayfası'],sat,[22,26,26,70,55])
# --- gemler
GEM=['Silvery Gem','Red Gem','Blue Gem','Yellow Gem','Black Gem','Green Gem','Abyss Gem']
gs=[[t,TUR[L[t][0]]]+[v.get(g) for g in GEM]+[URL(t)] for t,v in sorted(K.items()) if any(g in v for g in GEM)]
ws=sayfa('Gem Dropları','Gemlerden çıkan silahlar — değerler "1/N" içindeki N',['Silah','Tür']+[g+' (1/N)' for g in GEM]+['Wiki sayfası'],gs,[24,26,11,11,11,11,11,11,11,55],ortala=range(3,10))
yuzde_blok(ws,len(gs),3,9,GEM)
ws.cell(5+2*len(gs)+5,1,'Not: Juraid Mountain gemleri (Silvery…Green) JR etkinliğinden; Abyss Gem, Abyss zindanından ve Border Defense War etkinliğinden kazanılır (wiki).').font=Font(name='Arial',size=9,italic=True)
# --- fragmentler
FR=['Fragment of Avarice','Dark Fragment of Greed','Fragment of Jealousy','Dark Fragment of Envy','Fragment of Leechery','Dark Fragment of Lust','Fragment of Sloth','Dark Fragment of Sloth','Fragment of Rage','Dark Fragment of Wrath','Fragment of Gluttony','Dark Fragment of Gluttony','Fragment of Arrogance','Dark Fragment of Pride']
fs=[[t,TUR[L[t][0]]]+[v.get(f) for f in FR]+[URL(t)] for t,v in sorted(K.items()) if any(f in v for f in FR)]
ws=sayfa('Fragment Dropları','Fragmentlerden (Bifrost taşları) çıkan silahlar — değerler "1/N" içindeki N',['Silah','Tür']+[f+' (1/N)' for f in FR]+['Wiki sayfası'],fs,[18,24]+[10]*14+[50],ortala=range(3,17))
for j in range(3,17): ws.cell(4,j).alignment=Alignment(horizontal='center',vertical='center',wrap_text=True,text_rotation=0)
ws.row_dimensions[4].height=58
yuzde_blok(ws,len(fs),3,16,FR)
ws.cell(5+2*len(fs)+5,1,"Not: Elysium ve Garp sayfaları \"Fragment of Gluttony ve Arrogance hariç\" diyor, ama o fragmentlerin wiki tablolarında yer alıyorlar; tablo değerleri alındı.").font=Font(name='Arial',size=9,italic=True)
# --- listeye alinmayanlar (otomatik siniflama)
alinan=set(t for _,ts in BOSS for t in ts)|set(K)
def neden(t):
    tx=M[t][1]
    if t.endswith('(selfname)'): return 'Under the Castle (UTC) sürümü'
    if tx.startswith("UTC'den düşen versiyonu için") or tx.startswith('Two-handed versiyonu için'): return 'Wiki kaynağı yazmıyor (UTC sürümü ayrı sayfada)'
    for kel,ad in [(r"Under the Castle",'Under the Castle (UTC)'),(r"görev",'Görev ödülü'),(r"Garges|Shenlong|Gold Dragon Egg|Monster Summon Staff|Bloody silahlar|yıl dönümü|Ruler of the Legend|etkinli",'Özel seri / etkinlik / satıştan kalkmış'),
                   (r"Hepa|Exceptional|gelişmiş versiyonu|Shozin",'Hepa / Exceptional (üretim, yükseltme)'),(r"materyal|birleştir",'Üretim (materyal birleştirme)'),(r"Weapon Merchant",'NPC satışı / normal moblar'),
                   (r"Moradon'daki çoğu mob|moblar|Gargoyle|Harpy|Lycan",'Normal moblar'),(r"Treasure Chest|Supply Box|Trophy",'Sandık / kutu'),(r"elde edilemez|elde edilememekte",'Oyunda elde edilemiyor')]:
        if re.search(kel,tx): return ad
    return 'Wiki kaynağı yazmıyor'
hs=sorted([[neden(t),t,TUR[L[t][0]],M[t][1][:220],URL(t)] for t in L if t not in alinan])
sayfa('Listeye Alınmayanlar','Boss / gem / fragment dışı kaynaklı silahlar',['Neden (wiki metninden)','Silah','Tür','Wiki açıklaması','Wiki sayfası'],hs,[30,28,26,70,55])
# --- ozet
ws=wb['Sheet']; ws.title='Özet'; ws['A1']='KOWiki silah drop listesi — özet'; ws['A1'].font=FT
ws['A2']='Kaynak: wiki.korehberi.com (KOWiki) — 15 silah kategorisinde 276 sayfa + 21 gem/fragment sayfası tarandı, 28 Kasım 2026.'; ws['A2'].font=Font(name='Arial',size=9,italic=True,color='595959')
for j,h in enumerate(['Sayfa','Kayıt sayısı','Açıklama'],1): c=ws.cell(4,j,h); c.font=FB; c.fill=BAS
oz=[('Boss Dropları',"=COUNTA('Boss Dropları'!B5:B500)",'Silahı düşüren boss wiki metninde adıyla geçenler'),
    ('Gem Dropları',"=COUNTA('Gem Dropları'!A5:A%d)"%(4+len(gs)),'Juraid Mountain gemleri + Abyss Gem'),
    ('Fragment Dropları',"=COUNTA('Fragment Dropları'!A5:A%d)"%(4+len(fs)),'14 fragment (7 normal + 7 Bifrost "Dark")'),
    ('Listeye Alınmayanlar',"=COUNTA('Listeye Alınmayanlar'!B5:B500)",'UTC, görev, etkinlik, Hepa/Exceptional, üretim, NPC/normal mob, kutu')]
for i,r in enumerate(oz):
    for j,v in enumerate(r,1): x=ws.cell(5+i,j,v); x.font=F; x.border=KEN
ws['A11']='Not: Bir silah birden fazla kaynakta olabilir (ör. Shard, Graham: gem + fragment + sandık). Hepa\'s / Exceptional sürümler ayrıca üretimle elde edilir.'; ws['A11'].font=Font(name='Arial',size=9,italic=True)
ws.column_dimensions['A'].width=24; ws.column_dimensions['B'].width=14; ws.column_dimensions['C'].width=70
wb.save('/home/user/Koray/docs/silahlar_drop_listesi.xlsx'); print(len(sat),len(gs),len(fs),len(hs))
import collections; print(collections.Counter(r[0] for r in hs))
