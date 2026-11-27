# -*- coding: utf-8 -*-
"""Arı Hurda Metal statik site üretici.  Çalıştır:  python -I -X utf8 _kaynak/build.py
Çıktı: bu klasörün bir üstü (site kökü). Yollar göreli: index.html çift tıkla da açılır."""
import os, sys, json, html, datetime, shutil
KAYNAK = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, KAYNAK)
import icerik as C

KOK = os.path.dirname(KAYNAK)
URL = C.ALAN.rstrip("/") + "/"
BUGUN = datetime.date.today().isoformat()
E = html.escape


def tel_e164(t):
    d = "".join(ch for ch in t if ch.isdigit())
    return "+90" + d.lstrip("0")


TEL_HREF = "tel:" + tel_e164(C.TEL)
WA_HREF = "https://wa.me/" + tel_e164(C.TEL).lstrip("+") + "?text=" + \
    "Merhaba%2C%20hurda%20sat%C4%B1%C5%9F%C4%B1%20i%C3%A7in%20yaz%C4%B1yorum."

# ---------- ikonlar (tek renk, currentColor) ----------
IK = {
    "tel": '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/>',
    "wa": '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.25-.12-1.46-.72-1.7-.8-.22-.08-.38-.12-.55.12-.16.25-.63.8-.77.96-.14.17-.28.19-.53.06a6.7 6.7 0 0 1-3.3-2.9c-.25-.43.25-.4.71-1.33a.45.45 0 0 0-.02-.43c-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47a.9.9 0 0 0-.65.3 2.7 2.7 0 0 0-.85 2 4.7 4.7 0 0 0 1 2.5 10.8 10.8 0 0 0 4.1 3.65c1.53.66 2.13.72 2.9.6.46-.07 1.46-.6 1.66-1.17.2-.58.2-1.07.15-1.17-.07-.1-.23-.16-.48-.28z"/>',
    "kamyon": '<path d="M2 6h11v9H2zM13 9h4l3 3v3h-7zM6 18a2 2 0 1 0 0-.01M17 18a2 2 0 1 0 0-.01" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "odeme": '<path d="M3 7h18v10H3zM3 10h18M7 14h3" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "tarti": '<path d="M12 3v3M5 8h14M7 8l-3 7h6zM17 8l-3 7h6zM12 6v14M8 20h8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "temiz": '<path d="M4 20V10l8-6 8 6v10zM9 20v-6h6v6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "konum": '<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12zm0-9a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"/>',
    "ok": '<path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "bakir": '<circle cx="12" cy="12" r="7" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="3"/>',
    "aluminyum": '<path d="M4 7h16v4H4zM6 11v8M18 11v8M4 15h16" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "sari": '<path d="M7 4h6v4h4v4h-4v8H9v-8H7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "kablo": '<path d="M3 17c4 0 4-10 9-10s5 10 9 10" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "krom": '<path d="M4 6h16v12H4zM4 10h16" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "cinko": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "demir": '<path d="M3 8h18M3 16h18M7 8v8M17 8v8" fill="none" stroke="currentColor" stroke-width="2"/>',
    "beyaz": '<path d="M6 3h12v18H6zM6 8h12M12 15m-3.5 0a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0-7 0" fill="none" stroke="currentColor" stroke-width="1.8"/>',
    "aku": '<path d="M3 8h18v11H3zM7 5h3v3M14 5h3v3M7 13h3M15.5 11.5v3M14 13h3" fill="none" stroke="currentColor" stroke-width="1.8"/>',
}


