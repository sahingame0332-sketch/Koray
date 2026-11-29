// OLYMPOS-KO · 1298 Divine Exchange penceresi — TEK BASINA paket (OlymposDivineExchange1298). Olculer: arayuz/25-divine.md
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

        /// <summary>Olculen lineer gecirgenlikten projenin renk uzayina gore siyah Image alfasi.</summary>
        public static float SiyahAlfa(float t)
        {
            t = Mathf.Clamp01(t);
            return QualitySettings.activeColorSpace == ColorSpace.Linear ? 1f - t : 1f - Mathf.Pow(t, 1f / 2.2f);
        }
    }
}
