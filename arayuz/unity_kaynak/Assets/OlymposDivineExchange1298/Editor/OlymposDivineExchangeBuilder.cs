// OLYMPOS-KO · 1298 DivineExchange — kurucu (sadece Editor)
// Menu: OLYMPOS > 1298 > Divine Exchange Penceresi Oluştur.  Olculer: arayuz/25-divine.md (ekran pikseli, sol-ust).
using System.IO;
using Olympos.UI;
using UnityEditor;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace Olympos.UI.EditorTools
{
    public static class OlymposDivineExchangeBuilder
    {
        const float EW = 2712f, EH = 1220f;
        const string Klasor = "OlymposDivineExchange1298";
        const string BuilderAdi = "OlymposDivineExchangeBuilder";
        const string CanvasAdi = "OlymposOyunIciCanvas (2712x1220)";
        static string Root;

        [MenuItem("OLYMPOS/1298/Divine Exchange Penceresi Oluştur")]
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

        // ---------------------------------------------------------------- yardimcilar
        static RectTransform Place(GameObject go, GameObject parent, float x, float y, float w, float h)
        {
            var rt = go.GetComponent<RectTransform>();
            if (rt == null) rt = go.AddComponent<RectTransform>();
            rt.SetParent(parent.transform, false);
            rt.anchorMin = rt.anchorMax = new Vector2(0f, 1f);
            rt.pivot = new Vector2(0f, 1f);
            rt.anchoredPosition = new Vector2(x, -y);
            rt.sizeDelta = new Vector2(w, h);
            return rt;
        }

        static Image Img(GameObject parent, string name, string sprite, float x, float y, float w, float h)
        {
            var go = new GameObject(name, typeof(RectTransform));
            Place(go, parent, x, y, w, h);
            var img = go.AddComponent<Image>();
            if (!string.IsNullOrEmpty(sprite)) img.sprite = Spr(sprite);
            img.raycastTarget = false;
            return img;
        }

        static Text Txt(GameObject parent, string name, string text, float x, float y, float w, float h,
                        Font font, int size, Color color, TextAnchor anchor)
        {
            var go = new GameObject(name, typeof(RectTransform));
            Place(go, parent, x, y, w, h);
            var t = go.AddComponent<Text>();
            t.font = font; t.fontSize = size; t.color = color; t.alignment = anchor; t.text = text;
            t.supportRichText = false;
            t.horizontalOverflow = HorizontalWrapMode.Overflow;
            t.verticalOverflow = VerticalWrapMode.Overflow;
            t.raycastTarget = false;
            return t;
        }

        /// <summary>Kromun ustundeki gorunmez tiklama alani (basinca hafif kararir).</summary>
        static Button Hit(GameObject parent, string name, float x, float y, float w, float h)
        {
            var go = new GameObject(name, typeof(RectTransform));
            Place(go, parent, x, y, w, h);
            var img = go.AddComponent<Image>();
            img.color = Color.black; img.raycastTarget = true;
            var b = go.AddComponent<Button>();
            b.targetGraphic = img;
            b.transition = Selectable.Transition.ColorTint;
            var cb = ColorBlock.defaultColorBlock;
            cb.normalColor = new Color(1f, 1f, 1f, 0f); cb.highlightedColor = new Color(1f, 1f, 1f, 0f);
            cb.pressedColor = new Color(1f, 1f, 1f, 0.35f);
            cb.selectedColor = new Color(1f, 1f, 1f, 0f); cb.disabledColor = new Color(1f, 1f, 1f, 0f);
            cb.colorMultiplier = 1f; cb.fadeDuration = 0.05f;
            b.colors = cb;
            var nav = b.navigation; nav.mode = Navigation.Mode.None; b.navigation = nav;
            return b;
        }

        static void SaveAndPlace(GameObject root, string prefabName)
        {
            string dir = Root + "/Prefabs";
            if (!AssetDatabase.IsValidFolder(dir)) AssetDatabase.CreateFolder(Root, "Prefabs");
            string path = dir + "/" + prefabName + ".prefab";
            var prefab = PrefabUtility.SaveAsPrefabAsset(root, path);
            Object.DestroyImmediate(root);
            var canvas = EnsureCanvas();
            var inst = (GameObject)PrefabUtility.InstantiatePrefab(prefab, canvas.transform);
            Undo.RegisterCreatedObjectUndo(inst, "Create " + prefabName);
            Selection.activeGameObject = inst;
            Debug.Log("[OLYMPOS] Oluşturuldu: " + path);
        }

        static string FindRoot()
        {
            var guids = AssetDatabase.FindAssets(BuilderAdi + " t:MonoScript");
            if (guids.Length > 0)
            {
                string p = AssetDatabase.GUIDToAssetPath(guids[0]).Replace('\\', '/');
                string ed = Path.GetDirectoryName(p).Replace('\\', '/');
                return Path.GetDirectoryName(ed).Replace('\\', '/');
            }
            return "Assets/" + Klasor;
        }

        static string TexDir { get { return Root + "/Resources/" + Klasor; } }

        static Sprite Spr(string name)
        {
            var s = AssetDatabase.LoadAssetAtPath<Sprite>(TexDir + "/" + name + ".png");
            if (s == null) Debug.LogError("[OLYMPOS] Sprite bulunamadı: " + TexDir + "/" + name + ".png");
            return s;
        }

        static void Tex(string name)
        {
            string path = TexDir + "/" + name + ".png";
            var ti = AssetImporter.GetAtPath(path) as TextureImporter;
            if (ti == null) { Debug.LogError("[OLYMPOS] Doku bulunamadı: " + path); return; }
            ti.textureType = TextureImporterType.Sprite;
            ti.spriteImportMode = SpriteImportMode.Single;
            ti.spritePixelsPerUnit = 100f;
            ti.mipmapEnabled = false;
            ti.alphaIsTransparency = true;
            ti.filterMode = FilterMode.Bilinear;
            ti.wrapMode = TextureWrapMode.Clamp;
            ti.textureCompression = TextureImporterCompression.Uncompressed;
            ti.maxTextureSize = 2048;
            ti.SaveAndReimport();
        }

        // OyunIci / Merchant / Alim-Satim paketleriyle ortak Canvas (2712 x 1220, yukseklige gore olcek). Yoksa olusturulur.
        static Canvas EnsureCanvas()
        {
            Canvas canvas = null;
            var hepsi = Object.FindObjectsOfType<Canvas>();
            for (int i = 0; i < hepsi.Length; i++) if (hepsi[i].name == CanvasAdi) canvas = hepsi[i];
            if (canvas == null)
            {
                var go = new GameObject(CanvasAdi, typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
                canvas = go.GetComponent<Canvas>();
                canvas.renderMode = RenderMode.ScreenSpaceOverlay;
                canvas.sortingOrder = 10;
                var sc = go.GetComponent<CanvasScaler>();
                sc.uiScaleMode = CanvasScaler.ScaleMode.ScaleWithScreenSize;
                sc.referenceResolution = new Vector2(EW, EH);
                sc.matchWidthOrHeight = 1f;
                Undo.RegisterCreatedObjectUndo(go, "Create Canvas");
            }
            if (Object.FindObjectOfType<EventSystem>() == null)
            {
                var es = new GameObject("EventSystem", typeof(EventSystem), typeof(StandaloneInputModule));
                Undo.RegisterCreatedObjectUndo(es, "Create EventSystem");
            }
            return canvas;
        }

        static Color Hex(string h) { Color c; ColorUtility.TryParseHtmlString(h, out c); return c; }
    }
}