def ikon(ad, cls="ah-ik"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor">{IK[ad]}</svg>'


def petek(cls="ah-petek"):
    """Dekoratif petek deseni (yalnız süs)."""
    hx = []
    for r in range(4):
        for c in range(5):
            x = c * 52 + (26 if r % 2 else 0)
            y = r * 45
            hx.append(f'<path d="M{x+26} {y}l26 15v30l-26 15-26-15V{y+15}z"/>')
    return f'<svg class="{cls}" viewBox="0 0 290 200" aria-hidden="true">{"".join(hx)}</svg>'


# ---------- ortak parçalar ----------
def bas(baslik, aciklama, yol, ek=""):
    kanonik = URL + ("" if yol == "index.html" else yol)
    gtm = ""
    if C.GTM:
        gtm = ("<script>window.dataLayer=window.dataLayer||[];function ahGtm(){if(window.ahGtmOk)return;window.ahGtmOk=1;"
               "dataLayer.push({'gtm.start':Date.now(),event:'gtm.js'});var s=document.createElement('script');s.async=1;"
               f"s.src='https://www.googletagmanager.com/gtm.js?id={C.GTM}';document.head.appendChild(s)}}"
               "['scroll','pointerdown','keydown','touchstart'].forEach(function(e){addEventListener(e,ahGtm,{once:true,passive:true})});"
               "setTimeout(ahGtm,3500)</script>")
    gsc = f'<meta name="google-site-verification" content="{C.GSC_DOGRULAMA}">' if C.GSC_DOGRULAMA else ""
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(baslik)}</title>
<meta name="description" content="{E(aciklama)}">
<link rel="canonical" href="{kanonik}">
<meta name="theme-color" content="#1b1d21">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{E(C.FIRMA)}">
<meta property="og:title" content="{E(baslik)}">
<meta property="og:description" content="{E(aciklama)}">
<meta property="og:url" content="{kanonik}">
<meta property="og:image" content="{URL}gorsel/paylasim.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="TR-33"><meta name="geo.placename" content="Mersin">
<link rel="icon" href="petek.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;700;800&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="ah.css">
{gsc}{gtm}{ek}
</head>
<body>
<a class="ah-atla" href="#icerik">İçeriğe geç</a>
"""


def logo():
    return ('<a class="ah-logo" href="index.html" aria-label="Arı Hurda Metal ana sayfa">'
            '<svg viewBox="0 0 40 40" aria-hidden="true"><path class="ah-logo__p" d="M20 2l16 9v18l-16 9-16-9V11z"/>'
            '<path class="ah-logo__i" d="M20 11l8 4.5v9L20 29l-8-4.5v-9z"/></svg>'
            '<span><b>Arı</b> Hurda Metal<small>Mersin hurda alımı</small></span></a>')


def ust(ana=True):
    p = "" if ana else "index.html"
    menu = [("Hurda Türleri", f"{p}#turler"), ("Nasıl Alıyoruz", f"{p}#surec"), ("İlçeler", f"{p}#ilceler"),
            ("Sorular", f"{p}#sorular"), ("Hakkımızda", "hakkimizda.html"), ("İletişim", "iletisim.html")]
    li = "".join(f'<li><a href="{h}">{E(a)}</a></li>' for a, h in menu)
    return f"""<header class="ah-ust">
<div class="ah-kap ah-ust__ic">
{logo()}
<button class="ah-menu-dugme" type="button" aria-expanded="false" aria-controls="ah-menu"><span></span><span></span><span></span><i>Menü</i></button>
<nav id="ah-menu" class="ah-menu" aria-label="Ana menü"><ul>{li}</ul></nav>
<a class="ah-btn ah-btn--sari ah-ust__tel" href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}<span>{C.TEL}</span></a>
</div>
</header>
"""


def alt():
    yil = datetime.date.today().year
    return f"""<footer class="ah-alt">
