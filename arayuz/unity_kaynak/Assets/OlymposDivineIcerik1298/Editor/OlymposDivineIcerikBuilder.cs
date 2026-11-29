// OLYMPOS-KO · 1298 DivineIcerik — kurucu (sadece Editor)
// Menu: OLYMPOS > 1298 > Divine İçerik Penceresi Oluştur.  Olculer: arayuz/25-divine.md (ekran pikseli, sol-ust).
using System.IO;
using Olympos.UI;
using UnityEditor;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace Olympos.UI.EditorTools
{
    public static class OlymposDivineIcerikBuilder
    {
        const float EW = 2712f, EH = 1220f;
        const string Klasor = "OlymposDivineIcerik1298";
        const string BuilderAdi = "OlymposDivineIcerikBuilder";
        const string CanvasAdi = "OlymposOyunIciCanvas (2712x1220)";
        static string Root;

        [MenuItem("OLYMPOS/1298/Divine İçerik Penceresi Oluştur")]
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
