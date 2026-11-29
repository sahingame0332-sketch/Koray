# 25 · Divine paketi (Power Up Store › Package › Full Package Divine)

Kullanıcı isteği: "Bundle" yerine **Divine**. Kaynak: 3 görüntü — Package sayfası (kart), karta tıklayınca açılan içerik penceresi,
envanterde paket açılınca çıkan Exchange penceresi (824×904 kırpıntı). İlk ikisinde yüz kamerası var: depoya yalnız mağaza bölgesi (x 272–2409) kırpılarak kondu.
Paketler: `OlymposDivineIcerik1298`, `OlymposDivineExchange1298` (tek başına); Power Up Store kart örneği "Full Package Divine [NO TRADE]".
Araçlar `araclar/divine/` (`punto.py`, `icerik.py`, `exchange.py`, `paket.py`), sprite + ölçüler `kaynak/divine/`.
Önizlemeler `onizlemeler/divine_*_onizleme.png` — içerik 3.2/255 (mağaza bölgesi), Exchange 2.4/255.

## İçerik penceresi
- (833,196) 681×924. Arka plan = Package sayfası (s08 ile fark 0.0) → gövde ölçüldü: lineer O = 0.0173·B (kart yazısı altında 0.019) → **alfa 0.983** (lineer).
- Krom: ayırıcı çizgi y 1042–1043 (x 845–1499), Close (846,1055) 153×60 (kırmızı yazı, orijinal piksel). İkon yuvası (836,199) 103×102.
- Yazılar (piksel karşılaştırma, hizalama aramalı): başlık Liberation Sans **Bold 34** kontur 2; Store Item LB 25 `#F5D01A`;
  Item Hour(s) **Regular 32 + 1 px yapay kalınlık** `#E01809`; içerik/notlar **Regular 27 + 1 px yapay kalınlık** + kontur 1, `#F1DDDD`,
  satır adımı 31 px (ilk satır üstü y 423), ortalı (x 1174). Yapay kalınlık: hata 28 → 19 (Regular), Bold 25/26: 38/34.

## Exchange penceresi
- 824 genişlik, çerçeve üst/sol/sağ bronz; alt kenar ve ekrandaki konum kırpıntıda yok → alt kenar üstün aynası (920 yükseklik), ekranda ortalı (varsayım).
- 5×4 yuva (140,255,370,485,600) × (128,243,358,474), 106×106, adım 115; halka 20 yuvanın medyanı. Adet LB 26 `#F9E5E3`, sağ-alt (x+100, y+99).
- Exchange (303,696) 229×53, Close (304,752) 228×52. Paket ikonu (366,808) 104×96.
- **Saydamlık tahmin:** pencere altında NPC adları ~(30,41,45); #A6E3F9 varsayımıyla lineer geçirgenlik R/G/B 0.032/0.030/0.029 → alfa ≈ 0.97.
  Kesinleştirmek için pencere kapalıyken aynı sahnenin görüntüsü gerekli.
- Unity'de denenmedi.