<div class="ah-kap ah-alt__ic">
<div>{logo()}<p>Mersin'in tüm ilçelerinde adresten hurda alımı: bakır, alüminyum, sarı, kablo, krom, demir ve beyaz eşya hurdası.</p></div>
<div><h3>Sayfalar</h3><ul><li><a href="hakkimizda.html">Hakkımızda</a></li><li><a href="iletisim.html">İletişim</a></li><li><a href="gizlilik.html">Gizlilik Politikası</a></li><li><a href="cerez.html">Çerez Politikası</a></li></ul></div>
<div><h3>İletişim</h3><ul><li><a href="{TEL_HREF}" data-olay="arama_tiklama">{C.TEL}</a></li><li><a href="{WA_HREF}" data-olay="whatsapp_tiklama" rel="noopener" target="_blank">WhatsApp ile yazın</a></li><li>Hizmet bölgesi: Mersin (tüm ilçeler)</li></ul></div>
</div>
<p class="ah-kap ah-alt__not">© {yil} {E(C.FIRMA)}. Fiyatlar hurdanın türüne ve günün piyasasına göre değişir; kesin tutar tartım sonrası söylenir.</p>
</footer>
<div class="ah-cubuk"><a href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}Ara</a><a href="{WA_HREF}" data-olay="whatsapp_tiklama" rel="noopener" target="_blank">{ikon("wa")}WhatsApp</a></div>
<script src="ah.js" defer></script>
</body>
</html>
"""


def sema():
    d = {
        "@context": "https://schema.org",
        "@type": "RecyclingCenter",
        "@id": URL + "#isletme",
        "name": C.FIRMA,
        "url": URL,
        "telephone": tel_e164(C.TEL),
        "image": URL + "gorsel/paylasim.png",
        "description": C.DESC,
        "address": {"@type": "PostalAddress", "addressLocality": "Mersin", "addressRegion": "Mersin", "addressCountry": "TR"},
        "areaServed": [{"@type": "City", "name": f"{i}, Mersin"} for i in C.ILCELER],
        "knowsAbout": [t[1] + " hurdası" for t in C.TURLER],
    }
    s = {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C.SSS]}
    return "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (d, s))


# ---------- görseller: _kaynak/gorsel/<ad>.jpg|png varsa foto/<ad>.jpg üretilir ----------
GORSEL = os.path.join(KAYNAK, "gorsel")
FOTO_GEN = {"hero": 1100, "tarti": 900, "yukleme": 1000}   # diğerleri (tür kartları) 640


def foto_hazirla(ad):
    """Kaynak varsa küçült + alan adı damgası, (yol, gen, yuk) döndür; yoksa None."""
    kaynak = next((os.path.join(GORSEL, ad + u) for u in (".jpg", ".jpeg", ".png", ".webp")
                   if os.path.exists(os.path.join(GORSEL, ad + u))), None)
    if not kaynak:
        return None
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(kaynak).convert("RGB")
    oran = {"hero": 4 / 3, "tarti": 3 / 2}.get(ad, 16 / 10 if ad not in FOTO_GEN else None)
    if oran:   # sayfadaki alanın oranına ortadan kırp (damga kesilmesin)
        if im.width / im.height > oran:
            w = round(im.height * oran); x = (im.width - w) // 2; im = im.crop((x, 0, x + w, im.height))
        else:
            h = round(im.width / oran); y = (im.height - h) // 2; im = im.crop((0, y, im.width, y + h))
    gen = FOTO_GEN.get(ad, 640)
    if im.width > gen:
        im = im.resize((gen, round(im.height * gen / im.width)), Image.LANCZOS)
    if ad in FOTO_GEN:   # büyük fotoğraflara küçük alan adı damgası
        d = ImageDraw.Draw(im, "RGBA")
        f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", max(14, im.width // 45))
        yazi = C.ALAN.replace("https://", "")
        w = d.textlength(yazi, font=f)
        x, y = im.width - w - 18, 14
        d.rounded_rectangle([x - 10, y - 4, x + w + 10, y + f.size + 10], 8, fill=(27, 29, 33, 150))
        d.text((x, y), yazi, font=f, fill=(245, 179, 1, 255))
    os.makedirs(os.path.join(KOK, "foto"), exist_ok=True)
    im.save(os.path.join(KOK, "foto", ad + ".jpg"), quality=80, optimize=True, progressive=True)
    return (f"foto/{ad}.jpg", im.width, im.height)


FOTO = {}


def img(ad, alt, cls="", ilk=False):
    f = FOTO.get(ad)
    if not f:
        return ""
    yuk = 'fetchpriority="high"' if ilk else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="{f[0]}" width="{f[1]}" height="{f[2]}" alt="{E(alt)}" {yuk}>'


# ---------- ana sayfa ----------
def ana():
    def tur_ust(k, a):
        r = img(k, f"{a} hurdası", "ah-tur__foto")
        if r:
            return r
        if any(t[0] in FOTO for t in C.TURLER):   # diğer kartlarda foto var: aynı oranda petek panel
            return f'<span class="ah-tur__yer">{ikon(k)}</span>'
        return f'<span class="ah-tur__ik">{ikon(k)}</span>'
    turler = "".join(
        f'<li class="ah-tur{" ah-tur--foto" if any(t[0] in FOTO for t in C.TURLER) else ""}">{tur_ust(k, a)}<h3>{E(a)} hurdası</h3><p>{E(t)}</p></li>'
        for k, a, t in C.TURLER)
    hero = img("hero", "Hurda sahasında türlerine ayrılmış metal hurdaları", "ah-kahraman__foto", ilk=True)
    tarti = img("tarti", "Konteynerde türüne göre ayrılmış motor ve alüminyum parçaları", "ah-yan-foto")
    adim = "".join(f'<li><b>{i}</b><h3>{E(a)}</h3><p>{E(t)}</p></li>' for i, (a, t) in enumerate(C.ADIMLAR, 1))
    neden = "".join(f'<li>{ikon(k)}<div><h3>{E(a)}</h3><p>{E(t)}</p></div></li>' for k, a, t in C.NEDEN)
    ilce = "".join(f'<li>{ikon("konum")}{E(i)}</li>' for i in C.ILCELER)
    sss = "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in C.SSS)
    g = f"""{ust()}
