// OLYMPOS-KO · 1298 Divine paket icerik penceresi — TEK BASINA paket (OlymposDivineIcerik1298). Olculer: arayuz/25-divine.md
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
            "Switch Premium Voucher\nValkrie Armor Voucher\nAlsaydes [Fairy] Voucher\nStar Aura Voucher\nSolar Tattoo Voucher\n" +
            "2x Patho's Magic Glove Voucher\nVip Bag Voucher\nMagic Bag Voucher\n500x HP/MP Potion\n" +
            "1x2000HP/400Ac/Attack Scroll / NP Scroll / 1xSpeed Scroll\n1xGenie Spirit (24h) / 1xHyper Noah(10h) / Exp Scroll(10h)\n\n" +
            "info : Normal Price of the Package is 9550 Cash.\n\nOnce the items are exchanged, the 30-day period will begin.\n" +
            "You can exchange it by pressing the Exchange button.";

        public UnityEvent onClose = new UnityEvent();

        void Awake() { if (closeButton != null) closeButton.onClick.AddListener(Kapat); ZeminiUygula(); }
        void Start() { if (!acilistaGoster) { gameObject.SetActive(false); return; } Ac(denemeBaslik, null, denemeSaat, denemeIcerik); }
        void OnValidate() { ZeminiUygula(); }
        void ZeminiUygula() { if (background != null) background.color = new Color(0f, 0f, 0f, SiyahAlfa(gecirgenlikLineer)); }

        /// <summary>Pencereyi acar. icerik: satirlar \n ile; uzun satirlar pencere genisliginde kendiliginden kayar (orijinaldeki gibi).</summary>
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

        /// <summary>Olculen lineer gecirgenlikten projenin renk uzayina gore siyah Image alfasi.</summary>
        public static float SiyahAlfa(float t)
        {
            t = Mathf.Clamp01(t);
            return QualitySettings.activeColorSpace == ColorSpace.Linear ? 1f - t : 1f - Mathf.Pow(t, 1f / 2.2f);
        }
    }
}
