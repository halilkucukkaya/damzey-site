"""Alt sayfaları, ana sayfadaki bölüm kartlarını ve site haritasını üretir. Metinler icerik.py, bölümler bolumler.json içinde.
Aynı girdiyle aynı çıktıyı verir; bolumler.py her çalıştığında çağırır."""
import html, json, os, re
from icerik import YAYIN, KARAKTER, BOLUM_EK, SAYFA, BOYAMA

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON = f"{KOK}/.github/bolumler.json"
U = "https://www.damzey.com/"
CSS = re.search(r"moods\.css\?v=\d+", open(f"{KOK}/index.html", encoding="utf-8").read())[0]
AD = {k: k.capitalize() for k in KARAKTER}
D = {
    "tr": dict(ev="", kar="karakterler/", bol="bolumler/", boya="boyama/", ana="Ana sayfa", diger="English", menu="Ana menü", yol="Sayfa yolu",
               nav=[("#oyuncaklar", "Oyuncaklar"), ("#karakterler", "Karakterler"), ("#bolum", "Video")],
               bolumler="Bölümler", boyama="Boyama sayfaları", alt="Karakter görselleri yapay zekâ araçlarıyla hazırlandı.", altmenu="Alt menü",
               izle="Nerede izleyebilirsin?", digerleri="Diğer karakterler", boyasana="{} boyama sayfası", boyametin="{} için A4 boyama sayfasını ücretsiz indirip yazdırabilirsin.", boyabag="Boyama sayfalarına git",
               sor="İzledikten sonra konuşun", oyuncu="Bu bölümdekiler", digerbol="Diğer bölümler", yt="YouTube'da izle",
               hb="Sözsüz kısa çizgi film bölümleri izle | Damzey Moods", hd="Damzey Moods'un bütün bölümleri: 30–60 saniyelik, konuşmasız ve komik kısa çizgi filmler. Bublo, Zumbi ve arkadaşlarını ücretsiz izleyin.",
               hh="Damzey Moods bölümleri", hg="Kısa, komik ve tamamen sözsüz çizgi filmler. Yeni bölüm YouTube'a çıkınca buraya da eklenir.", bs="{} – sözsüz kısa çizgi film | Damzey Moods"),
    "en": dict(ev="en/", kar="en/characters/", bol="en/episodes/", boya="en/coloring-pages/", ana="Home", diger="Türkçe", menu="Main menu", yol="Breadcrumb",
               nav=[("#oyuncaklar", "Toys"), ("#karakterler", "Characters"), ("#bolum", "Video")],
               bolumler="Episodes", boyama="Coloring pages", alt="Character artwork was made with AI tools.", altmenu="Footer menu",
               izle="Where to watch", digerleri="The other characters", boyasana="{} coloring page", boyametin="Download and print the A4 {} coloring page for free.", boyabag="Go to the coloring pages",
               sor="Talk about it afterwards", oyuncu="In this episode", digerbol="More episodes", yt="Watch on YouTube",
               hb="Watch no-dialogue cartoon shorts for kids | Damzey Moods", hd="Every Damzey Moods episode: funny 30–60 second cartoon shorts for kids with no dialogue. Watch Bublo, Zumbi and friends for free.",
               hh="Damzey Moods episodes", hg="Short, funny and completely wordless cartoons. When a new episode goes up on YouTube, it's added here too.", bs="{} – no-dialogue cartoon short | Damzey Moods"),
}
KISA = {"duygular": ("Çocuklara duygular nasıl anlatılır?", "Talking to kids about feelings"), "sozsuz": ("Sözsüz çizgi film rehberi", "Guide to cartoons without dialogue"), "hakkimizda": ("Hakkımızda", "About"), "gizlilik": ("Gizlilik", "Privacy")}
DUZ = ("hakkimizda", "gizlilik")      # makale olmayan sayfalar
e = lambda s: html.escape(s, quote=True)
KURUM = {"@type": "Organization", "@id": U + "#kurum", "name": "Damzey Moods", "url": U}


def tam(yol):
    return U + yol