<main id="icerik">
<section class="ah-kahraman">
{petek("ah-petek ah-petek--sag")}
<div class="ah-kap ah-kahraman__ic">
<div class="ah-kahraman__yazi">
<p class="ah-etiket">{ikon("konum")} Mersin · tüm ilçeler</p>
<h1>Mersin hurdacı: hurdanızı <em>adresinizden</em> alalım</h1>
<p class="ah-giris">Bakır, alüminyum, sarı, kablo, krom, demir ve beyaz eşya hurdası. Arayın, türünü söyleyin; adresinize gelip tartalım, ödemeyi kapıda yapalım.</p>
<div class="ah-dugmeler">
<a class="ah-btn ah-btn--sari ah-btn--buyuk" href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}Hemen ara: {C.TEL}</a>
<a class="ah-btn ah-btn--cizgi ah-btn--buyuk" href="{WA_HREF}" data-olay="whatsapp_tiklama" rel="noopener" target="_blank">{ikon("wa")}Fotoğraf gönder</a>
</div>
<ul class="ah-rozetler"><li>Adresten alım</li><li>Yerinde tartım</li><li>Kapıda ödeme</li></ul>
</div>
<div class="ah-kahraman__yan{' ah-kahraman__yan--foto' if hero else ''}">{hero}
<aside class="ah-kart" aria-label="Hızlı bilgi">
<p class="ah-kart__ust">Hurda satmak için</p>
<ol class="ah-kart__liste">
<li><span>1</span>Türünü ve miktarını söyleyin</li>
<li><span>2</span>Gelme zamanını öğrenin</li>
<li><span>3</span>Tartım, kapıda ödeme, yükleme</li>
</ol>
<a class="ah-kart__tel" href="{TEL_HREF}" data-olay="arama_tiklama"><small>Arı Hurda Metal</small>{C.TEL}</a>
</aside>
</div>
</div>
</section>

<section class="ah-bolum" id="turler">
<div class="ah-kap">
<header class="ah-baslik"><p class="ah-ust-yazi">Hurda türleri</p><h2>Mersin'de hangi hurdaları alıyoruz?</h2><p>Her tür ayrı tartılır ve kendi fiyatından hesaplanır. Listede olmayan malzeme için sormanız yeterli.</p></header>
<ul class="ah-turler">{turler}</ul>
</div>
</section>

<section class="ah-bolum ah-bolum--koyu" id="surec">
{petek("ah-petek ah-petek--sol")}
<div class="ah-kap">
<header class="ah-baslik"><p class="ah-ust-yazi">Nasıl alıyoruz</p><h2>Aramadan ödemeye dört adım</h2><p>Kesin tutar, hurda adresinizde ayrılıp tartıldıktan sonra söylenir.</p></header>
<ol class="ah-adimlar">{adim}</ol>
</div>
</section>

