import json, re, urllib.parse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
L=json.load(open('liste.json')); I=json.load(open('ilk.json')); G=json.load(open('gemfrag.json'))
TUR={'Earring':'Küpe','Necklace':'Kolye','Ring':'Yüzük','Belt':'Kemer'}
URL=lambda t:'https://wiki.korehberi.com'+L[t][1]
F=Font(name='Arial',size=10); FB=Font(name='Arial',size=10,bold=True,color='FFFFFF'); FT=Font(name='Arial',size=14,bold=True)
BAS=PatternFill('solid',fgColor='1F3864'); ALT=PatternFill('solid',fgColor='EEF2F8')
ince=Side(style='thin',color='BFBFBF'); KEN=Border(left=ince,right=ince,top=ince,bottom=ince)
wb=Workbook()
def sayfa(ad,baslik,basliklar,satirlar,genislik,yuzde_sut=()):
    ws=wb.create_sheet(ad); ws['A1']=baslik; ws['A1'].font=FT
    ws['A2']='Kaynak: wiki.korehberi.com (KOWiki), 28 Kasım 2026 itibarıyla. Resmî Knight Online verisidir; özel sunucularda farklı olabilir.'; ws['A2'].font=Font(name='Arial',size=9,italic=True,color='595959')
    for j,h in enumerate(basliklar,1):
        c=ws.cell(4,j,h); c.font=FB; c.fill=BAS; c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True); c.border=KEN
    for i,r in enumerate(satirlar):
        for j,v in enumerate(r,1):
            c=ws.cell(5+i,j,v); c.font=F; c.border=KEN; c.alignment=Alignment(vertical='top',wrap_text=True)
            if i%2: c.fill=ALT
            if isinstance(v,str) and v.startswith('https://'): c.hyperlink=v; c.font=Font(name='Arial',size=10,color='0563C1',underline='single')
            if j in yuzde_sut: c.number_format='0.000%'
    for j,w in enumerate(genislik,1): ws.column_dimensions[get_column_letter(j)].width=w
    ws.freeze_panes='A5'; ws.auto_filter.ref='A4:%s%d'%(get_column_letter(len(basliklar)),4+len(satirlar))
    return ws
# 1) bosslar
BOSS=[('Troll King',['Agate Earring','Bronze Earring','Elf-Metal Earring','Golden Earring','Opal Earring','Platinum Earring','Secret-Silver Earring','Silver Earring','White-Silver Earring','Agate Ring','Platinum Ring']),
 ('Deruvish Founder',['Agate Ring','Crystal Ring','Diamond Ring','Elf Ring','Emerald Ring','Gold Ring','Opal Ring','Platinum Ring','Ruby Ring','Silver Ring','Iron Necklace']),
 ('Snake Queen',['Amulet of Curse','Amulet of Dexterity','Amulet of Goddess','Amulet of Health','Amulet of Intelligence','Amulet of Strength','Black Dragon Necklace','Blue Dragon Necklace','Red Dragon Necklace','White Dragon Necklace','Green Dragon Amulet','Crystal Necklace','Elemental Necklace','Iron Necklace','Crystal Belt','Skeleton Belt']),
 ('Talos',['Cleric Earring','Crystal Earring','Belt of Strength','Bronze Belt','Crystal Belt','Glass Belt','Iron Belt','Skeleton Belt']),
 ('Harpy Queen',['Mage Earring','Rogue Earring','Warrior Earring']),
 ('Isiloon',['Mage Earring','Rogue Earring','Warrior Earring','Iron Necklace','Iron Belt']),
 ('Felankor',['Mage Earring','Rogue Earring','Warrior Earring','Iron Necklace','Iron Belt','Elf Belt','Ring of the Felankor']),
 ('Attila',['Elemental Pendant','Priest Pendant','Warrior Pendant']),
 ('Lobo',['Lobo Pendant']),('Lupus',['Lupus Pendant']),('Lycaon',['Lycaon Pendant']),
 ('Duke',['Ring of Courage']),('Bach',['Ring of Life']),('Bishop',['Ring of Magic']),
 ('Kekurikekukaka',['Kekuri Ring','Kekuri Belt'])]
def not_(t):
    m=I[t][1]; ek=[]
    if 'Accessory box' in m: ek.append('Accessory box')
    if 'Forgotten Accessory Box' in m: ek.append('Forgotten Accessory Box')
    if 'Gem' in m and t not in ('Iron Belt',): ek.append('Juraid Mountain gemleri')
    if 'Trophy of bloody battle' in m: ek.append('Trophy of bloody battle')
    return ', '.join(ek)
