"""Divine paketlerinin Unity kaynaklari: OlymposDivineIcerik1298 + OlymposDivineExchange1298. Calisma klasoru: scratch divine (sprite'lar)."""
import os, shutil, json
from PIL import Image
import numpy as np
A='/home/user/Koray/arayuz/unity_kaynak/Assets'; LS='/usr/share/fonts/truetype/liberation/'
src=open(A+'/OlymposItemRemove1298/Editor/OlymposItemRemoveBuilder.cs').read()
bas=src.index('        [MenuItem('); yard=src.index('        // ---------------------------------------------------------------- yardimcilar')
def builder(P,menu,klasor,govde):
    s=src[:bas]+govde+src[yard:]
    s=s.replace('OlymposItemRemoveBuilder','Olympos%sBuilder'%P).replace('"OlymposItemRemove1298"','"%s"'%klasor)
    s=s.replace('// OLYMPOS-KO · 1298 Item Remove penceresi — kurucu (sadece Editor)','// OLYMPOS-KO · 1298 %s — kurucu (sadece Editor)'%P)
    s=s.replace('// Menu: OLYMPOS > 1298 > Item Remove Penceresi Oluştur.  Olculer: arayuz/22-item-remove.md (ekran pikseli, sol-ust).','// Menu: OLYMPOS > 1298 > %s Oluştur.  Olculer: arayuz/25-divine.md (ekran pikseli, sol-ust).'%menu)
    return s