<section class="ah-bolum" id="neden">
<div class="ah-kap ah-iki">
<header class="ah-baslik ah-baslik--sol"><p class="ah-ust-yazi">Çalışma şeklimiz</p><h2>Hurdayı satarken bilmeniz gerekenler</h2><p>Hurdanın değeri türüne ve temizliğine göre değişir. Karışık hurdayı yerinde türlerine ayırıyor, her birini ayrı tartıyoruz.</p>
{tarti}<a class="ah-btn ah-btn--koyu" href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}Fiyat için arayın</a></header>
<ul class="ah-neden">{neden}</ul>
</div>
</section>

<section class="ah-bolum ah-bolum--bal" id="ilceler">
<div class="ah-kap">
<header class="ah-baslik"><p class="ah-ust-yazi">Hizmet bölgesi</p><h2>Mersin'in tüm ilçelerinde hurda alımı</h2><p>Merkez ilçelerden Anamur'a, Tarsus'tan Çamlıyayla'ya kadar adrese gelerek hurda alıyoruz.</p></header>
<ul class="ah-ilceler">{ilce}</ul>
</div>
</section>

<section class="ah-bolum" id="sorular">
<div class="ah-kap ah-dar">
<header class="ah-baslik"><p class="ah-ust-yazi">Sorular</p><h2>Hurda satışı hakkında sık sorulanlar</h2></header>
<div class="ah-sss">{sss}</div>
</div>
</section>

<section class="ah-cagri">
<div class="ah-kap ah-cagri__ic">
<div><h2>Elinizde hurda mı var?</h2><p>Türünü ve konumunu gönderin, gelme zamanını ve ön fiyatı söyleyelim.</p></div>
<div class="ah-dugmeler">
<a class="ah-btn ah-btn--koyu ah-btn--buyuk" href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}{C.TEL}</a>
<a class="ah-btn ah-btn--beyaz ah-btn--buyuk" href="{WA_HREF}" data-olay="whatsapp_tiklama" rel="noopener" target="_blank">{ikon("wa")}WhatsApp</a>
</div>
</div>
</section>
</main>
{alt()}"""
    return bas(C.TITLE, C.DESC, "index.html", sema()) + g


# ---------- alt sayfalar ----------
def sayfa(yol, baslik, aciklama, h1, govde):
    g = f"""{ust(False)}
<main id="icerik" class="ah-sayfa">
<div class="ah-sayfa__bas">{petek("ah-petek ah-petek--sag")}<div class="ah-kap"><p class="ah-yol"><a href="index.html">Ana sayfa</a> / {E(h1)}</p><h1>{E(h1)}</h1></div></div>
<div class="ah-kap ah-dar ah-metin">{govde}</div>
</main>
{alt()}"""
    return bas(baslik, aciklama, yol) + g


def hakkimizda():
    return sayfa("hakkimizda.html", "Hakkımızda | Arı Hurda Metal Mersin",
                 "Arı Hurda Metal, Mersin'in tüm ilçelerinde adresten hurda alımı yapar. Çalışma şeklimiz ve aldığımız hurda türleri.",
                 "Hakkımızda", f"""
{img("yukleme", "Mersin'de bir adresten alınan hurdanın kamyona yüklenmesi", "ah-metin__foto")}
<p><strong>Arı Hurda Metal</strong>, Mersin'de ev, işyeri, şantiye ve fabrikalardan hurda alımı yapar. Hurdayı adresinizden alır, yerinde türlerine ayırıp tartar, ödemeyi kapıda yaparız.</p>
<h2>Ne alıyoruz?</h2>
<p>{", ".join(t[1].lower() if t[0] not in ("sari",) else "sarı (pirinç)" for t in C.TURLER)} hurdaları.</p>
<h2>Nasıl çalışıyoruz?</h2>
<ul><li>Telefonda ya da WhatsApp'ta hurdanın türünü ve yaklaşık miktarını öğreniyoruz.</li><li>Ön fiyatı ve gelme zamanını söylüyoruz.</li><li>Adreste ayrım ve tartımı sizin önünüzde yapıyoruz.</li><li>Tutar üzerinde anlaşınca ödemeyi yapıp hurdayı yüklüyoruz.</li></ul>
<h2>Hizmet bölgesi</h2>
<p>{", ".join(C.ILCELER)} ilçeleri.</p>
<p><a class="ah-btn ah-btn--sari" href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}{C.TEL}</a></p>""")


def iletisim():
    return sayfa("iletisim.html", "İletişim | Arı Hurda Metal Mersin Hurdacı",
                 f"Arı Hurda Metal iletişim: {C.TEL} (arama ve WhatsApp). Mersin'in tüm ilçelerinde adresten hurda alımı.",
                 "İletişim", f"""