def altbilgi(d, l):
    i = 0 if l == "tr" else 1
    b = [(d["bol"], d["bolumler"]), (d["boya"], d["boyama"])] + [(SAYFA[k][l][0], KISA[k][i]) for k in ("duygular", "sozsuz", "hakkimizda", "gizlilik")]
    return (f'<footer><div class="ic"><nav class="altnav" aria-label="{d["altmenu"]}">' + "".join(f'<a href="/{y}">{e(a)}</a>' for y, a in b)
            + f'</nav><span>© 2026 Damzey Moods</span><span>{d["alt"]}</span></div></footer>')


def sayfa(l, yollar, baslik, aciklama, iz, govde, sema=(), gorsel="img/paylasim.jpg", og="website"):
    """yollar: {'tr': yol, 'en': yol}; iz: [(ad, yol)] ana sayfadan sonraki kırıntılar."""
    d, yol = D[l], yollar[l]
    obur = "en" if l == "tr" else "tr"
    kir = [(d["ana"], d["ev"])] + iz
    S = [{"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a, "item": tam(y)} for i, (a, y) in enumerate(kir)]}] + list(sema)
    ld = json.dumps({"@context": "https://schema.org", "@graph": S}, ensure_ascii=False).replace("</", "<\\/")
    boyut = '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n' if gorsel.endswith("paylasim.jpg") else ""
    t = f"""<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-src https://www.youtube-nocookie.com; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(baslik)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="robots" content="max-image-preview:large, max-video-preview:-1">
<meta name="theme-color" content="#0f4032">
<link rel="canonical" href="{tam(yol)}">
<link rel="alternate" hreflang="tr" href="{tam(yollar['tr'])}">
<link rel="alternate" hreflang="en" href="{tam(yollar['en'])}">
<link rel="alternate" hreflang="x-default" href="{tam(yollar['en'])}">
<meta property="og:type" content="{og}">
<meta property="og:site_name" content="Damzey Moods">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:url" content="{tam(yol)}">
<meta property="og:image" content="{tam(gorsel)}">
{boyut}<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/ikon.png" type="image/png">
<link rel="apple-touch-icon" href="/img/ikon.png">
<link rel="preload" href="/font/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/{CSS}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="ust"><div class="ic">
<a href="/{d['ev']}"><img src="/img/logo-ust.webp" width="480" height="182" alt="Damzey Moods"></a>
<nav aria-label="{d['menu']}">{''.join(f'<a href="/{d["ev"]}{h}">{a}</a>' for h, a in d['nav'])}<a class="dil" href="/{yollar[obur]}" hreflang="{obur}" lang="{obur}">{d['diger']}</a></nav>
</div></header>
<main class="sayfa">
<nav class="iz" aria-label="{d['yol']}"><ol>{''.join(f'<li><a href="/{y}">{e(a)}</a></li>' for a, y in kir[:-1])}<li aria-current="page">{e(kir[-1][0])}</li></ol></nav>
{govde}
</main>
{altbilgi(d, l)}
</body>
</html>
"""
    os.makedirs(f"{KOK}/{yol}", exist_ok=True)
    open(f"{KOK}/{yol}index.html", "w", encoding="utf-8").write(t)
    return yollar


def ad(b, l):
    return b[l]["ad"]


def etiket(b, l):
    n = b.get("no")
    if b.get("tanitim"):
        return "Tanıtım" if l == "tr" else "Intro"
    return (f"Bölüm {n}" if l == "tr" else f"Episode {n}") if n else ("Özel" if l == "tr" else "Special")


def tamad(b, l):
    return f"{etiket(b, l)}: {ad(b, l)}"


def byol(b):
    return {l: D[l]["bol"] + b[l]["slug"] + "/" for l in D}


def kart(b, l):
    izle = "izle" if l == "tr" else "watch"
    return (f'<li><a href="/{byol(b)[l]}" data-video="{b["id"]}" aria-label="{e(tamad(b, l))} – {izle}">'
            f'<img src="/img/bolum/{b["id"]}.webp" width="360" height="640" loading="lazy" alt=""><span>{etiket(b, l)}</span> <b>{e(ad(b, l))}</b></a></li>\n')


def kartlar(B, l):
    return '<ul class="bolumler">\n' + "".join(kart(b, l) for b in B) + "</ul>"


def yuzler(l, haric=()):
    return '<ul class="yuzler">' + "".join(f'<li><a class="{k}" href="/{D[l]["kar"]}{k}/"><img src="/img/{k}-2d-k.webp" width="340" height="280" loading="lazy" alt="">{AD[k]}</a></li>' for k in KARAKTER if k not in haric) + "</ul>"


def video_sema(b, l):
    v = {"@type": "VideoObject", "name": tamad(b, l), "description": " ".join(b[l]["ozet"]), "thumbnailUrl": [tam(f"img/bolum/{b['id']}.webp")],
         "uploadDate": b["tarih"], "embedUrl": f"https://www.youtube.com/embed/{b['id']}", "inLanguage": "zxx", "isFamilyFriendly": True, "publisher": KURUM}
    ek = BOLUM_EK.get(b["id"], {})
    if "sure" in ek:
        v["duration"] = ek["sure"]
    if b.get("dosya"):
        v["contentUrl"] = tam(b["dosya"])
    return v


def uret():
    B = json.load(open(JSON, encoding="utf-8"))
    B.sort(key=lambda b: (not b.get("tanitim"), b["tarih"]), reverse=True)      # en yeni üstte, tanıtım en sonda
    Y = []                                                                      # (yollar, tarih)
    son = max([b["tarih"][:10] for b in B] + [YAYIN])
    for l, d in D.items():
        # bölüm sayfaları
        for b in B:
            ek = BOLUM_EK.get(b["id"], {})
            p = "".join(f"<p>{e(x)}</p>" for x in b[l]["ozet"] + ek.get(l, []))
            soru = ek.get("sor" if l == "tr" else "ask")
            if b.get("dosya"):
                oy = f'<video controls playsinline preload="metadata" poster="/img/karakterler-kapak.webp" width="1080" height="1920"><source src="/{b["dosya"]}" type="video/mp4"></video>'
            else:
                oy = f'<iframe src="https://www.youtube-nocookie.com/embed/{b["id"]}?playsinline=1&amp;rel=0" title="{e(tamad(b, l))}" width="360" height="640" allow="encrypted-media; fullscreen; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin"></iframe>'
            kim = [k for k in KARAKTER if k in b["kim"]]
            g = f'<article class="izleme"><div class="oynatici">{oy}</div><div class="metin"><h1>{e(tamad(b, l))}</h1>{p}'
            g += f'<p><a href="https://www.youtube.com/shorts/{b["id"]}">{d["yt"]}</a></p>'
            if soru:
                g += f'<h2>{d["sor"]}</h2><ul>' + "".join(f"<li>{e(x)}</li>" for x in soru) + "</ul>"
            g += "</div></article>\n"
            if kim:
                g += f'<section><h2>{d["oyuncu"]}</h2>{yuzler(l, [k for k in KARAKTER if k not in kim])}</section>\n'
            if len(B) > 1:
                g += f'<section><h2>{d["digerbol"]}</h2>{kartlar([x for x in B if x is not b][:6], l)}</section>'
            y = sayfa(l, byol(b), d["bs"].format(tamad(b, l)), " ".join(b[l]["ozet"])[:158], [(d["bolumler"], d["bol"]), (tamad(b, l), byol(b)[l])], g, [video_sema(b, l)], f"img/bolum/{b['id']}.webp", "video.other")
            if l == "tr": Y.append((y, b["tarih"][:10]))
        # bölümler listesi
        i = 0 if l == "tr" else 1
        g = f'<h1>{d["hh"]}</h1><p class="giris">{d["hg"]}</p>{kartlar(B, l)}<p><a href="/{SAYFA["sozsuz"][l][0]}">{KISA["sozsuz"][i]}</a></p>'
        y = sayfa(l, {x: D[x]["bol"] for x in D}, d["hb"], d["hd"], [(d["bolumler"], d["bol"])], g,
                  [{"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "url": tam(byol(b)[l])} for n, b in enumerate(B)]}])
        if l == "tr": Y.append((y, son))
        # karakterler
        for k, m in KARAKTER.items():
            bas, ac, gir, bl = m[l]
            g = f'<article class="tanit"><div class="portre {k}"><img src="/img/kahraman/{k}-2.webp" width="470" height="380" alt="{AD[k]}" fetchpriority="high"></div><div class="metin"><h1>{AD[k]}</h1><p class="giris">{e(gir)}</p>'
            g += "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in bl) + "</div></article>\n"
            g += f'<section><h2>{d["izle"]}</h2>{kartlar([b for b in B if k in b["kim"]], l)}</section>\n'
            g += f'<section><h2>{d["boyasana"].format(AD[k])}</h2><p>{d["boyametin"].format(AD[k])} <a href="/{d["boya"]}#{k}">{d["boyabag"]}</a></p></section>\n'
            g += f'<section><h2>{d["digerleri"]}</h2>{yuzler(l, [k])}</section>'
            y = sayfa(l, {x: f"{D[x]['kar']}{k}/" for x in D}, bas, ac, [(AD[k], f"{d['kar']}{k}/")], g, gorsel=f"img/{k}-vinil.webp")
            if l == "tr": Y.append((y, YAYIN))
        # rehber + hakkında
        for k, m in SAYFA.items():
            yol, bas, ac, h1, gv = m[l]
            s = [] if k in DUZ else [{"@type": "Article", "headline": h1, "description": ac, "inLanguage": l, "datePublished": YAYIN, "dateModified": YAYIN, "image": tam("img/paylasim.jpg"), "author": KURUM, "publisher": KURUM, "mainEntityOfPage": tam(yol)}]
            tar = "" if k in DUZ else f'<p class="tarih"><time datetime="{YAYIN}">{"27 Aralık 2026" if l == "tr" else "December 27, 2026"}</time> · Damzey Moods</p>'
            y = sayfa(l, {x: m[x][0] for x in D}, bas, ac, [(KISA[k][i], yol)], f'<article class="yazi"><h1>{e(h1)}</h1>{tar}{gv}</article>', s, og="website" if k in DUZ else "article")
            if l == "tr": Y.append((y, YAYIN))
        # boyama
        bas, ac, h1, gir, dug, oyun, oy, izin = BOYAMA[l]
        g = f'<h1>{h1}</h1><p class="giris">{gir}</p><p><a class="dugme" href="/boyama/damzey-moods-boyama.pdf">{dug}</a></p>'
        g += '<ul class="boyalar">' + "".join(f'<li id="{k}"><a href="/boyama/{k}.png"><img src="/img/boya-{k}.webp" width="496" height="702" loading="lazy" alt="{d["boyasana"].format(AD[k])}"><b>{AD[k]}</b></a></li>' for k in KARAKTER) + "</ul>"
        g += f'<section><h2>{oyun}</h2><ul>' + "".join(f"<li>{x}</li>" for x in oy) + f'</ul><p>{izin}</p><p><a href="/{SAYFA["duygular"][l][0]}">{KISA["duygular"][i]}</a></p></section>'
        y = sayfa(l, {x: D[x]["boya"] for x in D}, bas, ac, [(d["boyama"], d["boya"])], g, gorsel="img/boya-bublo.webp")
        if l == "tr": Y.append((y, YAYIN))
        # ana sayfa: kartlar ve alt menü
        yol = f"{KOK}/{d['ev']}index.html"
        t = open(yol, encoding="utf-8").read()
        t, n = re.subn(r'<ul class="bolumler">.*?</ul>', lambda m: kartlar([b for b in B if not b.get("tanitim")][:6], l), t, flags=re.S); assert n == 1
        t, n = re.subn(r"<footer>.*?</footer>", lambda m: altbilgi(d, l), t, flags=re.S); assert n == 1
        open(yol, "w", encoding="utf-8").write(t)
    # site haritası
    X = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for y, tar in [({"tr": "", "en": "en/"}, son)] + Y:
        alt = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{tam(y[x])}"/>' for h, x in (("tr", "tr"), ("en", "en"), ("x-default", "en")))
        X += [f"<url><loc>{tam(y[l])}</loc><lastmod>{tar}</lastmod>{alt}</url>" for l in D]
    open(f"{KOK}/sitemap.xml", "w", encoding="utf-8").write("\n".join(X) + "\n</urlset>\n")


if __name__ == "__main__":
    uret()