sat=[]
for b,ts in BOSS:
    for t in ts: sat.append([b,t,TUR[L[t][0]],not_(t),URL(t)])
sayfa('Boss Dropları','Bosslardan düşen takılar',['Boss','Takı','Tür','Başka kaynak (wiki)','Wiki sayfası'],sat,[20,28,10,38,55])
# 2) Old serisi
old=sorted(t for t in I if t.startswith('Old '))
sayfa('Monster Stone (Old)',"Monster's Stone bosslarından düşen \"Old\" takılar",['Takı','Tür','Başka kaynak (wiki)','Wiki sayfası'],
      [[t,TUR[L[t][0]],'Accessory box, Forgotten Accessory Box',URL(t)] for t in old],[30,10,38,55])
# 3) gemler
GEM=['Silvery Gem','Red Gem','Blue Gem','Yellow Gem','Black Gem','Green Gem']
gsat=[]
for t,v in sorted(G.items()):
    if t in ('Flame Ring','Foverin','Imir Ring','Shio Tears'): continue
    d={g:int(r.split('/')[1]) for g,_,r in v}
    gsat.append([t,TUR[L[t][0]]]+[d.get(g) for g in GEM]+['Red Gem tablosunda "Lillime\'s Enticement" adıyla 1/1000' if t=="Lillime's Earring" else '',URL(t)])
gemli=[t for t,(k,m) in I.items() if 'Gem' in m and 'Juraid' in m and t not in G and not t.startswith('Old ')]
for t in sorted(gemli): gsat.append([t,TUR[L[t][0]]]+[None]*6+['Item sayfası gemlerden çıktığını söylüyor; gem tablolarında oranı yok',URL(t)])
ws=sayfa('Gem Dropları','Juraid Mountain gemlerinden çıkan takılar — değerler "1/N" içindeki N',['Takı','Tür']+[g+' (1/N)' for g in GEM]+['Not','Wiki sayfası'],gsat,[26,10,12,12,12,12,12,12,40,55])
for r in range(5,5+len(gsat)):
    for c in range(3,9): ws.cell(r,c).number_format='#,##0'; ws.cell(r,c).alignment=Alignment(horizontal='center')
# yuzde karsiliklari
n=len(gsat); yr=5+n+2
ws.cell(yr,1,'Olasılık (%) = 1 / N').font=Font(name='Arial',size=10,bold=True)
for j,g in enumerate(GEM): c=ws.cell(yr+1,3+j,g); c.font=FB; c.fill=BAS; c.alignment=Alignment(horizontal='center',wrap_text=True)
ws.cell(yr+1,1,'Takı').font=FB; ws.cell(yr+1,1).fill=BAS
for i in range(n):
    r=5+i; rr=yr+2+i; ws.cell(rr,1,'=A%d'%r).font=F
    for c in range(3,9):
        col=get_column_letter(c); x=ws.cell(rr,c,'=IF(%s%d="","",1/%s%d)'%(col,r,col,r)); x.number_format='0.000%'; x.font=F; x.alignment=Alignment(horizontal='center')
# 4) fragmentler
FR=['Fragment of Avarice','Dark Fragment of Greed','Fragment of Jealousy','Dark Fragment of Envy','Fragment of Leechery','Dark Fragment of Lust','Fragment of Sloth','Dark Fragment of Sloth','Fragment of Rage','Dark Fragment of Wrath','Fragment of Gluttony','Dark Fragment of Gluttony','Fragment of Arrogance','Dark Fragment of Pride']
fsat=[]
for fr in FR:
    for t in ('Flame Ring','Shio Tears','Imir Ring','Foverin'):
        r=[int(x[2].split('/')[1]) for x in G[t] if x[0]==fr][0]
        fsat.append([fr,('Bifrost' if fr.startswith('Dark') else 'Normal fragment'),t,'Yüzük',r,None,URL(fr)])
ws=sayfa('Fragment Dropları','Fragmentlerden (Bifrost taşları) çıkan takılar',['Fragment','Fragment türü','Takı','Tür','N (1/N)','Olasılık','Fragment wiki sayfası'],fsat,[28,16,14,9,10,11,55])
for i in range(len(fsat)):
    r=5+i; ws.cell(r,5).number_format='#,##0'; c=ws.cell(r,6,'=1/E%d'%r); c.number_format='0.000%'; c.font=F; c.border=KEN
    if i%2: c.fill=ALT