<div class="ah-iletisim">
<a href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}<span><small>Telefon</small>{C.TEL}</span></a>
<a href="{WA_HREF}" data-olay="whatsapp_tiklama" rel="noopener" target="_blank">{ikon("wa")}<span><small>WhatsApp</small>Fotoğraf ve konum gönderin</span></a>
<div>{ikon("konum")}<span><small>Hizmet bölgesi</small>Mersin, tüm ilçeler (adrese gelerek)</span></div>
</div>
<h2>Aradığınızda bize söyleyin</h2>
<ul><li>Hurdanın türü (bakır, alüminyum, demir, beyaz eşya…)</li><li>Yaklaşık miktar ya da parça sayısı</li><li>İlçe ve mahalle</li></ul>
<p>Firma adı: <strong>{E(C.FIRMA)}</strong></p>""")


def gizlilik():
    return sayfa("gizlilik.html", "Gizlilik Politikası | Arı Hurda Metal", "Arı Hurda Metal web sitesi gizlilik politikası ve kişisel verilerin işlenmesi.",
                 "Gizlilik Politikası", f"""
<p>Bu sayfa, {E(C.ALAN.replace('https://', ''))} sitesini ziyaret ettiğinizde ve bizimle iletişime geçtiğinizde bilgilerinizin nasıl kullanıldığını açıklar.</p>
<h2>Topladığımız bilgiler</h2>
<p>Sitede form bulunmaz. Bizi telefonla ya da WhatsApp ile aradığınızda paylaştığınız ad, telefon numarası, adres ve hurda bilgisi yalnızca hurda alımını planlamak için kullanılır.</p>
<h2>Ölçüm ve çerezler</h2>
<p>Sitenin nasıl kullanıldığını anlamak ve reklam performansını ölçmek için Google Analytics ve Google Ads gibi araçlar çerez kullanabilir. Ayrıntılar için <a href="cerez.html">Çerez Politikası</a>'na bakın.</p>
<h2>Paylaşım</h2>
<p>Bilgileriniz satılmaz ve üçüncü kişilerle pazarlama amacıyla paylaşılmaz. Yasal zorunluluk hâlinde yetkili kurumlarla paylaşılabilir.</p>
<h2>Haklarınız</h2>
<p>6698 sayılı KVKK kapsamında bilgilerinize erişme, düzeltme ve silinmesini isteme hakkınız vardır. Talepleriniz için {C.TEL} numarasından bize ulaşabilirsiniz.</p>
<p><small>Son güncelleme: {BUGUN}</small></p>""")


def cerez():
    return sayfa("cerez.html", "Çerez Politikası | Arı Hurda Metal", "Arı Hurda Metal web sitesinde kullanılan çerezler.",
                 "Çerez Politikası", """