YARD='''
        static GameObject Bos(GameObject parent, string name, float x, float y, float w, float h)
        {
            var go = new GameObject(name, typeof(RectTransform));
            if (parent != null) { Place(go, parent, x, y, w, h); return go; }
            var rt = (RectTransform)go.transform;
            rt.anchorMin = rt.anchorMax = rt.pivot = new Vector2(0.5f, 0.5f); rt.sizeDelta = new Vector2(w, h);
            rt.anchoredPosition = new Vector2(x + w * 0.5f - EW * 0.5f, EH * 0.5f - (y + h * 0.5f));
            return go;
        }

        /// <summary>Yapay kalinlik (ayni renk ince kontur) + koyu kontur — olculdu (Regular + 1 px).</summary>
        static void Kalin(Text t, bool sahte, float koyu)
        {
            if (sahte) { var o = t.gameObject.AddComponent<Outline>(); o.effectColor = t.color; o.effectDistance = new Vector2(0.6f, -0.6f); }
            if (koyu > 0f) { var o2 = t.gameObject.AddComponent<Outline>(); o2.effectColor = new Color(20f / 255f, 16f / 255f, 16f / 255f, 1f); o2.effectDistance = new Vector2(koyu, -koyu); }
        }

        static Image Ikon(GameObject parent, string ad, float x, float y, float w, float h)
        {
            var img = Img(parent, ad, null, x, y, w, h); img.preserveAspect = true; img.enabled = false; return img;
        }

'''
def renk(P): return '''        /// <summary>Olculen lineer gecirgenlikten projenin renk uzayina gore siyah Image alfasi.</summary>
        public static float SiyahAlfa(float t)
        {
            t = Mathf.Clamp01(t);
            return QualitySettings.activeColorSpace == ColorSpace.Linear ? 1f - t : 1f - Mathf.Pow(t, 1f / 2.2f);
        }
'''
# ---------------- 1) icerik penceresi
P1='DivineIcerik'; K1=A+'/OlymposDivineIcerik1298'
CS1='''// OLYMPOS-KO · 1298 Divine paket icerik penceresi — TEK BASINA paket (OlymposDivineIcerik1298). Olculer: arayuz/25-divine.md
// Power Up Store'da paket kartina tiklayinca acilir: ikon, baslik ("Full Package Divine [NOTRADE]"), "Store Item", "Item Hour(s):N",
// icerik listesi + bilgi notlari, Close. Govde duz siyah, LINEER gecirgenlik 0.017 (alfa 0.983, olculdu).
using UnityEngine;
using UnityEngine.Events;
using UnityEngine.UI;

namespace Olympos.UI
{
    [DisallowMultipleComponent]
    [AddComponentMenu("OLYMPOS/1298/Divine/Divine Icerik Penceresi")]
    public class OlymposDivineIcerikPenceresi : MonoBehaviour
    {
        [Header("Zemin (lineer gecirgenlik, olculdu 0.017)")]
        public Image background;
        [Range(0f, 1f)] public float gecirgenlikLineer = 0.017f;

        [Header("Parcalar")]
        public Image ikon;
        public Text baslikText, storeText, saatText, icerikText;
        public Button closeButton;

        [Header("Deneme")]
        public bool acilistaGoster = true;
        public string denemeBaslik = "Full Package Divine [NOTRADE]";
        public int denemeSaat = 8640;
        [TextArea(8, 20)] public string denemeIcerik =
            "Switch Premium Voucher\\nValkrie Armor Voucher\\nAlsaydes [Fairy] Voucher\\nStar Aura Voucher\\nSolar Tattoo Voucher\\n" +
            "2x Patho's Magic Glove Voucher\\nVip Bag Voucher\\nMagic Bag Voucher\\n500x HP/MP Potion\\n" +
            "1x2000HP/400Ac/Attack Scroll / NP Scroll / 1xSpeed Scroll\\n1xGenie Spirit (24h) / 1xHyper Noah(10h) / Exp Scroll(10h)\\n\\n" +
            "info : Normal Price of the Package is 9550 Cash.\\n\\nOnce the items are exchanged, the 30-day period will begin.\\n" +
            "You can exchange it by pressing the Exchange button.";

        public UnityEvent onClose = new UnityEvent();

        void Awake() { if (closeButton != null) closeButton.onClick.AddListener(Kapat); ZeminiUygula(); }
        void Start() { if (!acilistaGoster) { gameObject.SetActive(false); return; } Ac(denemeBaslik, null, denemeSaat, denemeIcerik); }
        void OnValidate() { ZeminiUygula(); }
        void ZeminiUygula() { if (background != null) background.color = new Color(0f, 0f, 0f, SiyahAlfa(gecirgenlikLineer)); }

        /// <summary>Pencereyi acar. icerik: satirlar \\n ile; uzun satirlar pencere genisliginde kendiliginden kayar (orijinaldeki gibi).</summary>
        public void Ac(string baslik, Sprite paketIkonu, int saat, string icerik)
        {
            if (baslikText != null) baslikText.text = baslik;
            if (storeText != null) storeText.text = "Store Item";
            if (saatText != null) saatText.text = "Item Hour(s):" + saat;
            if (icerikText != null) icerikText.text = icerik;
            if (ikon != null) { ikon.sprite = paketIkonu; ikon.enabled = paketIkonu != null; }
            gameObject.SetActive(true); transform.SetAsLastSibling();
        }

        public void Kapat() { gameObject.SetActive(false); onClose.Invoke(); }

'''+renk(P1)+'''    }
}
'''
G1='''        [MenuItem("OLYMPOS/1298/Divine İçerik Penceresi Oluştur")]
        public static void Build()
        {
            Root = FindRoot();
            Tex("divine_icerik_pencere");
            AssetDatabase.Refresh();
            var lb = AssetDatabase.LoadAssetAtPath<Font>(Root + "/Fonts/LiberationSans-Bold.ttf");
            var lr = AssetDatabase.LoadAssetAtPath<Font>(Root + "/Fonts/LiberationSans-Regular.ttf");
            // pencere (833,196) 682 x 924 — telefon 2712x1220 ekran pikseli
            const float X = 833, Y = 196;
            var go = Bos(null, "DivineIcerik_1298", X, Y, 681, 924);
            var p = go.AddComponent<OlymposDivineIcerikPenceresi>();
            var bg = Img(go, "Background", null, 0, 0, 681, 924); bg.raycastTarget = true; p.background = bg;
            bg.color = new Color(0f, 0f, 0f, OlymposDivineIcerikPenceresi.SiyahAlfa(p.gecirgenlikLineer));
            Img(go, "Krom", "divine_icerik_pencere", 0, 0, 681, 924);
            p.ikon = Ikon(go, "Ikon", 836 - X, 199 - Y, 103, 102);
            // baslik: LB 34 #FCE6E6 kontur 2 (ust 208); Store Item: LB 25 #F5D01A (ust 248); saat: LR 32 #E01809 sahte+1 (ust 335)
            p.baslikText = Txt(go, "Baslik", "Full Package Divine [NOTRADE]", 950 - X - 2, 202 - Y, 560, 42, lb, 34, Hex("#FCE6E6"), TextAnchor.MiddleLeft); Kalin(p.baslikText, false, 2f);
            p.storeText = Txt(go, "StoreItem", "Store Item", 950 - X - 1, 243 - Y, 300, 30, lb, 25, Hex("#F5D01A"), TextAnchor.MiddleLeft); Kalin(p.storeText, false, 2f);
            p.saatText = Txt(go, "Saat", "Item Hour(s):8640", 847 - X - 1, 329 - Y, 400, 42, lr, 32, Hex("#E01809"), TextAnchor.MiddleLeft); Kalin(p.saatText, true, 1f);
            // icerik + notlar: LR 27 #F1DDDD, sahte kalinlik + kontur 1, ortali, satir adimi 31 px (ilk satir ust 423), kayma genisligi 664
            var ic = Txt(go, "Icerik", "", 341 - 332, 416 - Y, 664, 620, lr, 27, Hex("#F1DDDD"), TextAnchor.UpperCenter);
            ic.horizontalOverflow = HorizontalWrapMode.Wrap; ic.lineSpacing = 1f; Kalin(ic, true, 1f); p.icerikText = ic;
            p.closeButton = Hit(go, "Btn_Close", 846 - X, 1055 - Y, 153, 60);
            SaveAndPlace(go, "DivineIcerik_1298");
        }
'''+YARD
# ---------------- 2) exchange penceresi
P2='DivineExchange'; K2=A+'/OlymposDivineExchange1298'
CS2='''// OLYMPOS-KO · 1298 Divine Exchange penceresi — TEK BASINA paket (OlymposDivineExchange1298). Olculer: arayuz/25-divine.md
// Paket (Full Package Divine) envanterden acilinca: 5 x 4 = 20 odul yuvasi (ikon + adet), Exchange / Close, altta paketin ikonu.
// Govde siyah, LINEER gecirgenlik ~0.030 (alfa ~0.97) — TAHMIN (arkadaki NPC adlarindan); kapali sahne goruntusuyle kesinlestirilecek.
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Events;
using UnityEngine.UI;

namespace Olympos.UI
{
    [System.Serializable] public class OlymposDivineOdul { public Sprite ikon; public int adet = 1; }

    [DisallowMultipleComponent]
    [AddComponentMenu("OLYMPOS/1298/Divine/Divine Exchange Penceresi")]
    public class OlymposDivineExchangePenceresi : MonoBehaviour
    {
        [Header("Zemin (lineer gecirgenlik; tahmin 0.030)")]
        public Image background;
        [Range(0f, 1f)] public float gecirgenlikLineer = 0.030f;

        [Header("Yuvalar (20) ve dugmeler")]
        public Image[] yuvaIkonlari = new Image[20];
        public Text[] yuvaAdetleri = new Text[20];
        public Image paketIkonu;
        public Text paketAdedi;
        public Button exchangeButton, closeButton;

        [Header("Deneme")]
        public bool acilistaGoster = true;

        [Header("Olaylar")]
        public UnityEvent onExchange = new UnityEvent();
        public UnityEvent onClose = new UnityEvent();

        void Awake()
        {
            if (exchangeButton != null) exchangeButton.onClick.AddListener(() => onExchange.Invoke());
            if (closeButton != null) closeButton.onClick.AddListener(Kapat);
            ZeminiUygula();
        }
        void Start()
        {
            if (!acilistaGoster) { gameObject.SetActive(false); return; }
            // orijinaldeki adetler (ikonlar oyun verisi: bos)
            int[] ad = { 1,1,1,1,1, 1,1,1,1,30, 30,30,30,20,10, 10,10,10,500,500 };
            var l = new List<OlymposDivineOdul>(); foreach (var a in ad) l.Add(new OlymposDivineOdul { adet = a });
            Ac(null, l);
        }
        void OnValidate() { ZeminiUygula(); }
        void ZeminiUygula() { if (background != null) background.color = new Color(0f, 0f, 0f, SiyahAlfa(gecirgenlikLineer)); }

        /// <summary>Pencereyi paket ikonu ve odullerle acar (en cok 20). Adet 0 ise yuva bos.</summary>
        public void Ac(Sprite paket, IList<OlymposDivineOdul> oduller)
        {
            for (int i = 0; i < yuvaIkonlari.Length; i++)
            {
                var o = (oduller != null && i < oduller.Count) ? oduller[i] : null;
                if (yuvaIkonlari[i] != null) { yuvaIkonlari[i].sprite = o != null ? o.ikon : null; yuvaIkonlari[i].enabled = o != null && o.ikon != null; }
                if (i < yuvaAdetleri.Length && yuvaAdetleri[i] != null) yuvaAdetleri[i].text = (o != null && o.adet > 0) ? o.adet.ToString() : "";
            }
            if (paketIkonu != null) { paketIkonu.sprite = paket; paketIkonu.enabled = paket != null; }
            if (paketAdedi != null) paketAdedi.text = "1";
            gameObject.SetActive(true); transform.SetAsLastSibling();
        }

        public void Kapat() { gameObject.SetActive(false); onClose.Invoke(); }

'''+renk(P2)+'''    }
}
'''
G2='''        [MenuItem("OLYMPOS/1298/Divine Exchange Penceresi Oluştur")]
        public static void Build()
        {
            Root = FindRoot();
            Tex("divine_exchange_pencere");
            AssetDatabase.Refresh();
            var lb = AssetDatabase.LoadAssetAtPath<Font>(Root + "/Fonts/LiberationSans-Bold.ttf");
            // pencere 824 x 920 (kaynak kirpinti 824 x 904 + alt kenar); konum ekranda ortali (kaynakta konum gorunmuyordu)
            const float W = 824, H = 920;
            var go = Bos(null, "DivineExchange_1298", (EW - W) * 0.5f, (EH - H) * 0.5f, W, H);
            var p = go.AddComponent<OlymposDivineExchangePenceresi>();
            var bg = Img(go, "Background", null, 0, 0, W, H); bg.raycastTarget = true; p.background = bg;
            bg.color = new Color(0f, 0f, 0f, OlymposDivineExchangePenceresi.SiyahAlfa(p.gecirgenlikLineer));
            int[] xs = { 140, 255, 370, 485, 600 }, ys = { 128, 243, 358, 474 };
            for (int r = 0; r < 4; r++) for (int k = 0; k < 5; k++)
            {
                int i = r * 5 + k;
                p.yuvaIkonlari[i] = Ikon(go, "Yuva_" + i, xs[k] + 6, ys[r] + 6, 94, 94);
            }
            Img(go, "Krom", "divine_exchange_pencere", 0, 0, W, H);
            for (int r = 0; r < 4; r++) for (int k = 0; k < 5; k++)
            {
                int i = r * 5 + k;
                // adet: LB 26 #F9E5E3 koyu kontur, yuvanin sag-alt ic kosesine yasli (x+100, y+99)
                var t = Txt(go, "Adet_" + i, "", xs[k] + 6, ys[r] + 66, 95, 36, lb, 26, Hex("#F9E5E3"), TextAnchor.LowerRight);
                Kalin(t, false, 1f); p.yuvaAdetleri[i] = t;
            }
            p.paketIkonu = Ikon(go, "PaketIkonu", 366, 808, 104, 96);
            var pa = Txt(go, "PaketAdedi", "1", 366, 870, 100, 36, lb, 26, Hex("#F9E5E3"), TextAnchor.LowerRight); Kalin(pa, false, 1f); p.paketAdedi = pa;
            p.exchangeButton = Hit(go, "Btn_Exchange", 303, 696, 229, 53);
            p.closeButton = Hit(go, "Btn_Close", 304, 752, 228, 52);
            SaveAndPlace(go, "DivineExchange_1298");
        }
'''+YARD
# sprite: exchange alt kenari ekle (904 -> 920)
e=np.asarray(Image.open('divine_exchange_pencere.png')).copy()
alt=np.zeros((16,e.shape[1],4),np.uint8); alt[:,:6]=e[400:416,:6]; alt[:,818:]=e[400:416,818:]; alt[-4:]=e[0:4][::-1]
Image.fromarray(np.concatenate([e,alt],0)).save('divine_exchange_pencere_920.png')
BEN1='''OLYMPOS-KO · 1298 — Divine paket içerik penceresi (tek başına paket)
Menü: OLYMPOS > 1298 > Divine İçerik Penceresi Oluştur -> Prefabs/DivineIcerik_1298, ortak Canvas "OlymposOyunIciCanvas (2712x1220)".
Pencere 681 x 924 (ekranda (833,196)). Zemin düz siyah, LİNEER geçirgenlik 0.017 (alfa 0.983, ölçüldü); Gamma projede eşdeğeri otomatik.
Krom: ayırıcı çizgi + Close düğmesi (orijinal piksel). İkon yuvası 103 x 102 (oyun verisi).
Yazılar: başlık Liberation Sans Bold 34 #FCE6E6 (2 px kontur) · "Store Item" LB 25 #F5D01A · "Item Hour(s):N" Liberation Sans 32 #E01809
  · içerik + notlar Liberation Sans 27 #F1DDDD, ortalı, satır adımı 31 px, genişliğe göre kayar. Gövde yazıları ölçülen 1 px yapay kalınlıkla (Outline aynı renk).
Kullanım: pencere.Ac("Full Package Divine [NOTRADE]", ikon, 8640, "satır1\\nsatır2..."); Close -> onClose.
Referans/: kullanıcının içerik penceresi görüntüsü (yalnız mağaza bölgesi, kırpılmış). "Bundle" yerine "Divine" (kullanıcı isteği).
'''
BEN2='''OLYMPOS-KO · 1298 — Divine Exchange penceresi (tek başına paket)
Menü: OLYMPOS > 1298 > Divine Exchange Penceresi Oluştur -> Prefabs/DivineExchange_1298, ortak Canvas "OlymposOyunIciCanvas (2712x1220)".
Pencere 824 x 920, ekranda ortalı (kaynak kırpıntıda konum ve alt kenar görünmüyordu: alt kenar üst kenarın aynası).
5 x 4 = 20 yuva (106 x 106, adım 115, gri halka + sarı 3 px çerçeve), ikon 94 x 94 içte; adet Liberation Sans Bold 26 #F9E5E3 koyu konturlu, sağ-alt.
Exchange (303,696) 229x53, Close (304,752) 228x52 — yazılarıyla orijinal piksel. Altta paket ikonu (366,808) 104x96.
Zemin siyah, LİNEER geçirgenlik ~0.030 (alfa ~0.97) — TAHMİN: arkadaki NPC adları #A6E3F9 varsayılarak; kapalı sahne görüntüsüyle kesinleştirilmeli.
Kullanım: pencere.Ac(paketIkonu, odulListesi /* (ikon, adet) x 20 */); Exchange -> onExchange, Close -> onClose.
'''
for P,K,CS,G,spr,ben,ref in [(P1,K1,CS1,G1,'divine_icerik_pencere.png',BEN1,'detay_kirp'),(P2,K2,CS2,G2,'divine_exchange_pencere_920.png',BEN2,'exchange')]:
    for d in ['Editor','Scripts','Fonts','Referans','Resources/'+os.path.basename(K)]: os.makedirs(K+'/'+d,exist_ok=True)
    shutil.copy(LS+'LiberationSans-Bold.ttf',K+'/Fonts/'); shutil.copy(LS+'LiberationSans-Regular.ttf',K+'/Fonts/')
    hedef='divine_icerik_pencere.png' if P==P1 else 'divine_exchange_pencere.png'
    shutil.copy(spr,K+'/Resources/'+os.path.basename(K)+'/'+hedef)
    open(K+'/Scripts/Olympos%sPenceresi.cs'%P,'w').write(CS)
    open(K+'/Editor/Olympos%sBuilder.cs'%P,'w').write(builder(P,'Divine İçerik Penceresi' if P==P1 else 'Divine Exchange Penceresi',os.path.basename(K),G))
    open(K+'/BENIOKU.txt','w').write(ben)
# referanslar: yuz kamerasi YOK (icerik: yalniz magaza bolgesi; exchange kirpintisi)
Image.open('detay.jpg').crop((272,0,2409,1220)).save(K1+'/Referans/divine_icerik_referans.jpg',quality=92)
Image.open('paket_sayfa.jpg').crop((272,0,2409,1220)).save(K1+'/Referans/divine_paket_karti_referans.jpg',quality=92)
Image.open('exchange.png').convert('RGB').save(K2+'/Referans/divine_exchange_referans.jpg',quality=92)
print('tamam')