# fragment kaynaklari
FK=[(fr,re.sub(r'^.*?, ','',I.get(fr,('',''))[1]) if fr in I else '') for fr in FR]
# 5) haric
HAR=[('Under the Castle etkinliği',['Ararat Belt',"Pontus's Belt",'Taurus Belt',"Ararat's Pendant","Pontus's Pendant","Taurus's Pendant",'Antalya Ring','Ararat Ring','Kojahan Ring',"Pontus's Ring",'Taurus Ring','Torose Ring']),
     ('Yılbaşı / Sevgililer Günü etkinliği',['Candy Cane Belt','Christmas Cross','Ring of Purity','Saint Valentine Ring']),
     ('Görev ödülü (Legendary / Lemegeton)',['Assassin Earring','Mage Earring (quest)','Priest Earring (quest)','Warrior Earring (quest)','Cleric Pendant','Mage Pendant','Warrior Pendant (quest)','Assassin Ring','Mercenary Ring','Messenger Ring','Priest Ring','Body Belt','Earrings of the Cool-Headed King','Earrings of the Great King','Earrings of the Intelligent King','Earrings of the Wise King','Rings of the Cool-Headed King','Rings of the Great King','Rings of the Intelligent King','Rings of the Wise King']),
     ("Akara's Altar yükseltmesi",sorted(t for t in I if t.startswith("Akara's "))),
     ('Yalnız kutudan',['Fire Belt','Mana Belt']),
     ('Üretim / birleştirme',["Draki's Pendant",'Belt of Quickness']),
     ('Oyunda elde edilemiyor',['Elemental Earring','Fire Earring','Ice Earring','Iron Earring','Lightning Earring','Magic Earring']),
     ('Wiki kaynağı yazmıyor',['Amulet of Magic Power','Necklace of Quickness'])]
hsat=[[k,t,TUR[L[t][0]],URL(t)] for k,ts in HAR for t in ts]
sayfa('Listeye Alınmayanlar','Boss / gem / fragment dışı kaynaklı takılar (istek üzerine ayrıldı)',['Neden','Takı','Tür','Wiki sayfası'],hsat,[34,32,10,55])
# ozet
ws=wb['Sheet']; ws.title='Özet'; ws['A1']='KOWiki takı drop listesi — özet'; ws['A1'].font=FT
ws['A2']='Kaynak: wiki.korehberi.com (KOWiki) — 222 takı sayfası + 21 gem/fragment sayfası tarandı, 28 Kasım 2026.'; ws['A2'].font=Font(name='Arial',size=9,italic=True,color='595959')
for j,h in enumerate(['Sayfa','Kayıt sayısı','Açıklama'],1): c=ws.cell(4,j,h); c.font=FB; c.fill=BAS
oz=[('Boss Dropları',"=COUNTA('Boss Dropları'!B5:B500)",'Boss başına satır; bir takı birden çok bosstan düşebilir'),
    ('Monster Stone (Old)',"=COUNTA('Monster Stone (Old)'!A5:A500)","Monster's Stone bosslarından düşen Old serisi"),
    ('Gem Dropları',"=COUNTA('Gem Dropları'!A5:A%d)"%(4+len(gsat)),'Gemler Juraid Mountain etkinliğinden kazanılır (wiki)'),
    ('Fragment Dropları',"=COUNTA('Fragment Dropları'!A5:A500)",'4 yüzük × 14 fragment'),
    ('Listeye Alınmayanlar',"=COUNTA('Listeye Alınmayanlar'!B5:B500)",'UTC, bayram etkinlikleri, görev, Akara, kutu, üretim')]
for i,(a,b,c_) in enumerate(oz):
    for j,v in enumerate((a,b,c_),1): x=ws.cell(5+i,j,v); x.font=F; x.border=KEN
ws.column_dimensions['A'].width=24; ws.column_dimensions['B'].width=14; ws.column_dimensions['C'].width=60
ws['A12']='Fragmentlerin düştüğü yer (wiki)'; ws['A12'].font=Font(name='Arial',size=11,bold=True)
for i,fr in enumerate(FR):
    m=I.get(fr)
import json as _j
FRI={}
for fr in FR:
    f='sayfa/'+re.sub(r'[^A-Za-z0-9]+','_',fr)+'.html'; s=open(f,encoding='utf-8').read(); i=s.find('mw-parser-output')
    import html as H; tx=H.unescape(re.sub(r'<[^>]+>','',s[i:i+600])).replace('mw-parser-output">','').strip().split('\n')[0]; FRI[fr]=tx
for i,fr in enumerate(FR):
    ws.cell(13+i,1,fr).font=F; ws.cell(13+i,3,FRI[fr]).font=F
wb.move_sheet('Özet',-5)
wb.save('/home/user/Koray/docs/takilar_drop_listesi.xlsx'); print(len(sat),len(old),len(gsat),len(fsat),len(hsat))