<p>Çerezler, ziyaret ettiğiniz sitelerin tarayıcınıza kaydettiği küçük metin dosyalarıdır.</p>
<h2>Kullanılan çerezler</h2>
<ul><li><strong>Ölçüm:</strong> Google Analytics, ziyaret sayısı ve sayfa kullanımı gibi anonim istatistikler için.</li><li><strong>Reklam:</strong> Google Ads, reklamlardan gelen aramaları ölçmek için.</li></ul>
<h2>Çerezleri yönetme</h2>
<p>Tarayıcı ayarlarından çerezleri silebilir ya da engelleyebilirsiniz. Bu durumda site çalışmaya devam eder.</p>""")


def yok():
    return sayfa("404.html", "Sayfa bulunamadı | Arı Hurda Metal", "Aradığınız sayfa bulunamadı.", "Sayfa bulunamadı",
                 f'<p>Aradığınız sayfa taşınmış ya da kaldırılmış olabilir.</p><p><a class="ah-btn ah-btn--sari" href="index.html">Ana sayfaya dön</a> <a class="ah-btn ah-btn--koyu" href="{TEL_HREF}" data-olay="arama_tiklama">{ikon("tel")}{C.TEL}</a></p>'
                 ).replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"')


# ---------- yardımcı dosyalar ----------
def paylasim_gorseli():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("PIL yok, paylaşım görseli atlandı"); return
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "#1b1d21")
    d = ImageDraw.Draw(im)
    import math
    for r in range(9):
        for c in range(8):
            cx = 760 + c * 70 + (35 if r % 2 else 0); cy = r * 61 - 20
            pts = [(cx + 38 * math.cos(math.radians(60 * k + 30)), cy + 38 * math.sin(math.radians(60 * k + 30))) for k in range(6)]
            d.polygon(pts, outline="#3a3324", width=3)
    f = lambda s, b=True: ImageFont.truetype("C:/Windows/Fonts/" + ("segoeuib.ttf" if b else "segoeui.ttf"), s)
    d.rectangle([0, 0, 18, H], fill="#f5b301")
    d.text((80, 120), "Arı Hurda Metal", font=f(44), fill="#f5b301")
    d.text((80, 190), "Mersin hurda alımı", font=f(84), fill="#ffffff")
    d.text((80, 300), "Bakır · Alüminyum · Sarı · Kablo · Demir · Beyaz eşya", font=f(32, False), fill="#d9d4c7")
    d.text((80, 350), "Adresten alım, yerinde tartım, ödeme teslimde", font=f(32, False), fill="#d9d4c7")
    d.rounded_rectangle([80, 450, 560, 540], 18, fill="#f5b301")
    d.text((110, 466), C.TEL, font=f(50), fill="#1b1d21")
    os.makedirs(os.path.join(KOK, "gorsel"), exist_ok=True)
    im.save(os.path.join(KOK, "gorsel", "paylasim.png"), optimize=True)


def yaz(ad, metin):
    with open(os.path.join(KOK, ad), "w", encoding="utf-8", newline="\n") as f:
        f.write(metin)


def main():
    if os.path.isdir(os.path.join(KOK, "foto")):
        shutil.rmtree(os.path.join(KOK, "foto"))
    for ad in ["hero", "tarti", "yukleme"] + [t[0] for t in C.TURLER]:
        r = foto_hazirla(ad)
        if r:
            FOTO[ad] = r
    print("görseller:", ", ".join(FOTO) or "yok")
    sayfalar = {"index.html": ana(), "hakkimizda.html": hakkimizda(), "iletisim.html": iletisim(),
                "gizlilik.html": gizlilik(), "cerez.html": cerez(), "404.html": yok()}
    for ad, m in sayfalar.items():
        yaz(ad, m)
    for ad in ("ah.css", "ah.js"):
        shutil.copyfile(os.path.join(KAYNAK, ad), os.path.join(KOK, ad))
    yaz("petek.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><path fill="#f5b301" d="M20 2l16 9v18l-16 9-16-9V11z"/><path fill="#1b1d21" d="M20 11l8 4.5v9L20 29l-8-4.5v-9z"/></svg>')
    harita = "".join(f"<url><loc>{URL}{'' if a == 'index.html' else a}</loc><lastmod>{BUGUN}</lastmod></url>"
                     for a in ("index.html", "hakkimizda.html", "iletisim.html", "gizlilik.html", "cerez.html"))
    yaz("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{harita}</urlset>\n')
    yaz("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n")
    yaz("CNAME", C.ALAN.replace("https://", "") + "\n")
    yaz(".nojekyll", "")
    # eski WordPress adresleri → yeni sayfalar
    for eski, yeni in {"about": "hakkimizda.html", "services": "index.html#turler", "blog": "index.html",
                       "contact": "iletisim.html"}.items():
        os.makedirs(os.path.join(KOK, eski), exist_ok=True)
        hedef = URL + yeni.replace("index.html", "")
        yaz(f"{eski}/index.html", f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>Yönlendiriliyor</title>'
            f'<link rel="canonical" href="{hedef}"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0;url=../{yeni}"></head><body><a href="../{yeni}">Devam</a></body></html>')
    paylasim_gorseli()
    print("tamam:", ", ".join(sayfalar))


if __name__ == "__main__":
    main()
